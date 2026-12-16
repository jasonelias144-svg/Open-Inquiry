"""Check the finite exercise and the arithmetic in the speed-limit proof."""
from fractions import Fraction as Q
import json
from pathlib import Path
import unittest

from examples.audit_phase import audit, gaps, intervals
from examples.speed_limit import measure, profiles

ROOT = Path(__file__).resolve().parents[1]


def direct(n, turn, p):
    """Use inequalities for each endpoint, then mark ticks on the full circle."""
    union = set()
    for x in range(1, n + 1):
        center = max(t for t in range(turn + 1)
                     if t == 0 or (2*t-1)**2*x <= 4*turn**2)
        radius = max(t for t in range(turn + 1)
                     if (t * 2**p)**2*x <= turn**2)
        accepted = {(center+i) % turn for i in range(-radius, radius+1)}
        if not union.isdisjoint(accepted):
            return False
        union.update(accepted)
    return True


class CircularTests(unittest.TestCase):
    def test_published_results(self):
        for name in ("contact", "disjoint"):
            sample = json.loads((ROOT / "examples" / (name + ".json")).read_text())
            args = sample["inputs"], sample["units_per_turn"], sample["precision_bits"]
            self.assertEqual(audit(*args), sample)
            self.assertEqual(direct(*args), sample["every_interval_disjoint"])

    def test_many_small_circles(self):
        for n in range(2, 15):
            for turn in (7, 16, 39, 128):
                for p in range(1, 8):
                    with self.subTest(n=n, turn=turn, p=p):
                        self.assertEqual(direct(n, turn, p),
                                         audit(n, turn, p)["every_interval_disjoint"])

    def test_touch_at_seam(self):
        result = gaps([(8, 12), (2, 4)], 10)
        self.assertEqual(result["min_adjacent_gap_units"], 4)
        self.assertEqual(result["circular_seam_gap_units"], 0)
        self.assertFalse(result["every_interval_disjoint"])

    def test_ties(self):
        # For x = 4, T = 7 the exact center unrounded is 3.5.
        self.assertEqual(list(intervals(4, 7, 3))[-1], (4, 4))
        self.assertFalse(gaps([(7, 9), (5, 7)], 10)["every_interval_disjoint"])

    def test_bad_input(self):
        for args in [(1, 2, 1), (3, 1, 4), (7, 8, 0)]:
            with self.assertRaises(ValueError):
                audit(*args)


class SpeedTests(unittest.TestCase):
    def test_integrals(self):
        self.assertEqual({k: measure(v) for k, v in profiles().items()}, {
            "Uncapped": (Q(3, 2), Q(12)),
            "Rounded": (Q(4, 3), Q(1024, 81)),
            "Trapezoid": (Q(4, 3), Q(128, 9)),
        })

    def test_bad_paths(self):
        for pieces in [[(Q(1), [1])], [(Q(1), [0])]]:
            with self.assertRaises(ValueError):
                measure(pieces)


if __name__ == "__main__":
    unittest.main()
