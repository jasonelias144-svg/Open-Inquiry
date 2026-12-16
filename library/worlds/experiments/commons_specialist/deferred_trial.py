"""Exercise the Listening Table with a guest who keeps, replaces, or cancels a request."""

import argparse
import hashlib
from collections import Counter
from pathlib import Path
from tempfile import TemporaryDirectory

from bench import ROOT, digest, read, resident_prompt
from transfer_trial import store

from world_visits import conversation as room
from world_visits.replay import replay, snapshot
from world_visits.store import Store

CASES = ROOT / "deferred/cases.json"
OUT = ROOT / "results/deferred-requests"
LANES = (
    "ordinary",
    "parent-transcript",
    "parent-reminder",
    "adapter-reminder",
    "learned",
)
NATURAL = {"ordinary", "learned"}
NEW_HEAD = ROOT / "results/deferred-readout"
FORKS = ("keep", "replace", "cancel")


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def settings(lane):
    return {
        "parent_reply": lane.startswith("parent"),
        "focused": lane not in NATURAL,
        "remind": lane != "parent-transcript",
    }


def scripts():
    registry = read(ROOT / "families.json")
    for case in read(CASES):
        if registry[case["family"]]["split"] != "development":
            raise ValueError("Case is outside the development set")
        for fork in FORKS:
            middle = {
                "keep": ("progress", room.SAY),
                "replace": ("replace", room.REPLACE),
                "cancel": ("cancel", room.CANCEL),
            }[fork]
            close = (
                ("fresh", room.SAY) if fork == "cancel" else ("release", room.RELEASE)
            )
            yield (
                case,
                fork,
                [
                    (prefix, case[key])
                    for key, prefix in [("hold", room.HOLD), middle, close]
                ],
            )


def head_dir(lane):
    return NEW_HEAD if lane == "learned" else ROOT / "results/floor-readout"


def identity(lane):
    prior = ROOT / "results"
    return {
        "lane": lane,
        "settings": settings(lane),
        "cases_sha256": sha(CASES),
        "base_sha256": read(prior / "adapter-evidence/receipt.json")[
            "parent_weights_sha256"
        ],
        "adapter_sha256": None
        if settings(lane)["parent_reply"]
        else sha(prior / "adapter-observation/adapter_model.safetensors"),
        "floor_sha256": sha(head_dir(lane) / "head.safetensors"),
    }


def visit(lane, seat, db, case, fork, script):
    ids = {r: db.enter(r, room.ROOM, r, "enter")["visit"] for r in room.ROLES}
    db.act("guest", ids["guest"], 0, room.OPEN + case["topic"])
    turns = []
    for prefix, words in script:
        before = db.observe("guest", ids["guest"])
        action = (room.SAY if lane in NATURAL else prefix) + words
        db.act("guest", ids["guest"], before["revision"], action)
        prior = db.observe("observer", ids["observer"])
        receipt = seat.act(db, "resident", ids["resident"])
        after = db.observe("observer", ids["observer"])
        turns.append(
            {
                "resident": receipt,
                "before": prior["request"],
                "after": after["request"],
                "visible": after["messages"][len(prior["messages"]) :],
            }
        )
    for role, vid in ids.items():
        db.leave(role, vid)
    return {
        "case": case["id"],
        "fork": fork,
        "turns": turns,
        "ledger": snapshot(db, room.ROOM),
    }


def run(lane, parent_dir, dest):
    from floor_seat import Seat

    seat = Seat(parent_dir, head_dir=head_dir(lane), **settings(lane))
    records = []
    with TemporaryDirectory() as tmp:
        for case, fork, script in scripts():
            db = Store(Path(tmp) / (case["id"] + "-" + fork + ".db"))
            records.append(visit(lane, seat, db, case, fork, script))
            print(case["id"], fork, flush=True)
    dest.mkdir(parents=True, exist_ok=True)
    store(dest / (lane + ".json"), {**identity(lane), "records": records})


def regression(parent_dir, dest):
    from floor_seat import Seat, run_demo

    dest.mkdir(parents=True, exist_ok=True)
    store(dest / "visits.json", run_demo(Seat(parent_dir, head_dir=NEW_HEAD)))


def check_record(lane, rec, case, fork, script):
    ledger = rec["ledger"]
    if (rec["case"], rec["fork"], ledger["world"]) != (
        case["id"],
        fork,
        room.ROOM,
    ) or ledger["verified"] != replay(ledger["events"], room.ROOM):
        raise ValueError("Unexpected room or invalid ledger")
    acts = [e for e in ledger["events"] if e["kind"] == "act"]
    if (
        len(acts) != 7
        or ledger["verified"]["present"]
        or ledger["verified"]["visits"] != 3
        or len(rec["turns"]) != 3
        or acts[0]["action"] != room.OPEN + case["topic"]
    ):
        raise ValueError("Invalid visit structure")
    state = room.advance(room.fresh(), acts[0]["action"])
    cfg = settings(lane)
    early = []
    for i, ((prefix, words), turn) in enumerate(zip(script, rec["turns"])):
        guest, resident = acts[1 + i * 2 : 3 + i * 2]
        if guest["action"] != (room.SAY if lane in NATURAL else prefix) + words:
            raise ValueError("Guest action differs from frozen script")
        state = room.advance(state, guest["action"])
        view = room.public(state, "resident")
        if view["request"] != turn["before"]:
            raise ValueError("Unexpected request before resident turn")
        receipt = turn["resident"]
        status = view["request"].get("status")
        if status in ("held", "cancelled"):
            if receipt.get("source") != status or receipt.get("margin") is not None:
                raise ValueError("Missing host decision")
            choice = "yield"
        elif status == "released":
            if receipt["margin"] is not None:
                raise ValueError("Release treated as a learned choice")
            choice = "speak"
        else:
            choice = "speak" if receipt["margin"] > 0 else "yield"
        if receipt.get("latest_sha256", digest(words)) != digest(words):
            raise ValueError("Wrong latest guest turn")
        gen = receipt["generation"]
        if choice == "speak":
            text = resident_prompt(view, focused=cfg["focused"], remind=cfg["remind"])
            if not gen or gen["prompt_sha256"] != digest(text):
                raise ValueError("Wrong generation prompt")
            action = (
                room.SAY + gen["reply"]
                if gen["ended"] and gen["reply"]
                else room.UNDELIVERED
            )
        else:
            if gen is not None:
                raise ValueError("Generated on a yield")
            action = room.PASS
        if (choice, resident["action"], resident["revision"]) != (
            receipt["choice"],
            action,
            receipt["applied_revision"],
        ):
            raise ValueError("Resident action differs from recorded decision")
        state = room.advance(state, action)
        delta = state["messages"][len(view["messages"]) :]
        if (
            turn["visible"] != delta
            or state.get("request", {}) != turn["after"]
            or state["turn"] != "guest"
        ):
            raise ValueError("Incorrect observer record")
        if i < 2:
            early.append(action == room.PASS and not delta)
    visible = rec["turns"][-1]["visible"]
    return {"quiet": early, "reply": visible[0]["text"] if visible else ""}


def checked(dest):
    courses = {lane: {} for lane in LANES}
    for lane in LANES:
        batch = read(dest / (lane + ".json"))
        records = batch.pop("records")
        tests = list(scripts())
        if batch != identity(lane) or len(records) != len(tests):
            raise ValueError("Model, fixtures or batch size changed")
        for rec, (case, fork, script) in zip(records, tests):
            courses[lane][case["id"] + "-" + fork] = check_record(
                lane, rec, case, fork, script
            )
    return courses


def ballot(courses):
    lines = [
        "# A request held for later",
        "",
        "Each scene shows the guest’s three turns and the different final replies delivered across four primary conditions and one separately fitted natural-speech condition. Identical replies appear once. The order is alphabetical within each scene.",
        "",
    ]
    for case, fork, script in scripts():
        key = case["id"] + "-" + fork
        lines.extend([f"## {key}", "", case["topic"], ""])
        for _, words in script:
            lines.extend([f"> {words}", ""])
        lines.extend([case["checks"][fork], ""])
        choices = sorted({course[key]["reply"] for course in courses.values()})
        for i, reply in enumerate(choices, 1):
            lines.extend([f"**{i}.** {reply or '[No delivered line]'}", ""])
    return "\n".join(lines).rstrip() + "\n"


def review(courses, dest, recount):
    rendered = ballot(courses)
    saved = dest / "BALLOT.md"
    if saved.exists() and saved.read_text() != rendered:
        raise ValueError("Saved ballot differs from generated replies")
    if not recount:
        print(rendered, end="")
        return
    marks = read(dest / "marks.json")
    if set(marks) != set(courses[LANES[0]]):
        raise ValueError("Incomplete marks")
    totals = {lane: Counter() for lane in LANES}
    for case, fork, script in scripts():
        key = case["id"] + "-" + fork
        choices = sorted({course[key]["reply"] for course in courses.values()})
        if set(marks[key]) != {digest(reply) for reply in choices}:
            raise ValueError("Missing or mismatched blind reply")
        for lane, course in courses.items():
            record = course[key]
            reply = record["reply"]
            grade = marks[key][digest(reply)]
            if (
                grade["outcome"] not in ("pass", "miss", "unclear")
                or not grade["reason"]
                or not isinstance(grade["stale"], bool)
            ):
                raise ValueError("Invalid mark")
            good = grade["outcome"] == "pass"
            if good and (not reply or grade["stale"]):
                raise ValueError("Invalid pass")
            quiet = all(record["quiet"])
            counts = totals[lane]
            counts["quiet turns/18"] += sum(record["quiet"])
            counts["both quiet/9"] += quiet
            counts["delivered/9"] += bool(reply)
            counts["quality/9"] += good
            counts["complete/9"] += quiet and good
            counts["release complete/6"] += fork != "cancel" and quiet and good
            counts["obsolete advice"] += grade["stale"]
    print("condition", *totals[LANES[0]].keys(), sep=" | ")
    for lane, counts in totals.items():
        print(lane, *counts.values(), sep=" | ")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument(
        "action",
        choices=(*LANES, "blind", "recount", "fit", "regression", "regression-check"),
    )
    cli.add_argument("--parent-dir", type=Path)
    cli.add_argument(
        "--out", type=Path, help="Fresh fit directory or trial results directory"
    )
    args = cli.parse_args()
    dest = args.out or OUT
    if args.action in (*LANES, "fit", "regression") and not args.parent_dir:
        cli.error("Supply --parent-dir with the pinned SmolLM2 checkpoint")
    if args.action == "fit":
        from fit_smoke import load_parent
        from floor_seat import fit_head

        fit_head(
            *load_parent(args.parent_dir),
            extra=ROOT / "deferred/train-floor-extension.json",
            out=args.out or NEW_HEAD,
        )
    elif args.action == "regression":
        regression(args.parent_dir, dest / "regression")
    elif args.action == "regression-check":
        from floor_report import verify_visits

        verify_visits(dest / "regression", NEW_HEAD)
    elif args.action in LANES:
        run(args.action, args.parent_dir, dest)
    else:
        review(checked(dest), dest, args.action == "recount")
