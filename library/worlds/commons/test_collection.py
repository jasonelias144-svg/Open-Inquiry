import json
from pathlib import Path
import tempfile
import unittest

from .atlas import Atlas
from .report import save, verify


class Collector(unittest.TestCase):
    def test_two_replays(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder)
            a = Atlas(path / "chart.sqlite")
            a.apply("X", "one", {"op": "enter"})
            a.apply("X", "two", {"op": "leave", "turn": 1, "from": "hub"})
            run = {"status": "complete", "residents": ["X"], "receipt": a.audit()}
            with a.db() as db:
                db.execute("INSERT INTO settings VALUES('run',?)", (json.dumps(run),))
                db.execute(
                    "CREATE TABLE thoughts(tick INTEGER, actor TEXT, evidence TEXT, seq INTEGER)"
                )
            self.assertTrue(save(a, path))
            self.assertEqual(verify(path / "Wayfarer-Expedition-1.zip")["events"], 2)
            a.apply("X", "three", {"op": "enter"})
            self.assertTrue(save(a, path))
            self.assertEqual(verify(path / "Wayfarer-Expedition-1.zip")["events"], 2)
