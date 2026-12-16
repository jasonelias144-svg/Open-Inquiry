"""Compare three policies on identical synthetic sequences of road closures.

A trip costs one time unit if the road is open, three via a detour, and
five after encountering a closure. An inspection costs one extra unit and
reports the road's current state. A detour gives no observation by itself.
"""


def journey(states, policy):
    remembers_closure = False
    elapsed = inspections = 0
    for closed in states:
        if remembers_closure and policy == "inspect":
            elapsed += 1
            inspections += 1
            remembers_closure = closed
        if remembers_closure and policy != "direct":
            elapsed += 3
        else:
            elapsed += 5 if closed else 1
            remembers_closure = closed
    return elapsed, inspections


def main():
    cases = {"brief": [True] + [False] * 7, "long": [True] * 6 + [False] * 2}
    for label, schedule in cases.items():
        values = [journey(schedule, method) for method in ("direct", "remember", "inspect")]
        print(label, values)
        assert values == {
            "brief": [(12, 0), (26, 0), (13, 1)],
            "long": [(32, 0), (26, 0), (28, 6)],
        }[label]


if __name__ == "__main__":
    main()
