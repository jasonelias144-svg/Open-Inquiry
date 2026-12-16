import secrets
import asyncio
import json
from concurrent.futures import ThreadPoolExecutor
import tempfile
import unittest
from pathlib import Path
from threading import Barrier
import httpx
from world_visits import table
from world_visits.server import BearerIdentity, mcp_server, identity
from world_visits.store import LEASE, RoomError, Store


class Visits(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.path = Path(self.tmp.name) / "table.db"
        self.clock = 1000
        self.store = Store(self.path, lambda: self.clock)

    def enter(self, actor="A", role="folder", req="one"):
        return self.store.enter(actor, table.ROOM, role, req)["visit"]

    def test_shared_state_after_leave_and_restart(self):
        a = self.enter()
        b = self.enter("B", "carrier")
        self.store.act("A", a, 0, "Right 3")
        left = self.store.leave("A", a)
        self.assertEqual(left["present"], [dict(actor="B", role="carrier")])
        self.store = Store(self.path, lambda: self.clock)
        self.assertEqual(self.store.act("B", b, 1, "Enter Arcade")["letter"], "Arcade")
        with self.assertRaises(RoomError):
            self.store.act("A", a, 2, "Right 1")
        fresh = self.enter(req="two")
        self.assertNotEqual(a, fresh)
        self.assertEqual(self.store.observe("A", fresh)["revision"], 2)
        self.store.leave("A", a)
        self.assertEqual(len(self.store.list_worlds()["present"]), 2)

    def test_duplicate_requests_and_conflicting_revisions(self):
        a = self.enter()
        b = self.enter("B", "carrier")
        self.assertEqual(self.enter(), a)
        self.store.act("A", a, 0, "Right 3")
        self.store.act("B", b, 1, "Enter Arcade")
        retried = self.store.act("A", a, 0, "Right 3")
        self.assertTrue(retried["duplicate"])
        self.assertEqual(retried["revision"], 2)
        with self.assertRaises(RoomError):
            self.store.act("A", a, 0, "Left 2")
        self.store.leave("A", a)
        self.assertFalse(self.store.enter("A", table.ROOM, "folder", "one")["joined"])

    def test_expiry_and_old_handle(self):
        a = self.enter()
        self.clock += LEASE - 1
        self.store.list_worlds()
        self.clock += 2
        with self.assertRaises(RoomError):
            self.store.observe("A", a)
        with self.store.connection() as db:
            self.assertEqual(
                db.execute("SELECT reason FROM visits WHERE id=?", (a,)).fetchone()[
                    "reason"
                ],
                "expired",
            )
        b = self.enter("B", "folder")
        self.assertEqual(self.store.leave("A", a)["status"], "expired")
        self.assertEqual(self.store.observe("B", b)["role"], "folder")

    def test_observer_or_other_identity_cannot_take_turn(self):
        a = self.enter()
        b = self.enter("B", "observer")
        with self.assertRaises(RoomError):
            self.store.observe("B", a)
        with self.assertRaises(RoomError):
            self.store.leave("B", a)
        with self.assertRaises(RoomError):
            self.store.act("B", b, 0, "Right 3")
        with self.assertRaises(ValueError):
            self.store.act("A", a, 0, "No such fold")
        self.assertEqual(self.store.observe("A", a)["revision"], 0)
        self.assertEqual(self.store.observe("B", b)["menu"], [])

    def test_simultaneous_entry_and_dupe_moves(self):
        barrier = Barrier(2)

        def enter(actor):
            barrier.wait()
            try:
                return actor, self.enter(actor)
            except RoomError:
                return actor, None

        with ThreadPoolExecutor(2) as workers:
            claims = list(workers.map(enter, ("A", "B")))
        self.assertEqual(sum(vid is not None for _, vid in claims), 1)
        actor, vid = next((a, v) for a, v in claims if v)

        def move(_):
            barrier.wait()
            return self.store.act(actor, vid, 0, "Right 3")["duplicate"]

        with ThreadPoolExecutor(2) as workers:
            self.assertCountEqual(workers.map(move, range(2)), [True, False])

    def test_next_dispatch_resumes_only_when_asked(self):
        a = self.enter()
        b = self.enter("B", "carrier")
        for rev, (actor, vid, action) in enumerate(
            [
                ("A", a, "Right 3"),
                ("B", b, "Enter Arcade"),
                ("A", a, "Right 1"),
                ("B", b, "Enter Dyehouse"),
            ]
        ):
            r = self.store.act(actor, vid, rev, action)
        self.assertTrue(r["delivered"])
        self.assertEqual(self.store.observe("A", a)["dispatch"], 1)
        r = self.store.act("A", a, 4, "Open next dispatch")
        self.assertEqual(
            (r["dispatch"], r["letter"], r["destination"], r["revision"]),
            (2, "Dyehouse", "Baths", 5),
        )

    def test_http_requires_identity(self):
        key = secrets.token_urlsafe(32)
        self.store.register("A", key)
        srv = mcp_server(self.store, identity.get)

        async def requests():
            app = BearerIdentity(srv.streamable_http_app(), self.store)
            async with (
                srv.session_manager.run(),
                httpx.AsyncClient(
                    transport=httpx.ASGITransport(app=app),
                    base_url="http://127.0.0.1:19841",
                ) as c,
            ):
                payload = {
                    "jsonrpc": "2.0",
                    "id": 1,
                    "method": "tools/call",
                    "params": {
                        "name": "enter_world",
                        "arguments": {
                            "world": table.ROOM,
                            "role": "observer",
                            "request_id": "http",
                        },
                    },
                }
                headers = {"Accept": "application/json, text/event-stream"}
                for bad in ("", "Bearer " + secrets.token_urlsafe(32)):
                    self.assertEqual(
                        (
                            await c.post(
                                "/mcp",
                                headers={**headers, "Authorization": bad},
                                json=payload,
                            )
                        ).status_code,
                        401,
                    )
                result = (
                    await c.post(
                        "/mcp",
                        headers={**headers, "Authorization": "Bearer " + key},
                        json=payload,
                    )
                ).json()["result"]
                self.assertFalse(result.get("isError"))
                self.assertEqual(
                    json.loads(result["content"][0]["text"])["participant"], "A"
                )

        asyncio.run(requests())


if __name__ == "__main__":
    unittest.main()
