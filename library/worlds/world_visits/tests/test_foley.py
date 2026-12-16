import tempfile
import unittest
from pathlib import Path

from world_visits import conversation, foley, repairs, table
from world_visits.replay import snapshot
from world_visits.store import RoomError, Store


class FoleyVisits(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.store = Store(Path(temporary.name) / "visits.db")

    def test_interleaved_rooms_replay_separately(self):
        a = self.store.enter("A", foley.ROOM, "booth-a", "arrive")["visit"]
        folder = self.store.enter("F", table.ROOM, "folder", "arrive")["visit"]
        b = self.store.enter("B", foley.ROOM, "booth-b", "arrive")["visit"]
        door = self.store.list_worlds()
        self.assertEqual(door["present"], [{"actor": "F", "role": "folder"}])
        self.assertEqual(
            [world["world"] for world in door["worlds"]],
            [table.ROOM, foley.ROOM, repairs.ROOM, conversation.ROOM],
        )
        for actor, visit, action in [
            ("B", b, foley.SILENCE),
            ("A", a, "A spinning nickel"),
        ]:
            with self.assertRaises(ValueError):
                self.store.act(actor, visit, 0, action)
        self.assertEqual(self.store.observe("A", a)["revision"], 0)
        with self.assertRaises(RoomError):
            self.store.enter("A", table.ROOM, "observer", "other")
        self.store.act("F", folder, 0, "Right 3")
        for rev in range(6):
            actor, visit = ("A", a) if rev % 2 == 0 else ("B", b)
            self.store.act(actor, visit, rev, foley.SILENCE)
        first_pair = snapshot(self.store, foley.ROOM)["verified"]
        self.assertTrue(first_pair["sealed"])
        self.assertEqual(first_pair["cuts"]["booth-b"], [foley.SILENCE] * 3)
        self.assertEqual(first_pair["cuts"]["booth-b"], first_pair["cuts"]["booth-a"])
        self.assertEqual(snapshot(self.store)["verified"]["revision"], 1)
        self.store.leave("A", a)
        new = self.store.enter("C", foley.ROOM, "booth-a", "takeover")
        updated = self.store.act("C", new["visit"], 6, "Thread another pair")
        self.assertEqual(updated["pair"], 2)
        self.assertEqual(updated["your_track"], [])
        self.assertEqual(snapshot(self.store, foley.ROOM)["verified"]["pair"], 2)
        self.assertEqual(self.store.observe("F", folder)["revision"], 1)
