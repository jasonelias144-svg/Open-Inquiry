"""Call the local room using the MCP SDK."""

import argparse
import asyncio
import json
from contextlib import asynccontextmanager
import httpx
from mcp import ClientSession
from mcp.client.streamable_http import streamable_http_client
from .server import PORT, profile_path


@asynccontextmanager
async def connect(profile):
    key = json.loads(profile.read_text())["token"]
    async with httpx.AsyncClient(
        headers={"Authorization": "Bearer " + key}, timeout=20, trust_env=False
    ) as client:
        async with streamable_http_client(
            f"http://127.0.0.1:{PORT}/mcp", http_client=client
        ) as (read, write, _):
            async with ClientSession(read, write) as session:
                await session.initialize()
                yield session


async def call(session, tool, args):
    reply = await session.call_tool(tool, args)
    if reply.isError:
        raise ValueError(reply.content[0].text)
    return (
        reply.structuredContent
        if reply.structuredContent is not None
        else json.loads(reply.content[0].text)
    )


async def once(tool, args):
    async with connect(profile_path()) as s:
        if tool == "tools":
            return [t.name for t in (await s.list_tools()).tools]
        return await call(s, tool, args)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("tool")
    p.add_argument("arguments", nargs="?", default="{}")
    a = p.parse_args()
    print(
        json.dumps(
            asyncio.run(once(a.tool, json.loads(a.arguments))),
            ensure_ascii=False,
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
