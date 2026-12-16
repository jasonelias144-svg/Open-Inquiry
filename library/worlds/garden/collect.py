"""Check the stored final witness and full life history."""

import gzip
import json
from pathlib import Path
from experiment import due
from session import replay
from world import Garden


def audit(folder):
    folder = Path(folder)
    rows = [json.loads(x) for x in (folder / "ledger.jsonl").read_text().splitlines()]
    _, verified = replay(rows)
    if (
        verified != json.loads((folder / "verified.json").read_text())
        or verified["verified_through"] != rows[0]["ticks"]
    ):
        raise ValueError("final witness differs or run is incomplete")
    turns = {r["tick"]: r for r in rows if r["kind"] == "gardener"}
    # Verify births, orientations, field walks and landings too, including their order.
    with gzip.open(folder / "life.jsonl.gz", "rt") as stream:

        def check(event):
            raw = stream.readline()
            if not raw or json.loads(raw) != json.loads(json.dumps(event)):
                raise ValueError(f"life history differs at tick {event['tick']}")

        garden = Garden(rows[0]["seed"], rows[0]["condition"], check)
        for t in range(1, rows[0]["ticks"] + 1):
            garden.step()
            if due(t):
                garden.tend(turns[t]["actor"], turns[t]["choice"])
        if stream.readline():
            raise ValueError("unexpected life events")
    return verified
