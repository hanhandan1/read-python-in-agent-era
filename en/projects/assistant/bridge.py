"""Optional MCP transport. Use the current interpreter for both ends."""
import asyncio
from pathlib import Path
import sys
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from mcp.server.fastmcp import FastMCP
from main import retrieve

server = FastMCP("book")


@server.tool()
def lookup(question: str) -> str:
    import json
    return json.dumps(retrieve(question))


async def query(question):
    import json
    params = StdioServerParameters(command=sys.executable, args=["-B", str(Path(__file__).resolve())])
    async with stdio_client(params) as (reader, writer):
        async with ClientSession(reader, writer) as session:
            await session.initialize()
            catalog = await session.list_tools()
            if "lookup" not in {item.name for item in catalog.tools}:
                raise LookupError("lookup")
            reply = await session.call_tool("lookup", arguments={"question": question})
            if reply.isError or not reply.content or reply.content[0].type != "text":
                raise ValueError("invalid tool result")
            return json.loads(reply.content[0].text)


def search(question):
    return asyncio.run(query(question))


if __name__ == "__main__":
    server.run(transport="stdio")
