"""Replay the replacement visits with only the first guest request changed."""

import argparse
from pathlib import Path
from tempfile import TemporaryDirectory

import deferred_trial as trial
from bench import ROOT, digest, read
from transfer_trial import store

from world_visits.store import Store

OPENINGS = ROOT / "deferred/alternate-openings.json"
LANE = "adapter-reminder"


def replacements():
    openings = read(OPENINGS)
    for case, fork, script in trial.scripts():
        if fork == "replace":
            alternate = [(script[0][0], openings[case["id"]]), *script[1:]]
            yield case, fork, script, alternate


def run(parent_dir, dest):
    from floor_seat import Seat

    seat = Seat(parent_dir, **trial.settings(LANE))
    result = []
    with TemporaryDirectory() as tmp:
        for case, fork, _, alternate in replacements():
            db = Store(Path(tmp) / (case["id"] + ".db"))
            result.append(trial.visit(LANE, seat, db, case, fork, alternate))
    dest.mkdir(parents=True, exist_ok=True)
    store(
        dest / "visits.json",
        {
            **trial.identity(LANE),
            "openings_sha256": trial.sha(OPENINGS),
            "records": result,
        },
    )


def check(dest, score):
    before = read(trial.OUT / (LANE + ".json"))
    after = read(dest / "visits.json")
    rows = after.pop("records")
    priors = {r["case"]: r for r in before.pop("records") if r["fork"] == "replace"}
    if before != trial.identity(LANE) or after != {
        **before,
        "openings_sha256": trial.sha(OPENINGS),
    }:
        raise ValueError("Models or guest openings differ")
    marks = read(trial.OUT / "marks.json")
    additional = read(dest / "marks.json") if score else {}
    needed = {}
    for (case, fork, original, alternate), current in zip(
        replacements(), rows, strict=True
    ):
        key = case["id"] + "-" + fork
        prior = priors[case["id"]]
        a = trial.check_record(LANE, prior, case, fork, original)
        b = trial.check_record(LANE, current, case, fork, alternate)
        if prior["turns"][-1]["before"] != current["turns"][-1]["before"]:
            raise ValueError("Different active request at release")
        if not all(a["quiet"]) or not all(b["quiet"]):
            raise ValueError("Silence mismatch")
        grades = marks[key]
        new_id = digest(b["reply"])
        if new_id not in grades:
            needed[key] = new_id
        if score:
            grade = grades.get(new_id) or additional[key][new_id]
            if (
                grade["outcome"] not in ("pass", "miss", "unclear")
                or not grade["reason"]
                or type(grade["stale"]) is not bool
                or (grade["outcome"] == "pass" and (not b["reply"] or grade["stale"]))
            ):
                raise ValueError("Invalid follow-up judgment")
            print(
                key,
                grades[digest(a["reply"])]["outcome"],
                "->",
                grade["outcome"],
                "identical reply:",
                a["reply"] == b["reply"],
            )
        elif new_id not in grades:
            print(
                key,
                new_id,
                case["checks"][fork],
                b["reply"] or "[No delivered line]",
                sep=" | ",
            )
    if score and {k: {v} for k, v in needed.items()} != {
        k: set(v) for k, v in additional.items()
    }:
        raise ValueError("The extra judgments do not match the new answers")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("action", choices=("run", "read", "recount"))
    cli.add_argument("--parent-dir", type=Path)
    cli.add_argument("--out", type=Path, default=trial.OUT / "opening-check")
    args = cli.parse_args()
    if args.action == "run":
        if not args.parent_dir:
            cli.error("Supply --parent-dir with the pinned SmolLM2 checkpoint")
        run(args.parent_dir, args.out)
    else:
        check(args.out, args.action == "recount")
