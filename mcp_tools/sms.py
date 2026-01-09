from mcp_tools.mcp_instance import mcp
from twilio.rest import Client
from sqlalchemy.exc import SQLAlchemyError
from db.session import SessionLocal
from models.logs import SMSLog
import os

twilio_client = Client(
    os.getenv("TWILIO_ACCOUNT_SID"),
    os.getenv("TWILIO_AUTH_TOKEN")
)

FROM_NUMBER = os.getenv("TWILIO_FROM_NUMBER")


@mcp.tool(
    name="send_sms",
    description=(
        "Send an SMS to a customer and log it."
        "Use this to confirm orders, notify delays, or send updates."
    )
)
def send_sms(phone: str, message: str) -> dict:
    """
    Sends an SMS via Twilio and logs it into sms_logs.
    """

    db = SessionLocal()
    try:
        msg = twilio_client.messages.create(
            body=message,
            from_=FROM_NUMBER,
            to=phone
        )

        log = SMSLog(
            phone=phone,
            message=message,
            status=msg.status
        )
        db.add(log)
        db.commit()

        return {
            "sid": msg.sid,
            "status": msg.status,
            "to": phone
        }

    except Exception as e:
        db.rollback()
        return {
            "error": str(e)
        }

    finally:
        db.close()