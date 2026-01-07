from pydantic import BaseModel, ConfigDict
from uuid import UUID
from datetime import datetime

class CustomerCreate(BaseModel):
    full_name: str
    phone: str

class CustomerUpdate(BaseModel):
    full_name: str | None = None
    phone: str | None = None

class CustomerOut(CustomerCreate):
    id: UUID
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)