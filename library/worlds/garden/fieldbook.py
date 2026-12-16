"""Export recorded growth as a self-contained, offline scrubbable field notebook."""

import argparse
import json
from pathlib import Path
from session import replay
from world import Garden, W, H


def export(ledger, target):
    rows = [json.loads(line) for line in Path(ledger).read_text().splitlines()]
    _, v = replay(rows)
    decisions = {r["tick"]: r for r in rows if r["kind"] == "gardener"}
    plants = {}
    tracks = {}
    samples = []

    def event(e):
        if e["kind"] == "root":
            plants[e["id"]] = dict(
                id=e["id"],
                plane=e["plane"],
                gen=e["generation"],
                parents=e["parents"],
                root=e["tick"],
                xy=e["at"],
                source=e["source"],
                segments=[],
            )
        elif e["kind"] == "hybrid":
            tracks[e["id"]] = dict(
                id=e["id"], parents=e["parents"], birth=e["tick"], start=e["at"], xy=[]
            )
        elif e["kind"] == "landing":
            tracks[e["id"]]["landing"] = e

    first = rows[0]
    g = Garden(first["seed"], first["condition"], event)
    active = set(g.plants)
    for t in range(v["verified_through"] + 1):
        if t:
            g.step()
        if t in decisions:
            g.tend(decisions[t]["actor"], decisions[t]["choice"])
        actual = set(g.plants)
        for gone in active - actual:
            plants[gone]["gone"] = t
        active = actual
        for p in g.plants.values():
            dest = plants[p.id]["segments"]
            for x0, y0, x1, y1, d in p.segments[len(dest) :]:
                dest.append(
                    [
                        t,
                        round(x0 * 10),
                        round(y0 * 10),
                        round(x1 * 10),
                        round(y1 * 10),
                        d,
                    ]
                )
        for raft in g.rafts.values():
            tracks[raft.plant.id]["xy"].append([round(raft.x, 1), round(raft.y, 1)])
        samples.append(
            dict(
                sun=[round(x, 1) for x in g.land.sun],
                roots=len(g.plants),
                moving=len(g.rafts),
                hybrids=g.count["hybrids"],
                births=g.count["segments"],
                stones=[p[:2] for p in g.land.poles],
            )
        )
    if g.signature() != v["signature"]:
        raise ValueError("field notebook differs from its recorded ledger")
    record = dict(
        w=W,
        h=H,
        plants=list(plants.values()),
        seeds=list(tracks.values()),
        frames=samples,
        turns=[
            dict(tick=r["tick"], actor=r["actor"], choice=r["choice"])
            for r in decisions.values()
        ],
        springs=g.land.springs,
        signature=v["signature"],
    )
    page = Path(__file__).with_name("fieldbook.html").read_text()
    Path(target).write_text(
        page.replace(
            '"__INLINE_GARDEN_DATA__"',
            json.dumps(record, separators=(",", ":")).replace("<", "\\u003c"),
        )
    )
    return v


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("ledger", type=Path)
    cli.add_argument("out", type=Path)
    a = cli.parse_args()
    export(a.ledger, a.out)
