"""Pace foundry shifts and preserve each casting decision for replay."""

import hashlib
import json
import time
from dataclasses import asdict
from datetime import datetime, timezone
from pathlib import Path
from foundry import Conditions, Foundry, verify
from gallery import export_gallery


def fingerprint(row):
    raw = json.dumps(row, separators=(",", ":"), sort_keys=True, ensure_ascii=False)
    return hashlib.sha256(raw.encode()).hexdigest()


def persist(path, data):
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(data, indent=2) + "\n")
    tmp.replace(path)


def broadcast(data):
    print("FOUNDRY " + json.dumps(data, separators=(",", ":")), flush=True)


def run(
    folder,
    crew,
    pilots,
    template,
    models,
    seed=271128,
    seconds=7200,
    shifts=144,
    emit=broadcast,
):
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=False)
    rules = Conditions(**pilots["chosen"])
    world = Foundry(seed, rules)
    start = time.monotonic()
    manifest = dict(
        seed=seed,
        rules=asdict(rules),
        planned_shifts=shifts,
        seconds=seconds,
        models=models,
        started=datetime.now(timezone.utc).isoformat(),
        opening_shifts=min(6, shifts),
    )
    persist(folder / "manifest.json", manifest)
    persist(folder / "pilots.json", pilots)
    emit(dict(kind="opened", **manifest))
    opening = manifest["opening_shifts"]
    with (folder / "casts.jsonl").open("w", buffering=1) as stream:
        for shift in range(1, shifts + 1):
            if shift > opening:
                due = start + seconds * (shift - opening) / (shifts - opening)
                time.sleep(max(0, due - time.monotonic()))
                if seconds and shift < shifts and time.monotonic() > start + seconds:
                    break
            row = world.shift(crew)
            stream.write(json.dumps(row, separators=(",", ":")) + "\n")
            emit(
                dict(
                    kind="cast",
                    shift=shift,
                    house=row["house"],
                    source=row["source"],
                    cast=row["cast"],
                    compatible=row["compatible"],
                    changed_tabs=row["changed_tabs"],
                    decisions=row["decisions"],
                    sha256=fingerprint(row),
                )
            )
    checked = verify(world.turns, seed, rules)
    persist(folder / "verified.json", checked)
    export_gallery(world.turns, template, folder / "gallery.html")
    emit(
        dict(
            kind="finished",
            seconds_elapsed=round(time.monotonic() - start, 2),
            **checked,
        )
    )
    return checked
