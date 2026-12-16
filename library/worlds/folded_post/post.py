"""Two postal workers share one physical sheet and one letter, with a return postmark."""

from collections import Counter
from functools import lru_cache
import hashlib
import json
import random
from paper import (
    ADDRESSES,
    START,
    PAUSE,
    address,
    backward_stamp,
    folds,
    passages,
    slots,
)

WORKERS = ("DeepSeek", "Qwen")
MODE = "brass"
SEED = 11272673
LIMIT = 6
PAIRS = 12


def seed_rng(seed, *fields):
    data = json.dumps([seed, *fields]).encode()
    return random.Random(int.from_bytes(hashlib.sha256(data).digest()[:12], "big"))


def deck(atlas, seed=SEED, pairs=PAIRS):
    plans = atlas[MODE]
    boxes = {n: [] for n in (1, 2, 3, 4)}
    for a in range(1, 9):
        for b in range(a + 1, 9):
            f, g = plans.get(f"{a}-{b}"), plans.get(f"{b}-{a}")
            if f and g and (a, b) != (4, 6):
                boxes[max(len(f), len(g))].append([a, b])
    order = [[4, 6]]
    rng = seed_rng(seed, "postcards")
    for box in boxes.values():
        rng.shuffle(box)
    for difficulty in (1, 3, 2, 3, 4, 2, 1, 4, 3, 2, 4):
        if len(order) >= pairs:
            break
        choices = boxes[difficulty]
        if not choices:
            choices = next(xs for xs in boxes.values() if xs)
        a, b = choices.pop()
        order.append([a, b] if rng.randrange(2) else [b, a])
    if len(order) != pairs:
        raise ValueError("unsupported edition length")
    return order


def names(panels):
    return ", ".join(address(p) for p in panels) or "none"


def layers(stack):
    return " / ".join(
        " ".join(address(p) + ("+" if p > 0 else "-") for p in col) for col in stack
    )


@lru_cache(maxsize=60000)
def sign(history, panel, goal, mode):
    # The public sorting desk can look exactly one further folding bell ahead.
    if panel == goal:
        return 0
    for future in folds(history).values():
        if goal in passages(future[-1], panel, mode):
            return 1
    return 2


def legend(rank):
    return (
        "delivery possible this bell",
        "delivery possible next bell",
        "beyond the signpost",
    )[rank]


class Pilot:
    def __init__(self, guided):
        self.guided = guided

    def __call__(self, actor, brief, question, actions, ranks, rng):
        options = (
            [v for v in actions if ranks[v] == min(ranks.values())]
            if self.guided
            else actions
        )
        return rng.choice(options), {}


class ModelDesk:
    def __init__(self, seats):
        self.seats = seats

    def __call__(self, actor, brief, question, actions, ranks, rng):
        return self.seats[actor].choose(brief, question, actions, rng)


class RecordedDesk:
    def __init__(self, choices):
        self.choices = iter(choices)

    def __call__(self, actor, brief, question, actions, ranks, rng):
        entry = next(self.choices)
        if entry["actor"] != actor or entry["menu"] != actions:
            raise ValueError("recorded menu mismatch")
        return entry["pick"], entry["evidence"]


def stamp(rows):
    return ", then ".join(f"{r['fold']} to {address(r['after'])}" for r in rows)


def dispatch(number, pair, desk, seed=SEED, limit=LIMIT, mode=MODE, prior=None):
    outward = number % 2 == 1
    a, b = pair if outward else reversed(pair)
    # The two workers exchange jobs on the way back and on successive outward routes.
    folder = WORKERS[((number - 1) // 2 + int(not outward)) % 2]
    carrier = next(w for w in WORKERS if w != folder)
    previous = ""
    if not outward:
        if not prior or prior["start"] != b or prior["goal"] != a:
            raise ValueError("missing outward record")
        previous = (
            "\nThe outward crew's postmark on this letter: "
            + stamp(prior["bells"])
            + (
                ". Delivered."
                if prior["arrived"]
                else ". Time expired. The depot supplied the return letter."
            )
        )
    rows = []
    decisions = []
    history = START
    position = a
    rng = seed_rng(seed, "workers", number)

    def decide(actor, brief, q, actions, ranks):
        if len(actions) == 1:
            choice, evidence = actions[0], {"forced": True}
        else:
            choice, evidence = desk(actor, brief, q, actions, ranks, rng)
        if choice not in actions:
            raise ValueError("illegal postal choice")
        decisions.append(
            dict(actor=actor, menu=actions, pick=choice, evidence=evidence)
        )
        return choice

    for bell in range(1, limit + 1):
        before = position
        header = (
            f"A paper post office. Deliver from {address(a)} to {address(b)} by bell {limit}. "
            f"Bell {bell}. Letter now at {address(position)}. At each bell the folder acts, then the carrier may pass through one touching slot or wait. "
            "Left or Right N folds that many columns inward. Undo opens the last crease. "
            "A brass slot fits any shape. + means printed face up. Each column below is bottom to top. "
            "The public signpost sees this bell and one bell ahead." + previous
        )
        candidates = folds(history)
        ranks = {}
        notes = []
        for name, new in candidates.items():
            dests = passages(new[-1], position, mode)
            ranks[name] = min(sign(new, p, b, mode) for p in (position, *dests))
            notes.append(f"{name}: slots to {names(dests)}; {legend(ranks[name])}")
        fold = decide(
            folder,
            header + "\nCity: " + layers(history[-1]) + "\n" + "\n".join(notes),
            "Which fold should the post office make?",
            list(candidates),
            ranks,
        )
        history = candidates[fold]
        targets = passages(history[-1], position, mode)
        steps = {"Wait": position, **{"Enter " + address(p): p for p in targets}}
        ranks = {k: sign(history, p, b, mode) for k, p in steps.items()}
        lines = [k + " — " + legend(ranks[k]) for k in steps]
        chosen = decide(
            carrier,
            header
            + f"\nThe folder chose {fold}. New city: "
            + layers(history[-1])
            + "\n"
            + "\n".join(lines),
            "Which passage will you take with the letter?",
            list(steps),
            ranks,
        )
        position = steps[chosen]
        rows.append(
            dict(
                bell=bell,
                fold=fold,
                before=before,
                after=position,
                doors=list(targets),
                columns=history[-1],
                folder=folder,
                carrier=carrier,
            )
        )
        if position == b:
            break
    return dict(
        number=number,
        way="out" if outward else "return",
        start=a,
        goal=b,
        folder=folder,
        carrier=carrier,
        bells=rows,
        decisions=decisions,
        arrived=position == b,
        final=position,
        reverse_test=backward_stamp(prior["bells"], mode)
        if prior and prior["arrived"]
        else None,
    )


def totals(records):
    tests = [r["reverse_test"] for r in records if r["reverse_test"] is not None]
    return dict(
        dispatches=len(records),
        deliveries=sum(r["arrived"] for r in records),
        paid_bells=sum(len(r["bells"]) for r in records),
        complete_return_pairs=sum(
            r["arrived"] and records[i - 1]["arrived"]
            for i, r in enumerate(records)
            if r["way"] == "return"
        ),
        copied_reverse_possible=sum(t["worked"] for t in tests),
        reverse_tests=len(tests),
    )


def digest(data):
    return hashlib.sha256(
        json.dumps(data, sort_keys=True, separators=(",", ":")).encode()
    ).hexdigest()


def replay(records, manifest):
    results = []
    for i, row in enumerate(records, 1):
        desk = RecordedDesk(
            [c for c in row["decisions"] if not c["evidence"].get("forced")]
        )
        rebuilt = dispatch(
            i,
            manifest["pairs"][(i - 1) // 2],
            desk,
            manifest["seed"],
            manifest["limit"],
            manifest["mode"],
            results[-1] if i % 2 == 0 else None,
        )
        if digest(rebuilt) != digest(row):
            raise ValueError(f"incorrect postmark at dispatch {i}")
        results.append(rebuilt)
    return totals(results)
