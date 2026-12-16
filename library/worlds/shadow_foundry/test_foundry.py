import json
import unittest
from copy import deepcopy
from foundry import Foundry, Conditions, HouseCrew, verify
from optics import BODIES, MOLDS, PLATES, NAMES, certificate


class FoundryTests(unittest.TestCase):
    def test_connected_equal_volume_objects(self):
        self.assertEqual(len(set(BODIES)), 64)
        for body in BODIES:
            self.assertEqual(len(body), 122)
            queue = [next(iter(body))]
            seen = set(queue)
            while queue:
                p = queue.pop()
                for axis in range(3):
                    for step in (-1, 1):
                        q = list(p)
                        q[axis] += step
                        q = tuple(q)
                        if q in body and q not in seen:
                            seen.add(q)
                            queue.append(q)
            self.assertEqual(seen, body)

    def test_independent_light_detects_every_difference(self):
        for a in MOLDS:
            for b in MOLDS[a + 1 :]:
                proof = certificate(a, b)
                self.assertTrue(proof["parent_only"] or proof["cast_only"])

    def test_blind_makers_see_identical_prompts(self):
        a = 9
        b = next(
            m for m in MOLDS if m != a and PLATES[NAMES[0]][a] == PLATES[NAMES[0]][m]
        )

        def prompts(code):
            world = Foundry(123, Conditions(0, 5))
            world.objects[0] = code
            seen = []

            def first(actor, job, brief, menu, weights, rng):
                seen.append((actor, job, brief, menu, weights))
                return menu[0], {}

            world.shift(first)
            return seen

        self.assertEqual(prompts(a), prompts(b))

    def test_chain_replays_and_detects_modified_evidence(self):
        rules = Conditions(2, 5)
        world = Foundry(42, rules)
        last = {}
        for i in range(30):
            row = world.shift(HouseCrew())
            prior = last.get(row["house"])
            if prior:
                self.assertEqual(row["source"], prior["cast"])
                self.assertEqual(row["plates"][0]["lamp"], prior["carry_next"])
            for plate in row["plates"]:
                for m in (row["source"], row["cast"]):
                    self.assertEqual(
                        set(map(tuple, plate["pins"])), PLATES[plate["lamp"]][m]
                    )
            last[row["house"]] = row
        records = json.loads(json.dumps(world.turns))
        self.assertEqual(verify(records, 42, rules)["totals"]["shifts"], 30)
        altered = deepcopy(records)
        altered[-1]["from_first"] += 1
        with self.assertRaises(ValueError):
            verify(altered, 42, rules)


if __name__ == "__main__":
    unittest.main()
