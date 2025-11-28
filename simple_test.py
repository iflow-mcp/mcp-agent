#!/usr/bin/env python3
"""
Simple MCP server test for mcp-agent
"""
import asyncio
from mcp.server.fastmcp import FastMCP

# Create a simple FastMCP server
mcp = FastMCP(name="mcp_agent_test")

@mcp.tool()
def hello_world(name: str = "world") -> str:
    """Say hello to someone"""
    return f"Hello, {name}!"

@mcp.tool()
def add_numbers(a: int, b: int) -> int:
    """Add two numbers together"""
    return a + b

if __name__ == "__main__":
    mcp.run()