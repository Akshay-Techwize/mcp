from fastmcp import FastMCP

mcp = FastMCP(
    name="Simple Calculator MCP",
    instructions="A simple MCP server with an addition tool and server info resource.",
)


@mcp.tool()
def add(a: float, b: float) -> float:
    """Add two numbers together and return the result."""
    return a + b


@mcp.resource("info://server")
def server_info() -> str:
    """Returns information about this MCP server."""
    return """
Simple Calculator MCP Server
=============================
Name:        Simple Calculator MCP
Version:     1.0.0
Transport:   Streamable HTTP (remote)

Tools:
  - add(a, b): Adds two numbers and returns their sum.

Resources:
  - info://server: Returns this server information.
"""


if __name__ == "__main__":
    mcp.run(transport="streamable-http", host="0.0.0.0", port=8000)
