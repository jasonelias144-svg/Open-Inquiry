"""Choose the illumination schedule on calibration seeds and freeze it for a holdout."""

from dataclasses import asdict
from foundry import Conditions, Foundry, HouseCrew, tally

GRID = ((0, 4), (1, 4), (2, 3), (2, 4), (2, 5), (2, 6), (3, 6))
CALIBRATION = tuple(range(151, 157))
HOLDOUT = tuple(range(901, 907))
RUN_SEED = 271128
SHIFTS = 48


def trials(rules, seeds, efficient=True):
    runs = []
    for seed in seeds:
        world = Foundry(seed, rules)
        crew = HouseCrew(efficient)
        for _ in range(SHIFTS):
            world.shift(crew)
        runs.append(tally(world.turns))
    total = sum(r["shifts"] for r in runs)
    return dict(
        rules=asdict(rules),
        seeds=list(seeds),
        shifts=total,
        unique=sum(r["unique"] for r in runs),
        changed=sum(r["changed"] for r in runs),
        observed_ranges={
            k: [min(r[k] for r in runs), max(r[k] for r in runs)]
            for k in ("changed", "unique")
        },
        changed_without_witness=sum(
            r["changed"] - r["changed_with_audit_witness"] for r in runs
        ),
    )


def experiments():
    grid = [trials(Conditions(*p), CALIBRATION) for p in GRID]
    # We want real opportunities both for recovery and for hidden change.
    picked = min(
        grid,
        key=lambda r: (
            abs(r["unique"] / r["shifts"] - 0.50),
            r["rules"]["extra"],
            r["rules"]["lit"],
        ),
    )
    rules = Conditions(**picked["rules"])
    return dict(
        target_unique_fraction=0.50,
        calibration=grid,
        chosen=asdict(rules),
        holdout=trials(rules, HOLDOUT),
        random_lamps_holdout=trials(rules, HOLDOUT, False),
    )
