"""Blind copying in a foundry whose next source is its last cast."""

from dataclasses import asdict, dataclass
import hashlib
import json
import random
from optics import (
    AUDIT,
    MOLDS,
    NAMES,
    PLATES,
    TABS,
    certificate,
    differences,
    expected_survivors,
    mark,
    observed,
    partition,
)

HOUSES = ("Ochre", "Cobalt", "Madder")
START = (9, 38, 53)
WORKERS = ("DeepSeek", "Qwen")


def dice(seed, shift, purpose):
    digest = hashlib.sha256(f"{seed}/{shift}/{purpose}".encode()).digest()
    return random.Random(int.from_bytes(digest[:8], "big"))


@dataclass(frozen=True)
class Conditions:
    extra: int
    lit: int

    def __post_init__(self):
        if not 0 <= self.extra <= 5 or not max(1, self.extra) <= self.lit <= len(NAMES):
            raise ValueError("invalid exposure budget")


def plate_row(lamp, code):
    return dict(lamp=lamp, pins=[list(p) for p in sorted(PLATES[lamp][code])])


def plate_text(row):
    pts = set(map(tuple, row["pins"]))
    x = [p[0] for p in pts]
    y = [p[1] for p in pts]
    return (
        row["lamp"]
        + "\n"
        + "\n".join(
            "".join("#" if (a, b) in pts else "." for a in range(min(x), max(x) + 1))
            for b in range(max(y), min(y) - 1, -1)
        )
    )


def tally(events):
    n = len(events)
    unique = sum(e["compatible"] == 1 for e in events)
    changed = sum(e["source"] != e["cast"] for e in events)
    return dict(
        shifts=n,
        unique=unique,
        ambiguous=n - unique,
        changed=changed,
        unchanged_under_ambiguity=sum(
            e["compatible"] > 1 and e["source"] == e["cast"] for e in events
        ),
        changed_tabs=sum(len(e["changed_tabs"]) for e in events),
        changed_with_audit_witness=sum(
            bool(e["audit"]["parent_only"] or e["audit"]["cast_only"]) for e in events
        ),
        mean_compatible=round(sum(e["compatible"] for e in events) / n, 3) if n else 0,
        distinct_casts=len({e["cast"] for e in events}),
    )


class HouseCrew:
    """Matched pilot policies. Choose useful views and sample compatible molds uniformly."""

    def __init__(self, efficient=True):
        self.efficient = efficient

    def __call__(self, actor, job, brief, menu, weights, rng):
        if job in ("lamp", "archive") and self.efficient:
            score = min(weights)
            tied = [m for m, w in zip(menu, weights) if abs(w - score) < 1e-9]
            return rng.choice(tied), {}
        if job == "shelf":
            return rng.choices(menu, weights=weights, k=1)[0], {}
        return rng.choice(menu), {}


class ModelCrew:
    def __init__(self, seats):
        self.seats = seats

    def __call__(self, actor, job, brief, menu, weights, rng):
        if job == "lamp":
            brief += (
                "\nAverage number of molds that would remain for each lamp, from the public catalog: "
                + str(dict(zip(menu, weights)))
                + "."
            )
            question = "Which lamp will you use for the next exposure?"
        elif job == "archive":
            question = (
                "Which of these matching shadow plates should the next shift inherit?"
            )
        elif job == "shelf":
            question = "Several mold trays fit. Which labeled tray will you open?"
        else:
            question = "All listed molds fit every measured shadow. Choose the one you will physically cast."
        return self.seats[actor].choose(brief, question, menu, rng)


class Foundry:
    def __init__(self, seed, rules):
        self.seed = seed
        self.rules = rules
        self.age = 0
        self.objects = list(START)
        self.archive = [plate_row(name, code) for name, code in zip(NAMES, START)]
        self.turns = []

    def shift(self, crew):
        n = self.age + 1
        bench = self.age % len(HOUSES)
        reader = WORKERS[(n - 1) % 2]
        maker = WORKERS[n % 2]
        source = self.objects[bench]
        weather = dice(self.seed, n, "shutters")
        available = sorted(weather.sample(NAMES, self.rules.lit))
        carry = self.archive[bench]
        plates = [carry]
        candidates = observed(MOLDS, carry["lamp"], carry["pins"])
        decisions = []
        rng = dice(self.seed, n, "crew")
        head = f"Shift {n}, {HOUSES[bench]} bench. Reproduce the sealed object using its measured shadows. The 64 equal-volume molds differ in six reversible insets."

        def decide(actor, job, brief, menu, weights):
            if len(menu) == 1:
                choice = menu[0]
                evidence = {"forced": True}
            else:
                choice, evidence = crew(actor, job, brief, list(menu), weights, rng)
            if choice not in menu:
                raise ValueError("unavailable action")
            decisions.append(
                dict(
                    actor=actor,
                    job=job,
                    options=list(menu),
                    chosen=choice,
                    evidence=evidence,
                )
            )
            return choice

        def public():
            return (
                head
                + "\nPlates so far (# means the ray hit material):\n"
                + "\n".join(plate_text(p) for p in plates)
                + f"\n{len(candidates)} compatible molds."
            )

        for _ in range(self.rules.extra):
            names = [
                name for name in available if name not in {p["lamp"] for p in plates}
            ]
            if not names:
                break
            name = decide(
                reader,
                "lamp",
                public(),
                names,
                [expected_survivors(candidates, x) for x in names],
            )
            row = plate_row(name, source)
            plates.append(row)
            candidates = observed(candidates, name, row["pins"])
        if source not in candidates:
            raise ValueError("source excluded by measured evidence")
        pool = candidates
        while len(pool) > 8:
            i = min(
                (i for i in range(6) if 0 < sum(m >> i & 1 for m in pool) < len(pool)),
                key=lambda i: abs(sum(m >> i & 1 for m in pool) * 2 - len(pool)),
            )
            groups = {
                TABS[i] + " " + v: tuple(m for m in pool if (m >> i) & 1 == b)
                for b, v in enumerate("AB")
            }
            shelf = decide(
                maker,
                "shelf",
                public() + "\nEvery compatible mold is on one of these trays.",
                list(groups),
                [len(ms) for ms in groups.values()],
            )
            pool = groups[shelf]
        choices = {mark(code): code for code in pool}
        selected = decide(
            maker,
            "cast",
            public()
            + "\nMold marks give inset choices in West, East, South, North, Sole, Crown order.",
            list(choices),
            [1] * len(choices),
        )
        cast = choices[selected]
        keep = decide(
            reader,
            "archive",
            public(),
            [p["lamp"] for p in plates],
            [expected_survivors(MOLDS, p["lamp"]) for p in plates],
        )
        archived = next(p for p in plates if p["lamp"] == keep)
        if any(plate_row(p["lamp"], cast) != p for p in plates):
            raise ValueError("uncertified casting")
        prior = self.objects[bench]
        self.objects[bench] = cast
        self.archive[bench] = archived
        self.age = n
        record = dict(
            shift=n,
            house=HOUSES[bench],
            generation=(n - 1) // 3 + 1,
            reader=reader,
            maker=maker,
            lamp_budget=asdict(self.rules),
            open_lamps=available,
            plates=plates,
            source=prior,
            cast=cast,
            compatible=len(candidates),
            changed_tabs=differences(prior, cast),
            from_first=len(differences(START[bench], cast)),
            carry_next=keep,
            decisions=decisions,
            audit=certificate(prior, cast),
        )
        self.turns.append(record)
        return record


class RecordedCrew:
    def __init__(self, decisions):
        self.moves = iter(d for d in decisions if not d["evidence"].get("forced"))

    def __call__(self, actor, job, brief, menu, weights, rng):
        d = next(self.moves)
        if (d["actor"], d["job"], d["options"]) != (actor, job, menu):
            raise ValueError("decision does not fit this public menu")
        return d["chosen"], d["evidence"]


def verify(rows, seed, rules):
    world = Foundry(seed, rules)
    for row in rows:
        regenerated = world.shift(RecordedCrew(row["decisions"]))
        if json.dumps(regenerated, sort_keys=True) != json.dumps(row, sort_keys=True):
            raise ValueError(f"certificate or lineage mismatch at shift {row['shift']}")
    return dict(
        totals=tally(world.turns),
        houses={
            h: dict(
                final=world.objects[i],
                from_first=len(differences(START[i], world.objects[i])),
                carried=world.archive[i]["lamp"],
            )
            for i, h in enumerate(HOUSES)
        },
    )
