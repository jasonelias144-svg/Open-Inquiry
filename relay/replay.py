"""Enumerate one-move rules on two tiny maps. No outside data required."""


def scores(destinations):
    """Return counts for a fixed guess, a correct label and a swapped label."""
    if len(destinations) != 2:
        raise ValueError("Use exactly two routes.")
    routes = dict(zip(("Alder", "Birch"), destinations, strict=True))

    def hits(answers):
        return sum(a == b for a, b in zip(answers, destinations, strict=True))

    fixed = max(hits([choice, choice]) for choice in destinations)
    accurate = hits([routes["Alder"], routes["Birch"]])
    swapped = hits([routes["Birch"], routes["Alder"]])
    return fixed, accurate, swapped


if __name__ == "__main__":
    cases = [
        ("different stops", ("Bay", "Cove"), (1, 2, 0)),
        ("same stop", ("Bay", "Bay"), (2, 2, 2)),
    ]
    for name, destinations, expected in cases:
        result = scores(destinations)
        if result != expected:
            raise SystemExit(f"Unexpected result for {name}: {result}")
        print(name, *result)
