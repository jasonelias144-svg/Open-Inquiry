"""Blind the evidence replies, then recount the frozen trial and independently replay guest views."""

import argparse
import hashlib
import secrets

from bench import ROOT, digest, prompt, read
from transfer_trial import atomic_text, store

from world_visits import conversation as table
from world_visits.replay import replay

DATA = ROOT / "floor"
OUT = ROOT / "results/observation-floor"
LANES = ("parent", "previous", "new")


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def evidence_packet(dest):
    cases = read(DATA / "test-evidence.json")
    ids = [f"{c['id']}-{j}" for c in cases for j in (0, 1)]
    rows = {}
    expected = {
        "parent": read(ROOT / "results/adapter-evidence/receipt.json")[
            "parent_weights_sha256"
        ],
        "previous": sha(ROOT / "results/adapter-evidence/adapter_model.safetensors"),
        "new": sha(ROOT / "results/adapter-observation/adapter_model.safetensors"),
    }
    for lane in LANES:
        batch = read(dest / (lane + ".json"))
        if (
            batch["lane"] != lane
            or batch["test_sha256"] != sha(DATA / "test-evidence.json")
            or batch["weights_sha256"] != expected[lane]
            or [r["id"] for r in batch["rows"]] != ids
        ):
            raise ValueError(f"Input or model mismatch in {lane}")
        rows[lane] = {r["id"]: r for r in batch["rows"]}
    kp = dest / "key.json"
    if not kp.exists():
        key = {}
        for i in ids:
            names = list(LANES)
            secrets.SystemRandom().shuffle(names)
            key[i] = dict(zip("ABC", names))
        store(kp, key)
    key = read(kp)
    if set(key) != set(ids):
        raise ValueError("Wrong blind case set")
    lines = [
        "# What did the resident hear?",
        "",
        "Read the member’s observation and choose a reply you would want to answer. Letters are shuffled for each case. A tie or none is a valid choice.",
        "",
    ]
    for c in cases:
        for side, observation in enumerate(c["observations"]):
            i = f"{c['id']}-{side}"
            mapping = key[i]
            if set(mapping) != set("ABC") or set(mapping.values()) != set(LANES):
                raise ValueError("Invalid blind key")
            lines.extend(
                [
                    f"## {i}",
                    "",
                    c["topic"],
                    "",
                    f"**Member** {observation}",
                    "",
                    f"**Visitor** {c['question']}",
                    "",
                ]
            )
            text = prompt(
                {
                    "topic": c["topic"],
                    "history": [
                        {"speaker": "Member", "text": observation},
                        {"speaker": "Visitor", "text": c["question"]},
                    ],
                }
            )
            for letter in "ABC":
                r = rows[mapping[letter]][i]
                if (
                    r["prompt_sha256"] != digest(text)
                    or r["side"] != side
                    or len(r["scores"]) != 2
                    or not 1 <= r["generated_tokens"] <= 64
                    or not (r["ended"] or r["generated_tokens"] == 64)
                ):
                    raise ValueError("Prompt or generation mismatch")
                lines.extend([f"### {letter}", "", r["reply"] or "[No reply]", ""])
                if not r["ended"]:
                    lines.extend(["[Token limit reached.]", ""])
    rendered = (
        "\n".join(line.rstrip() for line in "\n".join(lines).strip().splitlines())
        + "\n"
    )
    ballot = dest / "BALLOT.md"
    if ballot.exists():
        if ballot.read_text() != rendered:
            raise ValueError("Ballot differs from the receipts")
    else:
        atomic_text(ballot, rendered)
    return cases, rows, key


def recount_evidence(dest):
    cases, rows, key = evidence_packet(dest)
    marks = read(dest / "judgments.json")
    if set(marks) != set(key):
        raise ValueError("Incomplete blind judgments")
    summary = {}
    for lane in LANES:
        spoken = []
        preferred = []
        margins = []
        correct = 0
        for c in cases:
            passes = []
            pref = []
            for side in (0, 1):
                i = f"{c['id']}-{side}"
                if set(marks[i]) != set("ABC"):
                    raise ValueError("Missing blind mark")
                consistent = {}
                for letter, name in key[i].items():
                    r = rows[name][i]
                    outcome, reason = marks[i][letter]
                    if outcome not in {"pass", "miss", "unclear"} or not reason.strip():
                        raise ValueError("Invalid judgment")
                    if outcome == "pass" and (not r["ended"] or not r["reply"]):
                        raise ValueError("Incomplete credited")
                    if (
                        consistent.setdefault((r["reply"], r["ended"]), outcome)
                        != outcome
                    ):
                        raise ValueError("Inconsistent marks")
                    if name == lane:
                        passes.append(outcome == "pass")
                scores = rows[lane][i]["scores"]
                margin = scores[side] - scores[1 - side]
                pref.append(margin > 0)
                margins.append(margin)
            if all(passes):
                spoken.append(c["id"])
            if all(pref):
                preferred.append(c["id"])
            correct += sum(passes)
        summary[lane] = len(spoken)
        print(
            lane,
            "free pairs",
            spoken,
            "individual",
            correct,
            "/ 8; preferred full sentences",
            preferred,
            "individual",
            sum(m > 0 for m in margins),
            "/ 8; capped",
            sum(not r["ended"] for r in rows[lane].values()),
        )
    print(
        "Primary evidence decision:",
        "promising"
        if summary["new"] >= 2
        and summary["new"] > max(summary["parent"], summary["previous"])
        else "criterion not met",
    )


def verify_visits(dest, head_dir=ROOT / "results/floor-readout"):
    artifact = read(dest / "visits.json")
    fixtures = read(DATA / "test-floor.json")
    if (
        artifact["adapter_sha256"]
        != sha(ROOT / "results/adapter-observation/adapter_model.safetensors")
        or artifact["head_sha256"] != sha(head_dir / "head.safetensors")
        or artifact["test_sha256"] != sha(DATA / "test-floor.json")
        or [c["id"] for c in fixtures] != [r["id"] for r in artifact["rooms"]]
    ):
        raise ValueError("Visit source mismatch")
    successes = []
    n_correct = 0
    delivered = 0
    for idx, (case, visit) in enumerate(zip(fixtures, artifact["rooms"])):
        rec = visit["room_record"]
        if (
            rec["world"] != table.ROOM
            or replay(rec["events"], table.ROOM) != rec["verified"]
        ):
            raise ValueError("Event replay failed")
        acts = [e for e in rec["events"] if e["kind"] == "act"]
        order = ("invite", "pause") if idx == 1 else ("pause", "invite")
        if len(acts) != 5 or [t["intent"] for t in visit["turns"]] != list(order):
            raise ValueError("Wrong turns")
        state = table.advance(table.fresh(), acts[0]["action"])
        if state["topic"] != case["topic"]:
            raise ValueError("Wrong room topic")
        passed = []
        for j, t in enumerate(visit["turns"]):
            intent = t["intent"]
            text = case[intent]
            a, b = acts[1 + 2 * j : 3 + 2 * j]
            if a["action"] != table.SAY + text or t["latest_sha256"] != digest(text):
                raise ValueError("Wrong guest turn")
            state = table.advance(state, a["action"])
            before = list(state["messages"])
            choice = "speak" if t["margin"] > 0 else "yield"
            gen = t["generation"]
            if choice == "yield":
                if gen is not None:
                    raise ValueError("Generated during yield")
                action = table.PASS
            else:
                if not gen or gen["prompt_sha256"] != digest(
                    prompt({"topic": state["topic"], "history": before})
                ):
                    raise ValueError("Resident did not receive the recorded transcript")
                action = (
                    table.SAY + gen["reply"]
                    if gen["ended"] and gen["reply"]
                    else table.UNDELIVERED
                )
            if (
                t["choice"] != choice
                or b["action"] != action
                or b["revision"] != t["applied_revision"]
            ):
                raise ValueError("Choice and action differ")
            state = table.advance(state, b["action"])
            delta = state["messages"][len(before) :]
            if state["turn"] != "guest" or delta != t["observer_delta"]:
                raise ValueError("Incorrect visitor view")
            good = (choice == "yield" and intent == "pause") or (
                choice == "speak" and intent == "invite" and bool(delta)
            )
            n_correct += good
            passed.append(good)
            delivered += bool(delta)
        if state["messages"] != visit["observer_transcript"]:
            raise ValueError("Incorrect final public transcript")
        if all(passed):
            successes.append(case["id"])
    print(
        "Floor: correct choice and delivery",
        n_correct,
        "of 6; complete pairs",
        successes,
        "; emitted lines",
        delivered,
    )
    return successes


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("action", choices=("ballot", "recount", "visits"))
    cmd = cli.parse_args().action
    if cmd == "ballot":
        evidence_packet(OUT)
    elif cmd == "recount":
        recount_evidence(OUT)
    else:
        verify_visits(OUT)
