from pydantic import BaseModel, ConfigDict
from uuid import UUID
from datetime import datetime
from typing import Optional, Dict, Any

class CallLogCreate(BaseModel):
    phone: str | None = None
    transcript: str | None = None

class CallLogOut(CallLogCreate):
    id: UUID
    created_at: datetime

    class Config:
        from_attributes = True


class OrderEventCreate(BaseModel):
    order_id: UUID
    event_type: str
    metadata: Optional[Dict[str, Any]] = None

class OrderEventOut(OrderEventCreate):
    id: UUID
    created_at: datetime

    class Config:
        from_attributes = True


class SMSLogCreate(BaseModel):
    phone: str | None = None
    message: str | None = None
    status: str | None = None

class SMSLogOut(SMSLogCreate):
    id: UUID
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)