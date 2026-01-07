from fastmcp import FastMCP

mcp = FastMCP("LoraMCP")

@mcp.tool
def greet(name: str) -> str:
  return f"Hello, {name}"
