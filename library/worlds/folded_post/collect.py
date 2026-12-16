"""Replay local letter deliveries and verify their album."""

import json
import tempfile
from pathlib import Path
from post import LIMIT, MODE, SEED, RecordedDesk, deck, digest, dispatch, replay
from session import album, save
from pilot import survey

ROOT = Path(__file__).resolve().parent


def require_evidence(row):
    for decision in row["decisions"]:
        e = decision["evidence"]
        if len(decision["menu"]) == 1:
            if not e.get("forced") or decision["pick"] != decision["menu"][0]:
                raise ValueError("invalid automatic action")
            continue
        p = e["probabilities"]
        opts = e["squares"]
        idx = ord(e["chosen"]) - ord("A")
        if (
            sorted(opts) != sorted(decision["menu"])
            or not 0 <= idx < len(opts)
            or len(opts) != len(p)
            or any(not 0 <= v <= 1 for v in p)
            or abs(sum(p) - 1) > 2e-5
            or opts[idx] != e["square"]
            or opts[idx] != decision["pick"]
        ):
            raise ValueError("invalid model evidence")


def validate_manifest(m):
    atlas = survey()[1]
    if (m["mode"], m["limit"], m["seed"], m["planned"], m["pairs"]) != (
        MODE,
        LIMIT,
        SEED,
        24,
        deck(atlas),
    ):
        raise ValueError("edition differs from its fixed starting conditions")


def read_opening(stream, out, howmany):
    events = [json.loads(l)["data"] for l in stream.read_text().splitlines()]
    m = next(e["manifest"] for e in events if e["kind"] == "opened")
    validate_manifest(m)
    rows = []
    for i in range(1, howmany + 1):
        seal = next(e for e in events if e["kind"] == "sealed" and e["number"] == i)
        bells = sorted(
            (e for e in events if e["kind"] == "bell" and e["number"] == i),
            key=lambda e: e["bell"],
        )
        if [e["bell"] for e in bells] != list(range(1, len(bells) + 1)):
            raise ValueError("incomplete stamp")
        choices = [
            d for e in bells for d in e["choices"] if not d["evidence"].get("forced")
        ]
        row = dispatch(
            i,
            m["pairs"][(i - 1) // 2],
            RecordedDesk(choices),
            m["seed"],
            m["limit"],
            m["mode"],
            rows[-1] if i % 2 == 0 else None,
        )
        if digest(row) != seal["sha256"]:
            raise ValueError("live hash mismatch")
        require_evidence(row)
        rows.append(row)
    out.mkdir(parents=True, exist_ok=True)
    write_excerpt(out, m, rows)
    return rows


def write_excerpt(out, m, rows):
    save(out / "manifest.json", m)
    (out / "postmarks.jsonl").write_text(
        "".join(json.dumps(r, separators=(",", ":")) + "\n" for r in rows)
    )
    (out / "album.html").write_text(album(rows, (ROOT / "album.html").read_text()))
    save(out / "verified.json", replay(rows, m))


def verify_files(out, complete=True):
    m = json.loads((out / "manifest.json").read_text())
    validate_manifest(m)
    rows = [json.loads(l) for l in (out / "postmarks.jsonl").read_text().splitlines()]
    if complete and len(rows) != m["planned"]:
        raise ValueError("incomplete edition")
    for r in rows:
        require_evidence(r)
    counts = replay(rows, m)
    if counts != json.loads((out / "verified.json").read_text()):
        raise ValueError("postmarks disagree with totals")
    if (out / "album.html").read_text() != album(
        rows, (ROOT / "album.html").read_text()
    ):
        raise ValueError("album differs from postmarks")
    return {"totals": counts, "postmarks_sha256": digest(rows)}
