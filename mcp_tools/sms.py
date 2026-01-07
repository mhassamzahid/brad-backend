from mcp_tools.mcp_instance import mcp

@mcp.tool(
    name="send_sms",
    description="Send an SMS (placeholder)."
)
def send_sms(phone: str, message: str) -> None:
    # TODO: integrate Twilio later
    return None