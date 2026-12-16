"""Persist original evidence, replay gardeners' decisions and verify each sampled landscape."""

import gzip
import json
import random
import time
from pathlib import Path
from world import Garden, W, H, SEASON
from view import draw, film
from experiment import due, actor_at, model_choice, compare, steering_trials

OPENING_FRAMES = (0, 4, 8, 12, 16, 24, 32, 40, 48, 56, 64, 80, 96, 108, 120)


def save_json(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")


def replay(record, capture=None):
    first = record[0]
    if first["kind"] != "session":
        raise ValueError("missing session header")
    g = Garden(first["seed"], first["condition"])
    checks = 0
    witness = []
    actions = set()
    last_checkpoint = -1
    for row in record[1:]:
        tick = row["tick"]
        if tick < g.tick:
            raise ValueError("out-of-order log")
        while g.tick < tick:
            g.step()
        if row["kind"] == "gardener":
            if (
                tick in actions
                or not due(tick)
                or actor_at(tick) != row["actor"]
                or row["choice"] != row["menu"].get("square")
            ):
                raise ValueError("unexpected gardener decision")
            g.tend(row["actor"], row["choice"])
            actions.add(tick)
        elif row["kind"] == "checkpoint":
            if tick == last_checkpoint or (due(tick) and tick not in actions):
                raise ValueError("missing or duplicate turn")
            if g.signature() != row["signature"] or g.stats() != row["stats"]:
                raise ValueError(f"replay diverged at tick {tick}")
            if capture:
                capture(g)
            checks += 1
            last_checkpoint = tick
            witness.append(tick)
        else:
            raise ValueError("unknown ledger entry")
    if last_checkpoint != g.tick or not witness or witness[0] != 0:
        raise ValueError("run must end at a recorded checkpoint")
    if actions != {t for t in range(1, g.tick + 1) if due(t)}:
        raise ValueError("missing decisions")
    return g, dict(
        verified_through=g.tick,
        checkpoints=checks,
        gardener_choices=len(actions),
        signature=g.signature(),
        stats=g.stats(),
    )


def session(folder, seats, *, ticks=3600, seconds=10800, seed=271127):
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    frames = folder / "frames"
    frames.mkdir(exist_ok=True)
    meta = dict(
        kind="session",
        tick=0,
        seed=seed,
        condition="open",
        ticks=ticks,
        seconds=seconds,
        world=[W, H],
        season_ticks=SEASON,
        gardeners=list(seats),
    )
    record = []
    highlights = {"hybrid": 0, "landing": 0}

    def announce(item):
        print(
            "GARDEN " + json.dumps(item, ensure_ascii=False, separators=(",", ":")),
            flush=True,
        )

    with (
        (folder / "ledger.jsonl").open("x", buffering=1) as log,
        gzip.open(folder / "life.jsonl.gz", "xt", encoding="utf8") as life,
    ):

        def logrow(row):
            record.append(row)
            log.write(json.dumps(row, ensure_ascii=False, separators=(",", ":")) + "\n")
            announce(row)

        def event(e):
            life.write(json.dumps(e, separators=(",", ":")) + "\n")
            if e["kind"] in highlights and highlights[e["kind"]] < 3:
                highlights[e["kind"]] += 1
                announce({"stream": "life", **e})

        logrow(meta)
        g = Garden(seed, emit=event)
        rng = random.Random(seed + 991)

        def checkpoint():
            row = dict(
                kind="checkpoint", tick=g.tick, signature=g.signature(), stats=g.stats()
            )
            draw(g).save(frames / f"garden-{g.tick:04}.png", compress_level=5)
            logrow(row)

        checkpoint()
        start = time.monotonic()
        for t in range(1, ticks + 1):
            if seconds and t > 120:
                target = start + seconds * (t - 120) / (ticks - 120)
                time.sleep(max(0, target - time.monotonic()))
            g.step()
            if due(t):
                actor = actor_at(t)
                choice, menu = model_choice(g, actor, seats[actor], rng)
                g.tend(actor, choice)
                logrow(
                    dict(kind="gardener", tick=t, actor=actor, choice=choice, menu=menu)
                )
            if t in OPENING_FRAMES or t % 30 == 0 or t == ticks:
                checkpoint()
    _, verified = replay(record)
    save_json(folder / "verified.json", verified)
    pictures = sorted(frames.glob("*.png"))
    selected = pictures[:: max(1, (len(pictures) + 63) // 64)]
    if selected[-1] != pictures[-1]:
        selected.append(pictures[-1])
    film(selected, folder / "garden.gif")
    save_json(
        folder / "controls.json", dict(plots=compare(), steering=steering_trials())
    )
    announce(dict(kind="finished", tick=ticks, verified=verified))
    return verified
