"""Rebuild an excerpt using cast decisions and the full row digest."""

import argparse
import json
from pathlib import Path
from collect import check_decisions
from foundry import Conditions, Foundry, RecordedCrew, verify
from gallery import export_gallery
from session import fingerprint, persist


def reconstruct(stream, folder, shifts):
    events = [json.loads(line)["data"] for line in stream.read_text().splitlines()]
    manifest = next(e for e in events if e["kind"] == "opened")
    rules = Conditions(**manifest["rules"])
    world = Foundry(manifest["seed"], rules)
    for event in (e for e in events if e["kind"] == "cast" and e["shift"] <= shifts):
        row = world.shift(RecordedCrew(event["decisions"]))
        if fingerprint(row) != event["sha256"] or row["shift"] != event["shift"]:
            raise ValueError("live digest or sequence mismatch")
        check_decisions(row)
    if world.age != shifts:
        raise ValueError(f"wanted {shifts} shifts, recovered {world.age}")
    replay = verify(world.turns, world.seed, rules)
    folder.mkdir(parents=True, exist_ok=True)
    persist(
        folder / "receipt.json",
        dict(
            started=manifest["started"],
            seed=world.seed,
            rules=manifest["rules"],
            shifts=world.age,
            digests=[fingerprint(r) for r in world.turns],
            replay=replay,
        ),
    )
    (folder / "casts.jsonl").write_text(
        "".join(json.dumps(row, separators=(",", ":")) + "\n" for row in world.turns)
    )
    export_gallery(
        world.turns,
        Path(__file__).with_name("gallery.html").read_text(),
        folder / "shadow-foundry.html",
    )
    return world.turns


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("stream", type=Path)
    p.add_argument("folder", type=Path)
    p.add_argument("--shifts", type=int, default=6)
    a = p.parse_args()
    reconstruct(a.stream, a.folder, a.shifts)
