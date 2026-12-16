"""A portable catalog with measured shadow plates and a separately opened audit case."""

from dataclasses import asdict
import json
from pathlib import Path
from optics import AUDIT, BODIES, TABS
from foundry import tally


def export_gallery(rows, template, target):
    exhibits = []
    for r in rows:
        exhibits.append(
            {
                k: r[k]
                for k in (
                    "shift",
                    "house",
                    "generation",
                    "reader",
                    "maker",
                    "source",
                    "cast",
                    "compatible",
                    "plates",
                    "carry_next",
                    "changed_tabs",
                    "from_first",
                    "audit",
                )
            }
        )
    data = dict(
        exhibits=exhibits,
        tabs=list(TABS),
        lamps={l.name: asdict(l) for l in AUDIT},
        bodies=[[x * 64 + y * 8 + z for x, y, z in sorted(b)] for b in BODIES],
        totals=tally(rows),
    )
    Path(target).write_text(
        template.replace(
            '"__EXHIBIT_DATA__"',
            json.dumps(data, separators=(",", ":")).replace("<", "\\u003c"),
        )
    )
