from sqlalchemy import Column, Text, TIMESTAMP, JSON
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
import uuid
from db.base import Base

class CallLog(Base):
    __tablename__ = "call_logs"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    phone = Column(Text)
    transcript = Column(Text)
    created_at = Column(TIMESTAMP, server_default=func.now())

class OrderEvent(Base):
    __tablename__ = "order_events"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    order_id = Column(UUID(as_uuid=True))
    event_type = Column(Text)
    event_metadata = Column("metadata", JSON)
    created_at = Column(TIMESTAMP, server_default=func.now())

class SMSLog(Base):
    __tablename__ = "sms_logs"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    phone = Column(Text)
    message = Column(Text)
    status = Column(Text)
    created_at = Column(TIMESTAMP, server_default=func.now())