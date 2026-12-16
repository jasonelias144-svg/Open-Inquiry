import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from world_visits import conversation as room
from world_visits.replay import replay, snapshot
from world_visits.store import RoomError, Store


class TurnTaking(unittest.TestCase):
    def test_yield_hands_back_turn_without_speech_and_retry_is_idempotent(self):
        with TemporaryDirectory() as tmp:
            store = Store(Path(tmp) / "room.db")
            guest, resident, observer = [
                store.enter(r, room.ROOM, r, "enter")["visit"] for r in room.ROLES
            ]
            store.act("guest", guest, 0, room.OPEN + "Sit with the drawing.")
            store.act("guest", guest, 1, room.SAY + "Please wait.")
            with self.assertRaises(RoomError):
                store.act("observer", observer, 2, room.PASS)
            store.act("resident", resident, 2, room.PASS)
            self.assertTrue(store.act("resident", resident, 2, room.PASS)["duplicate"])
            view = store.observe("observer", observer)
            self.assertEqual(view["turn"], "guest")
            self.assertEqual(
                view["messages"], [{"speaker": "guest", "text": "Please wait."}]
            )
            store.act("guest", guest, 3, room.SAY + "I’m ready.")
            store.act("resident", resident, 4, room.SAY + "What caught your eye?")
            self.assertEqual(
                store.observe("observer", observer)["messages"][-1]["text"],
                "What caught your eye?",
            )
            receipt = snapshot(store, room.ROOM)
            self.assertEqual(replay(receipt["events"], room.ROOM), receipt["verified"])

    def test_failed_generation_is_distinct_from_yield(self):
        state = room.advance(room.fresh(), room.OPEN + "An open space")
        state = room.advance(state, room.SAY + "Say something")
        with self.assertRaises(ValueError):
            room.advance(state, room.SAY + "  ")
        self.assertEqual(
            room.advance(state, room.UNDELIVERED)["messages"], state["messages"]
        )
        self.assertNotEqual(room.UNDELIVERED, room.PASS)

    def test_replace_retry_and_consume_one_request(self):
        with TemporaryDirectory() as tmp:
            store = Store(Path(tmp) / "room.db")
            gst = store.enter("g", room.ROOM, "guest", "enter")["visit"]
            res = store.enter("r", room.ROOM, "resident", "enter")["visit"]
            store.act("g", gst, 0, room.OPEN + "At the table")
            view = store.act("g", gst, 1, room.HOLD + "One hint for later.")
            self.assertEqual(view["request"]["status"], "held")
            with self.assertRaises(ValueError):
                store.act("r", res, 2, room.SAY + "Too early.")
            store.act("r", res, 2, room.PASS)
            with self.assertRaises(ValueError):
                store.act("g", gst, 3, room.HOLD + "Another open request?")
            store.act("g", gst, 3, room.REPLACE + "A different hint.")
            store.act("r", res, 4, room.PASS)
            store.act("g", gst, 5, room.RELEASE + "Tell me.")
            waiting = store.act("r", res, 6, room.UNDELIVERED)
            self.assertEqual(
                waiting["request"], {"text": "A different hint.", "status": "held"}
            )
            store.act("g", gst, 7, room.RELEASE + "Try once more.")
            final = store.act("r", res, 8, room.SAY + "Here is a hint.")
            self.assertFalse(final["request"])
            self.assertTrue(
                store.act("r", res, 8, room.SAY + "Here is a hint.")["duplicate"]
            )
            self.assertEqual(
                sum(m["speaker"] == "resident" for m in final["messages"]), 1
            )
            with self.assertRaises(ValueError):
                store.act("g", gst, 9, room.RELEASE + "Again.")
            self.assertEqual(snapshot(store, room.ROOM)["verified"]["revision"], 9)

    def test_cancel_requires_quiet_then_allows_new_question(self):
        state = room.advance(room.fresh(), room.OPEN + "At the table")
        for action in (
            room.HOLD + "Ask about the cup later.",
            room.PASS,
            room.CANCEL + "Drop it.",
        ):
            state = room.advance(state, action)
        self.assertEqual(state["request"], {"status": "cancelled"})
        self.assertIsNone(room.public(state, "resident")["text_action_prefix"])
        with self.assertRaises(ValueError):
            room.advance(state, room.SAY + "About the cup")
        state = room.advance(state, room.PASS)
        self.assertNotIn("request", state)
        state = room.advance(state, room.SAY + "What is the time?")
        self.assertEqual(room.public(state, "resident")["text_action_prefix"], room.SAY)

    def test_guest_departure_and_expiry_invalidate_an_outstanding_release(self):
        from world_visits.store import LEASE

        for reason in ("left", "expired"):
            with self.subTest(reason=reason), TemporaryDirectory() as tmp:
                when = [1000.0]
                store = Store(Path(tmp) / "room.db", clock=lambda when=when: when[0])
                gst = store.enter("g", room.ROOM, "guest", "in")["visit"]
                res = store.enter("r", room.ROOM, "resident", "in")["visit"]
                store.act("g", gst, 0, room.OPEN + "A practice session")
                store.act("g", gst, 1, room.HOLD + "Save a thought.")
                store.act("r", res, 2, room.PASS)
                store.act("g", gst, 3, room.RELEASE + "Now.")
                if reason == "left":
                    store.leave("g", gst)
                else:
                    when[0] += LEASE - 1
                    store.observe("r", res)
                    when[0] += 2
                with self.assertRaises(RoomError):
                    store.act("r", res, 4, room.SAY + "A stale delivery")
                new = store.enter("another guest", room.ROOM, "guest", "in")
                self.assertFalse(new["request"])
                self.assertEqual((new["revision"], new["turn"]), (5, "guest"))
                self.assertEqual(snapshot(store, room.ROOM)["verified"]["revision"], 5)
