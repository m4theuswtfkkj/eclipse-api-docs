"""Run with: uv run --with mcp==1.29.0 python test_mcp.py"""
import asyncio
import sys
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from pydantic import AnyUrl

import mcp_server as docs


async def test_protocol():
    server = StdioServerParameters(
        command=sys.executable,
        args=[str(Path(__file__).resolve().with_name("mcp_server.py"))],
    )
    async with stdio_client(server) as (reader, writer):
        async with ClientSession(reader, writer) as client:
            await client.initialize()
            tools = await client.list_tools()
            assert {tool.name for tool in tools.tools} == {
                "list_docs", "search_docs", "get_api", "read_doc"
            }
            assert all(tool.annotations.readOnlyHint for tool in tools.tools)
            result = await client.call_tool("get_api", {"name": "Eclipse.commands.register"})
            assert not result.isError
            assert "Eclipse.commands.register" in str(result.content)
            assert "Local" in str(result.content) or "local" in str(result.content)
            result = await client.call_tool("search_docs", {"query": "screenChange", "limit": 5})
            assert not result.isError and "Lifecycle and events" in str(result.content)
            result = await client.call_tool(
                "read_doc", {"page": "examples", "section": "2. Build an FPS HUD"}
            )
            assert not result.isError and "Eclipse.hud.text" in str(result.content)
            result = await client.call_tool("read_doc", {"page": "../../etc/passwd"})
            assert result.isError
            resources = await client.list_resources()
            assert len(resources.resources) == len(docs.PAGES)
            guide = await client.read_resource(AnyUrl("eclipse://docs/guide"))
            assert "Mod Developer Guide" in guide.contents[0].text


def test_index():
    assert len(docs.methods()) == 792
    assert len(docs.list_docs()) == 6
    assert docs.get_api("Eclipse.player.getPos")["returns"] == "object"
    assert docs.get_api("player.getPos")["name"] == "Player.getPos"
    assert docs.get_api("not_a_real_api")["found"] is False
    first = docs.read_doc("reference", max_chars=10)
    second = docs.read_doc("reference", offset=first["next_offset"], max_chars=10)
    assert first["markdown"] + second["markdown"] == docs.markdown("reference")[:20]
    assert any("HUD and rendering" in i.get("title", "")
               for i in docs.search_docs("hide HUD in chat", 5))


if __name__ == "__main__":
    test_index()
    asyncio.run(test_protocol())
    print("MCP catalog, stdio protocol, tools, resources and path restrictions passed.")
