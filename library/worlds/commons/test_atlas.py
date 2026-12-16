import tempfile
import unittest
from pathlib import Path
from .atlas import Atlas, fresh
from concurrent.futures import ThreadPoolExecutor


class Expedition(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.path = Path(self.tmp.name) / "places.sqlite"
        self.world = Atlas(self.path)

    def act(self, actor, op, **kwargs):
        v = self.world.view(actor)
        p = v["person"]
        cmd = dict(
            op=op,
            turn=p["turn"],
            rev=v["current"].get("rev"),
            **{"from": p["place"]},
            **kwargs,
        )
        return self.world.apply(actor, str(p["turn"]), cmd)

    def test_all_worlds_and_works(self):
        self.act("A", "enter")
        for k in (k for k in fresh()["nodes"] if k != "hub"):
            self.act("A", "go", to=k)
            choice = self.world.view("A")["current"]["work"][0]
            self.act("A", "work", choice=choice, text="A boat returns under the moon")
            self.act("A", "go", to="hub")
        self.assertEqual(self.world.audit()["places"], 7)

    def test_governance_and_path(self):
        for a in ("A", "B"):
            self.act(a, "enter")
            self.act(a, "go", to="poetry")
        self.act("A", "found", kind="poetry", title="Wake", rule="relay")
        for a in ("A", "B"):
            self.act(a, "go", to="isle-8")
        self.act("A", "work", choice="Write a line", text="A nail holds the tide")
        with self.assertRaises(ValueError):
            self.act("A", "work", choice="Write a line", text="Repeat")
        with self.assertRaises(ValueError):
            self.act("B", "rule", rule="open")
        self.act("B", "work", choice="Write a line", text="Salt outlasts the door")
        self.act("A", "rule", rule="open")
        self.act("A", "link", to="hub")
        self.act("B", "go", to="hub")
        self.act("B", "leave")
        self.assertEqual(Atlas(self.path).audit()["paths"], 14)

    def test_same_revision_and_idempotency(self):
        for a in ("A", "B"):
            self.act(a, "enter")
            self.act(a, "go", to="shadow")
        cmd = {
            "from": "shadow",
            "turn": 2,
            "rev": 0,
            "op": "work",
            "choice": "Turn East",
        }

        def try_work(who):
            try:
                return self.world.apply(who, "flip", cmd)
            except ValueError:
                return None

        with ThreadPoolExecutor(2) as threads:
            results = list(threads.map(try_work, ("A", "B")))
        self.assertEqual(sum(r is not None for r in results), 1)
        actor = "A" if results[0] else "B"
        self.assertTrue(self.world.apply(actor, "flip", cmd)["duplicate"])
        self.assertEqual(self.world.audit()["events"], 5)
