from mcp_tools.mcp_instance import mcp

@mcp.tool(
    name="make_call",
    description="Make a phone call (placeholder)."
)
def make_call(phone: str) -> None:
    # TODO: integrate Twilio later
    return None