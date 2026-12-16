"""Check the gallery against its decisions."""

import json
from pathlib import Path
import tempfile
from foundry import Conditions, verify
from gallery import export_gallery
from session import fingerprint
from pilots import experiments

ROOT = Path(__file__).resolve().parent


def check_decisions(row):
    for choice in row["decisions"]:
        evidence = choice["evidence"]
        if len(choice["options"]) == 1:
            if not evidence.get("forced"):
                raise ValueError("singleton action lacks its forced marker")
            continue
        menu = evidence["squares"]
        p = evidence["probabilities"]
        selection = ord(evidence["chosen"]) - ord("A")
        if (
            sorted(menu) != sorted(choice["options"])
            or len(p) != len(menu)
            or any(not 0 <= v <= 1 for v in p)
            or abs(sum(p) - 1) > 0.00002
            or not 0 <= selection < len(menu)
            or menu[selection] != choice["chosen"]
            or evidence["square"] != choice["chosen"]
        ):
            raise ValueError(f"invalid model choice on shift {row['shift']}")


def validate(folder):
    manifest = json.loads((folder / "manifest.json").read_text())
    pilots = json.loads((folder / "pilots.json").read_text())
    if (
        pilots != experiments()
        or pilots["chosen"] != manifest["rules"]
    ):
        raise ValueError("calibration mismatch")
    rules = Conditions(**manifest["rules"])
    rows = [
        json.loads(line) for line in (folder / "casts.jsonl").read_text().splitlines()
    ]
    if not 1 <= len(rows) <= manifest["planned_shifts"]:
        raise ValueError("unexpected number of shifts")
    for row in rows:
        check_decisions(row)
    summary = verify(rows, manifest["seed"], rules)
    if summary != json.loads((folder / "verified.json").read_text()):
        raise ValueError("replayed totals disagree with hosted report")
    with tempfile.TemporaryDirectory() as scratch:
        gallery = Path(scratch) / "gallery.html"
        export_gallery(rows, (ROOT / "gallery.html").read_text(), gallery)
        if gallery.read_bytes() != (folder / "gallery.html").read_bytes():
            raise ValueError("gallery differs from independent reconstruction")
    return dict(
        replay=summary,
        planned_shifts=manifest["planned_shifts"],
        ledger_sha256=fingerprint(rows),
    )
