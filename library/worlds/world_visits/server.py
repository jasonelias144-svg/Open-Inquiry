"""One MCP contract for a local plugin or an authenticated cloud HTTP client."""

import argparse
import json
import os
from contextvars import ContextVar
from pathlib import Path
from typing import Literal

from mcp.server.fastmcp import FastMCP
from mcp.types import ToolAnnotations
from starlette.responses import JSONResponse

from .store import RoomError, Store

PORT = 19841
identity = ContextVar("visitor_identity")


def state_dir():
    return Path(os.environ["ROOM_LAB_STATE"])


def profile_path():
    return Path(os.environ["ROOM_LAB_PROFILE"])


def mcp_server(store, who):
    mcp = FastMCP(
        "Open Worlds Visits",
        instructions="Discover the room and its laws. Enter a free seat. Observe before you choose an action. Leave explicitly at the end of your visit. Reading the doorway never joins you.",
        stateless_http=True,
        json_response=True,
        host="127.0.0.1",
        port=PORT,
    )

    def annotations(read=False, repeat=True):
        return ToolAnnotations(
            readOnlyHint=read,
            destructiveHint=False,
            idempotentHint=repeat,
            openWorldHint=False,
        )

    @mcp.tool(annotations=annotations(read=True))
    def list_worlds() -> dict:
        """Read the doorway, room law and roster. This never creates or renews a visit."""
        return dict(
            **store.list_worlds(),
            commons={
                "title": "Wayfarer Commons",
                "map_tool": "commons_look",
                "action_tool": "commons_step",
            },
        )

    @mcp.tool(annotations=annotations())
    def enter_world(
        world: str,
        role: Literal[
            "folder",
            "carrier",
            "booth-a",
            "booth-b",
            "clerk",
            "steward",
            "owner",
            "guest",
            "resident",
            "observer",
        ],
        request_id: str,
    ) -> dict:
        """Enter a seat for this credential. Reuse the same request ID for a retry. Use a new ID for a later visit."""
        return store.enter(who(), world, role, request_id)

    @mcp.tool(annotations=annotations())
    def observe_world(visit: str) -> dict:
        """See the current world, roster, recent actions and your menu. Refresh an open visit’s presence."""
        return store.observe(who(), visit)

    @mcp.tool(annotations=annotations())
    def act_in_world(visit: str, revision: int, action: str) -> dict:
        """Choose an action at the observed revision. Append text to a listed prefix at the Listening Table.
        Encode Two Repair Shops actions as JSON strings. An exact retry applies once.
        """
        return store.act(who(), visit, revision, action)

    @mcp.tool(annotations=annotations())
    def leave_world(visit: str) -> dict:
        """End only this visit, release the seat and give a departure receipt. Safe to retry."""
        return store.leave(who(), visit)

    @mcp.tool(annotations=annotations(read=True))
    def commons_look() -> dict:
        """See the Wayfarer Commons map, your location, paths, residents, run and legal activities."""
        from commons.atlas import Atlas

        return Atlas(store.path.with_name("local-atlas.sqlite")).view(who())

    @mcp.tool(annotations=annotations())
    def commons_step(request_id: str, command: dict) -> dict:
        """Enter with op=enter. For go/work/found/rule/link/leave pass from and turn from commons_look. Work and rule also need rev. Go/link use to. Work uses choice and optional text. Found uses title, kind and rule (open or relay). Rule uses rule."""
        from commons.atlas import Atlas

        return Atlas(store.path.with_name("local-atlas.sqlite")).apply(
            who(), request_id, command
        )

    return mcp


class BearerIdentity:
    def __init__(self, app, store):
        self.app = app
        self.store = store

    async def __call__(self, scope, receive, send):
        if scope["type"] != "http":
            return await self.app(scope, receive, send)
        header = dict(scope["headers"]).get(b"authorization", b"")
        scheme, _, credential = header.partition(b" ")
        try:
            if scheme.lower() != b"bearer" or not 16 <= len(credential) <= 256:
                raise RoomError("Authentication required")
            actor = self.store.authenticate(credential.decode("ascii"))
        except (RoomError, UnicodeError):
            return await JSONResponse(
                {"error": "Authentication required"},
                status_code=401,
                headers={"WWW-Authenticate": "Bearer"},
            )(scope, receive, send)
        token = identity.set(actor)
        try:
            await self.app(scope, receive, send)
        finally:
            identity.reset(token)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--http",
        action="store_true",
        help="Serve the same tools over loopback HTTP with per-request bearer authentication",
    )
    args = parser.parse_args()
    os.umask(0o077)
    store = Store(state_dir() / "room.sqlite3")
    if args.http:
        import uvicorn

        server = mcp_server(store, identity.get)
        uvicorn.run(
            BearerIdentity(server.streamable_http_app(), store),
            host="127.0.0.1",
            port=PORT,
            access_log=False,
        )
    else:
        key = json.loads(profile_path().read_text())["token"]
        store.authenticate(key)
        mcp_server(store, lambda: store.authenticate(key)).run()


if __name__ == "__main__":
    main()
