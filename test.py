from fastmcp import MCPClient

client = MCPClient("http://127.0.0.1:8000/memory/mcp")
session_id = "test123"
response = client.send("Hello MCP!", session=session_id)
print(response)