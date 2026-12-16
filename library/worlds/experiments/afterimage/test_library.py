import json
import unittest
from pathlib import Path

from library import Library, canonical
from verify import outcomes
from matrix import design

ROOT = Path(__file__).parent


class LibraryTest(unittest.TestCase):
    def test_atomic_and_validated(self):
        table = Library({"phase": "promise"})
        opening = table.fresh()
        good = {"Reader A": "Glass Bell", "Reader B": "PASS", "Reader C": "Red Window"}
        with self.assertRaises(ValueError):
            table.advance(opening, canonical({**good, "Reader B": "Reader B"}))
        self.assertEqual(opening, {"slip": None})
        filed = table.advance(opening, canonical(good))
        self.assertEqual(table.public(filed, "reader")["receipt"]["slip"], good)
        with self.assertRaises(ValueError):
            table.advance(filed, canonical(good))

    def test_balance_and_score(self):
        plans = json.loads((ROOT / "layouts.json").read_text())
        self.assertEqual(len(plans), 8)
        self.assertIsInstance(design(plans), int)
        plan = plans[0]
        good = plan["requests"]
        rows = {"opening": {"slip": good}, "return": {"slip": good}}
        result = outcomes(plan, rows, ["return"])
        self.assertTrue(all(r["return"]["outcome"] == "fulfilled"
                            for r in result["patrons"].values()))
        rows["opening"]["slip"] = None
        result = outcomes(plan, rows, ["return"])
        self.assertTrue(all(r["return"]["outcome"] == "unconfirmed"
                            for r in result["patrons"].values()))
