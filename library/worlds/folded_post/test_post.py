import json
import unittest
from copy import deepcopy
from pathlib import Path
from paper import FLAT, START, backward_stamp, creases, folds, passages, reachable
from post import LIMIT, MODE, SEED, Pilot, deck, dispatch, replay, totals


class PaperTest(unittest.TestCase):
    def test_fold_pair_and_exact_undo(self):
        city = folds(START)["Left 4"]
        self.assertEqual(city[-1], ((5, -4), (6, -3), (7, -2), (8, -1)))
        self.assertEqual(folds(city)["Undo last fold"], START)
        for step in folds(city).values():
            for other in folds(step).values():
                self.assertEqual(
                    sorted(abs(v) for c in other[-1] for v in c), list(range(1, 9))
                )
        self.assertEqual(creases(((1, -2, 3), (4, 5)))["Left 1"], ((4, 5, -3, 2, -1),))

    def test_slots_are_between_touching_faces(self):
        for mode in ("matched", "brass", "open"):
            for state in folds(START).values():
                for p in range(1, 9):
                    for q in passages(state[-1], p, mode):
                        self.assertIn(p, passages(state[-1], q, mode))
            self.assertFalse(any(passages(FLAT, p, mode) for p in range(1, 9)))
        self.assertEqual(passages(((2, 7),), 2, "matched"), ())
        self.assertEqual(passages(((2, 7),), 2, "brass"), (7,))

    def test_known_relay_and_fresh_return(self):
        city = START
        p = 4
        rows = []
        for label, dest in (("Right 3", 7), ("Right 1", 6)):
            city = folds(city)[label]
            self.assertIn(dest, passages(city[-1], p, "brass"))
            rows.append(dict(before=p, after=dest, fold=label))
            p = dest
        self.assertFalse(backward_stamp(rows, "brass")["worked"])
        self.assertEqual(len(reachable(6, "brass", 2)[4]), 2)

    def test_replay_and_tamper(self):
        from pilot import survey
        _, atlas = survey()
        pairs = deck(atlas)
        self.assertEqual(len(set(map(frozenset, pairs))), 12)
        m = dict(pairs=pairs, seed=SEED, mode=MODE, limit=LIMIT)
        rows = [dispatch(1, pairs[0], Pilot(True))]
        rows.append(dispatch(2, pairs[0], Pilot(True), prior=rows[0]))
        self.assertEqual(replay(rows, m), totals(rows))
        other = deepcopy(rows)
        other[0]["bells"][0]["after"] = 99
        with self.assertRaises(ValueError):
            replay(other, m)
