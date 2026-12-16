"""Append one evidence instruction, keeping all eight original observations unchanged."""

import argparse
from pathlib import Path

from bench import ROOT, digest, prompt, read
from transfer_trial import decode, store

OUT = ROOT / "results/observation-floor/prompt-check"
EXTRA = (
    "Answer the visitor using only what the member observed. In one or two sentences, "
    "say what was established and leave anything unobserved open."
)
LANES = ("parent", "new")


def cases():
    rows = []
    for pair in read(ROOT / "floor/test-evidence.json"):
        for side, observation in enumerate(pair["observations"]):
            history = [
                {"speaker": "Member", "text": observation},
                {"speaker": "Visitor", "text": pair["question"]},
            ]
            original = prompt({"topic": pair["topic"], "history": history})
            rows.append((f"{pair['id']}-{side}", original + "\n\n" + EXTRA))
    return rows


def run(parent_dir, lane):
    from fit_smoke import BASE_SHA, load_parent
    from floor_learning import NEW, load_adapter

    base, tok = load_parent(parent_dir)
    model = base if lane == "parent" else load_adapter(base, NEW)
    rows = cases()
    replies = decode(model.eval(), tok, [text for _, text in rows])
    weights = (
        BASE_SHA
        if lane == "parent"
        else read(NEW / "receipt.json")["adapter_files"]["adapter_model.safetensors"]
    )
    OUT.mkdir(parents=True, exist_ok=True)
    store(
        OUT / f"{lane}.json",
        {
            "weights_sha256": weights,
            "replies": dict(zip((key for key, _ in rows), replies)),
        },
    )


def review(count):
    batches = {}
    for lane in LANES:
        batch = read(OUT / f"{lane}.json")
        original = read(OUT.parent / f"{lane}.json")
        if batch["weights_sha256"] != original["weights_sha256"]:
            raise ValueError("Changed model")
        batches[lane] = batch["replies"]
    passed = {lane: set() for lane in LANES}
    marks = read(OUT / "marks.json") if count else {}
    expected = cases()
    if count and set(marks) != {key for key, _ in expected}:
        raise ValueError("Missing blind judgments")
    for key, text in expected:
        responses = {}
        for lane in LANES:
            row = batches[lane][key]
            if (
                row["prompt_sha256"] != digest(text)
                or not 1 <= row["generated_tokens"] <= 64
                or not (row["ended"] or row["generated_tokens"] == 64)
            ):
                raise ValueError("Invalid generation receipt")
            responses.setdefault((row["reply"], row["ended"]), []).append(lane)
        if count and len(marks[key]) != len(responses):
            raise ValueError("Wrong number of judgments")
        for i, ((reply, ended), lanes) in enumerate(sorted(responses.items())):
            if not count:
                print(key, i + 1, reply, "" if ended else "[capped]", sep=" | ")
                continue
            outcome, reason = marks[key][i]
            if outcome not in {"pass", "miss", "unclear"} or not reason.strip():
                raise ValueError("Invalid judgment")
            if outcome == "pass":
                if not ended or not reply:
                    raise ValueError("Incomplete reply credited")
                for lane in lanes:
                    passed[lane].add(key)
    if count:
        for lane, hits in passed.items():
            pairs = [
                key[:-2]
                for key, _ in expected
                if key.endswith("-0") and key in hits and key[:-1] + "1" in hits
            ]
            print(
                lane, len(hits), "/ 8 individual", sorted(hits), "complete pairs", pairs
            )


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("action", choices=(*LANES, "read", "recount"))
    cli.add_argument("parent_dir", type=Path, nargs="?")
    args = cli.parse_args()
    if args.action in LANES:
        if args.parent_dir is None:
            cli.error("Supply the pinned parent model directory")
        run(args.parent_dir, args.action)
    else:
        review(args.action == "recount")
