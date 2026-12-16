"""Check the public synthetic fixtures without running a model."""
import unittest
from copy import deepcopy
from bench import ROOT, SUITES, read
from training_data import fit_rows, prepare


class BatchesTest(unittest.TestCase):
    def test_frozen_splits(self):
        seeds = read(ROOT / "training/seeds.json")
        registry = read(ROOT / "training/fits.json")
        first = fit_rows(seeds, registry["smoke"])
        self.assertEqual([s for s, _ in first], ["fit"] * 3 + ["validation"] * 3)
        bad = {"fit": ["reading-attended"], "validation": ["reading-invited"]}
        with self.assertRaises(ValueError):
            fit_rows(seeds, bad)
        fit = fit_rows(seeds, registry["evidence"])
        self.assertEqual(sum(split == "fit" for split, _ in fit), 19)

    def test_opposite_question_keys_are_complements_in_each_room(self):
        from transfer_trial import trial_cases
        original = read(ROOT / "transfer/choices.json")
        reversed_questions = read(ROOT / "transfer/choices-reversed.json")
        cases = trial_cases()
        for pair in original:
            self.assertEqual({original[pair]["yes_case"], reversed_questions[pair]["yes_case"]},
                             {c["id"] for c in cases if c["pair"] == pair})

    def test_training_excludes_new_development_families_and_text(self):
        cases = [c for path in SUITES.values() for c in read(ROOT / path)]
        seeds = read(ROOT / "training/seeds.json")
        groups = read(ROOT / "families.json")
        self.assertEqual(len(prepare(seeds, groups, cases)), 22)
        for field, value in [("family", "station-clock"), ("family", "ink-table"),
                             ("topic", cases[-1]["topic"]), ("reply", cases[-1]["history"][0]["text"])]:
            with self.subTest(field=field, value=value):
                changed = deepcopy(seeds)
                changed[0][field] = value
                with self.assertRaises(ValueError):
                    prepare(changed, groups, cases)


    def test_scripts_and_families(self):
        from deferred_trial import scripts
        from floor_prompt_check import cases
        rows = list(scripts())
        self.assertEqual(len(rows), 9)
        self.assertEqual(len(cases()), 8)
        self.assertEqual(len({(case["id"], fork) for case, fork, _ in rows}), 9)
        reg = read(ROOT / "families.json")
        for group, pairs in (("train-floor", 12), ("test-floor", 3),
                             ("train-evidence", 10), ("test-evidence", 4)):
            fixtures = read(ROOT / "floor" / (group + ".json"))
            self.assertEqual(len(fixtures), pairs)
            split = "training-reserve" if group.startswith("train") else "development"
            self.assertTrue(all(reg[r["family"]]["split"] == split for r in fixtures))
