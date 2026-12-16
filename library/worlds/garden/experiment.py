"""Controls and decision protocol for the open garden."""

import json
import math
import random
from statistics import mean
from world import Garden, Habitat, Plant, Raft, Traits, TRIALS, pulse


def due(tick):
    return tick in (24, 48) or (tick >= 96 and tick % 48 == 0)


def actor_at(tick):
    visit = 1 if tick == 24 else 2 if tick == 48 else tick // 48 + 1
    return "DeepSeek" if visit % 2 else "Qwen"


def house_choice(world, actor):
    beds = world.decisions()
    if actor == "DeepSeek":
        return "water at bed " + str(min(beds, key=lambda b: b["water"])["bed"])
    bed = min(beds, key=lambda b: b["nearby_roots"])["bed"]
    seed = f"seed {'teal' if world.tick % 96 else 'amber'} at bed {bed}"
    return seed if seed in world.choices() else f"place field stone at bed {bed}"


def model_choice(world, actor, seat, rng):
    prompt = (
        f"You are {actor}, tending a two-plane fractal garden. Amber and teal branches can cross. "
        "Their hybrid seeds can move themselves with a field before putting down roots. "
        "You may plant a new lineage, water a bed, turn the local field with a stone, or leave the garden wild. "
        "Try to sustain growth and varied lineages for the next gardener. "
        f"Garden tick {world.tick}; {world.stats()['rooted']} roots; {len(world.rafts)} moving seeds. "
        f"Beds: {json.dumps(world.decisions(), separators=(',', ':'))}."
    )
    return seat.choose(
        prompt, "Choose your one gardening action.", world.choices(), rng
    )


def compare(seeds=(271127, 271128, 271129), ticks=720):
    report = []
    for seed in seeds:
        for mode in TRIALS:
            g = Garden(seed, mode)
            every = []
            last = 0
            for t in range(1, ticks + 1):
                g.step()
                if due(t) and mode != "untended":
                    actor = actor_at(t)
                    g.tend(actor, house_choice(g, actor))
                if t % 60 == 0:
                    total = g.count["segments"]
                    every.append(total - last)
                    last = total
            report.append(
                dict(
                    seed=seed,
                    condition=mode,
                    added_per_60=every,
                    summary=g.stats(),
                    signature=g.signature(),
                )
            )
    return report


def steering_trials():
    result = {}
    for mode in ("learn", "random", "still"):
        early, late, progress = [], [], []
        for i in range(48):
            rng = random.Random(711 + i)
            h = Habitat(618 + i)
            x = rng.uniform(65, 575)
            y = rng.uniform(40, 344)
            p = Plant(1, 0, x, y, Traits(0.7, 0.75, 0.5, 0.5, 0), 0, 120, 1, (2, 3))
            r = Raft(p, x, y)
            window = []
            for t in range(96):
                if t % 4 == 0:
                    h.update(t)
                before = r.reward
                pulse(r, h, t, rng, mode)
                window.append(r.reward - before)
            early.append(mean(window[:16]))
            late.append(mean(window[-48:]))
            progress.append(math.hypot(x - r.x, y - r.y))
        result[mode] = dict(
            samples=len(early),
            early_reward=round(mean(early), 3),
            late_reward=round(mean(late), 3),
            mean_displacement=round(mean(progress), 2),
        )
    return result
