"""Screen slot laws by how often they allow indirect postal routes in both directions."""

import json
from pathlib import Path
from paper import ADDRESSES, MODES, reachable


def survey():
    rows = []
    atlas = {}
    for mode in MODES:
        read = {p: reachable(p, mode, 4) for p in range(1, len(ADDRESSES) + 1)}
        routes = {
            f"{a}-{b}": [list(s) for s in plan]
            for a, d in read.items()
            for b, plan in d.items()
        }
        atlas[mode] = routes
        for budget in (2, 3, 4):
            lengths = [len(r) for r in routes.values() if len(r) <= budget]
            both = sum(
                len(r) <= budget
                and f"{b}-{a}" in routes
                and len(routes[f"{b}-{a}"]) <= budget
                for pair, r in routes.items()
                for a, b in [pair.split("-")]
            )
            rows.append(
                dict(
                    mode=mode,
                    bells=budget,
                    reachable=len(lengths),
                    roundtrip_directions=both,
                    indirect=sum(d > 1 for d in lengths),
                    multihop=sum(
                        len(set([int(pair.split("-")[0]), *(s[1] for s in r)])) >= 3
                        for pair, r in routes.items()
                        if len(r) <= budget
                    ),
                )
            )
    return rows, atlas


def compare_crews(atlas):
    from post import Pilot, SEED, deck, dispatch, totals

    results = {}
    for name, guided in (("random", False), ("guided", True)):
        trials = []
        for seed in (SEED, *range(8701, 8707)):
            pairs = deck(atlas, seed)
            cards = []
            for number in range(1, 2 * len(pairs) + 1):
                prior = cards[-1] if number % 2 == 0 else None
                cards.append(
                    dispatch(
                        number,
                        pairs[(number - 1) // 2],
                        Pilot(guided),
                        seed,
                        prior=prior,
                    )
                )
            trials.append(dict(seed=seed, **totals(cards)))
        results[name] = trials
    return results


if __name__ == "__main__":
    rows, atlas = survey()
    root = Path(__file__).parent
    (root / "trials.json").write_text(json.dumps(rows, indent=2) + "\n")
    (root / "atlas.json").write_text(json.dumps(atlas, separators=(",", ":")) + "\n")
    for row in rows:
        print(row)
    (root / "crew-trials.json").write_text(
        json.dumps(compare_crews(atlas), indent=2) + "\n"
    )
