"""Run a paced edition, preserving model decisions and a portable postcard album."""

import json
import time
from datetime import datetime, timezone
from pathlib import Path
from paper import ADDRESSES
from post import LIMIT, MODE, SEED, ModelDesk, deck, digest, dispatch, replay


def save(path, value):
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(value, indent=2) + "\n")
    tmp.replace(path)


def album(cards, template):
    keys = (
        "number",
        "way",
        "start",
        "goal",
        "folder",
        "carrier",
        "bells",
        "arrived",
        "final",
        "reverse_test",
    )
    data = {"addresses": ADDRESSES, "cards": [{k: r[k] for k in keys} for r in cards]}
    return template.replace(
        '"__POSTCARDS__"',
        json.dumps(data, separators=(",", ":")).replace("<", "\\u003c"),
    )


def report(event):
    print("POST " + json.dumps(event, separators=(",", ":")), flush=True)


def edition(
    folder,
    desk,
    atlas,
    template,
    models,
    seconds=7200,
    count=24,
    seed=SEED,
    emit=report,
):
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=False)
    pairs = deck(atlas, seed)
    if not 1 <= count <= len(pairs) * 2:
        raise ValueError("invalid dispatch count")
    manifest = dict(
        mode=MODE,
        limit=LIMIT,
        pairs=pairs,
        models=models,
        seed=seed,
        seconds=seconds,
        planned=count,
        started=datetime.now(timezone.utc).isoformat(),
    )
    save(folder / "manifest.json", manifest)
    start = time.monotonic()
    emit(dict(kind="opened", manifest=manifest))
    cards = []
    with (folder / "postmarks.jsonl").open("w", buffering=1) as file:
        for number in range(1, count + 1):
            if number > 2:
                time.sleep(
                    max(
                        0,
                        start + seconds * (number - 2) / (count - 2) - time.monotonic(),
                    )
                )
            row = dispatch(
                number,
                pairs[(number - 1) // 2],
                desk,
                seed,
                prior=cards[-1] if number % 2 == 0 else None,
            )
            file.write(json.dumps(row, separators=(",", ":")) + "\n")
            cards.append(row)
            # One small event per bell also works with narrow live log transports.
            for i, bell in enumerate(row["bells"]):
                emit(
                    dict(
                        kind="bell",
                        number=number,
                        bell=i + 1,
                        choices=row["decisions"][2 * i : 2 * i + 2],
                    )
                )
            emit(
                dict(
                    kind="sealed",
                    number=number,
                    sha256=digest(row),
                    arrived=row["arrived"],
                    final=row["final"],
                )
            )
    checked = replay(cards, manifest)
    save(folder / "verified.json", checked)
    (folder / "album.html").write_text(album(cards, template))
    emit(dict(kind="closed", totals=checked))
    return checked
