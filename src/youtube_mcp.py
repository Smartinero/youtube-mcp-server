#!/usr/bin/env python3
"""
YouTube MCP Server - Hello World Version
A simple MCP server that responds to queries.
"""

import asyncio
import mcp.types as types
from mcp.server import Server
from mcp.server.stdio import stdio_server

# Create the MCP server instance
server = Server("youtube-mcp")


@server.list_tools()
async def list_tools() -> list[types.Tool]:
    """List available tools."""
    return [
        types.Tool(
            name="hello",
            description="A simple hello world tool",
            inputSchema={
                "type": "object",
                "properties": {
                    "name": {
                        "type": "string",
                        "description": "Name to greet",
                    }
                },
                "required": ["name"],
            },
        )
    ]


@server.call_tool()
async def call_tool(
    name: str, arguments: dict
) -> list[types.TextContent]:
    """Handle tool calls."""
    if name == "hello":
        user_name = arguments.get("name", "World")
        return [
            types.TextContent(
                type="text",
                text=f"Hello, {user_name}! This is your YouTube MCP server speaking! 🎉"
            )
        ]
    else:
        raise ValueError(f"Unknown tool: {name}")


async def main():
    """Run the MCP server."""
    async with stdio_server() as (read_stream, write_stream):
        await server.run(
            read_stream,
            write_stream,
            server.create_initialization_options()
        )


if __name__ == "__main__":
    asyncio.run(main())