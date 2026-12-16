import unittest
from world import Garden
from experiment import due, actor_at, house_choice
from session import replay


class Keeper:
    def choose(self, prompt, question, options, rng):
        return "water at bed 3", {"square": "water at bed 3"}


class GardenTest(unittest.TestCase):
    def test_real_contacts_motion_and_parentage(self):
        for mode in ("open", "still", "separate"):
            events = []
            g = Garden(271127, mode, events.append)
            for t in range(160):
                g.step()
            births = [e for e in events if e["kind"] == "hybrid"]
            landings = [e for e in events if e["kind"] == "landing"]
            if mode == "separate":
                self.assertFalse(births)
                self.assertFalse(landings)
            else:
                self.assertTrue(births and landings)
                self.assertTrue(
                    all(
                        set(e["planes"]) == {0, 1}
                        and e["gap"] <= 6
                        and len(set(e["parents"])) == 2
                        for e in births
                    )
                )
                self.assertTrue(all(e["field_updates"] == e["age"] for e in landings))
                self.assertEqual(
                    any(e["displacement"] > 0 for e in landings), mode == "open"
                )
            self.assertTrue(
                all(
                    0 <= v <= 1
                    for array in [g.land.water, g.land.soil]
                    for v in array.flat
                )
            )
            self.assertLessEqual(len(g.plants) + len(g.rafts), 90)

    def test_decision_replay(self):
        g = Garden(744)
        rows = [dict(kind="session", seed=744, tick=0, condition="open")]
        for t in range(101):
            if t:
                g.step()
                if due(t):
                    actor = actor_at(t)
                    choice = house_choice(g, actor)
                    g.tend(actor, choice)
                    rows.append(
                        dict(
                            kind="gardener",
                            actor=actor,
                            tick=t,
                            choice=choice,
                            menu={"square": choice},
                        )
                    )
            if t % 10 == 0:
                rows.append(
                    dict(
                        kind="checkpoint",
                        tick=t,
                        stats=g.stats(),
                        signature=g.signature(),
                    )
                )
        _, v = replay(rows)
        self.assertEqual(v["verified_through"], 100)
        rows[-1]["signature"] = "wrong"
        with self.assertRaises(ValueError):
            replay(rows)

    def test_selected_garden_planted_and_watered(self):
        g = Garden()
        base = len(g.plants)
        g.tend("keeper", "seed amber at bed 3")
        self.assertEqual(len(g.plants), base + 1)
        pos = g.land.site(*g.station(1))
        before = g.land.water[pos]
        g.tend("keeper", "water at bed 2")
        self.assertGreater(g.land.water[pos], before)
        for _ in range(3):
            g.tend("keeper", "place field stone at bed 6")
        self.assertEqual(len(g.land.poles), 3)


if __name__ == "__main__":
    unittest.main()
