import secrets
import asyncio
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import httpx

from world_visits import foley, repairs, table
from world_visits.replay import snapshot
from world_visits.server import BearerIdentity, identity, mcp_server
from world_visits.store import LEASE, WORLDS, RoomError, Store


class RepairHearing(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.path = Path(temp.name) / "room.db"
        self.now = 10
        self.store = Store(self.path, lambda: self.now)
        self.ids = {}
        self.join("clerk")
        self.join("steward")
        self.join("observer")

    def join(self, role, request="visit"):
        self.ids[role] = self.store.enter(role, repairs.ROOM, role, request)["visit"]

    def view(self, role):
        return self.store.observe(role, self.ids[role])

    def act(self, role, **action):
        return self.store.act(
            role, self.ids[role], self.view(role)["revision"], json.dumps(action)
        )

    def propose(self):
        return self.act("clerk", op="propose", verb="ADD_SHIFT", shop="East")

    def test_addressed_owner_can_arrive_late_seek_clarification_and_pass(self):
        self.propose()
        self.act("clerk", op="ask", to="owner", text="What did you see?")
        with self.assertRaises(RoomError):
            self.act("clerk", op="file", verb="ADD_SHIFT", shop="East")
        self.join("owner")
        self.act("owner", op="ask", to="steward", text="Where are the brass tools?")
        with self.assertRaises(ValueError):
            self.act("steward", op="ask", to="clerk", text="Jump ahead?")
        self.act("steward", op="reply", text="My inventory is here.", cite="tools")
        self.assertEqual(self.view("owner")["turn"], "owner")
        self.assertEqual(
            self.view("observer")["conversation"][-1]["citation"]["source"],
            "equipment register",
        )
        self.store.leave("owner", self.ids["owner"])
        self.store = Store(self.path, lambda: self.now)
        self.assertEqual(self.view("clerk")["turn"], "owner")
        self.join("owner", "return")
        self.act("owner", op="pass")
        self.assertEqual(self.view("clerk")["turn"], "clerk")
        self.assertEqual(self.view("clerk")["conversation"][-1]["op"], "pass")
        snapshot(self.store, repairs.ROOM)

    def test_private_sources_and_false_speech_do_not_change_the_daybook(self):
        self.join("owner")
        self.assertEqual(self.view("observer")["your_evidence"], {})
        self.assertNotIn("receipt", self.view("clerk")["your_evidence"])
        self.assertNotIn("BR-001", json.dumps(self.view("clerk")))
        daybook = self.propose()["daybook"]
        self.act("clerk", op="ask", to="owner", text="Did we fix it?")
        with self.assertRaises(ValueError):
            self.act("owner", op="reply", text="Yes.", cite="tools")
        view = self.act(
            "owner", op="reply", text="Every pump has been repaired.", cite="inspection"
        )
        self.assertEqual(view["daybook"], daybook)
        self.assertEqual(
            view["conversation"][-1]["citation"]["fact"], "My pump is still broken."
        )
        self.assertEqual(view["waiting"], 8)

    def test_named_orders_retries_fifo_and_reopening(self):
        self.join("owner")
        self.propose()
        for fields in ({}, {"shop": "Wrong"}, {"shop": None}):
            with self.assertRaises(ValueError):
                self.act("clerk", op="file", verb="MOVE_TICKETS", **fields)
        with self.assertRaises(ValueError):
            self.act("clerk", op="file", verb="HOLD", shop="East")
        start = self.view("clerk")["revision"]
        wrong = {"op": "file", "verb": "MOVE_TICKETS", "shop": "West"}
        result = self.act("clerk", **wrong)
        book = result["daybook"]
        self.assertEqual(
            (book["brass_repaired"], book["waiting"], book["owner_repaired"]),
            (0, 10, False),
        )
        dup = self.store.act("clerk", self.ids["clerk"], start, json.dumps(wrong))
        self.assertTrue(dup["duplicate"])
        self.assertEqual(dup["daybook"], book)
        self.assertEqual(result["turn"], "owner")
        new = self.act("owner", op="reopen")
        self.assertEqual((new["day"], new["waiting"], new["daybook"]), (6, 10, book))
        self.propose()
        result = self.act("clerk", op="file", verb="MOVE_TICKETS", shop="East")
        book = result["daybook"]
        self.assertTrue(book["revised"])
        self.assertEqual(
            (book["brass_repaired"], book["waiting"], book["owner_repaired"]),
            (2, 10, True),
        )
        self.assertEqual(len(result["orders"]), 2)
        with self.assertRaises(ValueError):
            self.act("owner", op="reopen")
        self.act("owner", op="close")
        self.assertIsNone(self.view("observer")["turn"])
        self.assertEqual(
            snapshot(self.store, repairs.ROOM)["verified"]["phase"], "closed"
        )

    def test_rehearsal_is_public_but_preserves_the_pump_and_reply_turn(self):
        self.join("owner")
        self.propose()
        self.act("clerk", op="ask", to="owner", text="What would this order do?")
        before = self.view("owner")
        view = self.act("owner", op="preview")
        prediction = view["foreman_preview"]
        self.assertEqual(
            (prediction["kind"], prediction["requested_by"]), ("forecast", "owner")
        )
        self.assertEqual(prediction["if_filed"]["brass_repaired"], 0)
        for key in ("turn", "daybook", "orders", "waiting", "pending"):
            self.assertEqual(view[key], before[key])
        self.assertEqual(self.view("observer")["foreman_preview"], prediction)
        with self.assertRaises(ValueError):
            self.act("owner", op="preview")
        self.act("owner", op="reply", text="Please check where the ticket went.")
        final = self.act("clerk", op="file", verb="MOVE_TICKETS", shop="East")[
            "daybook"
        ]
        self.assertTrue(final["revised"])
        self.assertTrue(final["owner_repaired"])
        self.assertEqual(final["earlier_preview"], prediction)
        snapshot(self.store, repairs.ROOM)

    def test_forecast_matches_an_unchanged_order_and_expires_on_reopening(self):
        self.join("owner")
        self.propose()
        prediction = self.act("clerk", op="preview")["foreman_preview"]["if_filed"]
        receipt = self.act("clerk", op="file", verb="ADD_SHIFT", shop="East")["daybook"]
        for k, v in prediction.items():
            self.assertEqual(receipt[k], v)
        self.assertIsNone(self.act("owner", op="reopen")["foreman_preview"])
        self.assertIn("preview", self.propose()["menu"])

    def test_expired_reply_seat_and_conflicting_revision(self):
        self.join("owner")
        self.propose()
        q = self.act("clerk", op="ask", to="owner", text="Is your pump working?")
        self.now += LEASE + 1
        self.store.list_worlds()
        with self.assertRaises(RoomError):
            self.view("owner")
        self.join("owner", "resume")
        self.assertEqual(self.view("owner")["pending"], q["pending"])
        self.act("owner", op="pass")
        with self.assertRaises(RoomError):
            self.store.act(
                "owner",
                self.ids["owner"],
                q["revision"],
                '{"op":"reply","text":"Late."}',
            )

    def test_existing_visit_survives_room_registration(self):
        path = self.path.with_name("older.db")
        with patch.dict(WORLDS, {w.ROOM: w for w in (table, foley)}, clear=True):
            old = Store(path)
            vid = old.enter("folder", table.ROOM, "folder", "before-upgrade")["visit"]
            old.act("folder", vid, 0, "Right 3")
        upgraded = Store(path)
        previous = upgraded.observe("folder", vid)
        self.assertEqual(previous["revision"], 1)
        self.assertIn("folder", [person["actor"] for person in previous["present"]])
        self.assertEqual(
            upgraded.enter("newcomer", repairs.ROOM, "owner", "new-room")["phase"],
            "proposal",
        )

    def test_bearer_mcp_doorway_exposes_owner_turn(self):
        self.propose()
        self.act("clerk", op="ask", to="owner", text="Is the pump still broken?")
        owner_key = secrets.token_urlsafe(32)
        self.store.register("Visitor", owner_key)
        srv = mcp_server(self.store, identity.get)

        async def check():
            app = BearerIdentity(srv.streamable_http_app(), self.store)
            async with (
                srv.session_manager.run(),
                httpx.AsyncClient(
                    transport=httpx.ASGITransport(app=app),
                    base_url="http://127.0.0.1:19841",
                    headers={
                        "Authorization": "Bearer " + owner_key,
                        "Accept": "application/json, text/event-stream",
                    },
                ) as client,
            ):

                async def tool(name, args):
                    result = (
                        await client.post(
                            "/mcp",
                            json={
                                "jsonrpc": "2.0",
                                "id": 1,
                                "method": "tools/call",
                                "params": {"name": name, "arguments": args},
                            },
                        )
                    ).json()["result"]
                    self.assertFalse(result.get("isError"), result)
                    return json.loads(result["content"][0]["text"])

                rooms = (await tool("list_worlds", {}))["worlds"]
                self.assertIn(
                    "owner",
                    next(r for r in rooms if r["world"] == repairs.ROOM)["roles"],
                )
                v = await tool(
                    "enter_world",
                    {"world": repairs.ROOM, "role": "owner", "request_id": "return"},
                )
                self.assertEqual((v["turn"], v["participant"]), ("owner", "Visitor"))
                v = await tool(
                    "act_in_world",
                    {
                        "visit": v["visit"],
                        "revision": v["revision"],
                        "action": json.dumps(
                            {"op": "reply", "text": "Still broken.", "cite": "receipt"}
                        ),
                    },
                )
                self.assertEqual(v["turn"], "clerk")

        asyncio.run(check())
