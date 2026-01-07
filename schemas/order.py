from pydantic import BaseModel, ConfigDict
from uuid import UUID
from datetime import datetime
from typing import List, Optional

class OrderItemCreate(BaseModel):
    item_name: str
    quantity: int
    price: float | None = None

class OrderItemOut(OrderItemCreate):
    id: UUID
    order_id: UUID

    model_config = ConfigDict(from_attributes=True)

class OrderCreate(BaseModel):
    customer_id: UUID
    delivery_type: str
    address: Optional[str] = None
    special_instructions: Optional[str] = None
    total_amount: float | None = None
    items: List[OrderItemCreate] = []


class OrderUpdate(BaseModel):
    status: Optional[str] = None
    delivery_type: Optional[str] = None
    address: Optional[str] = None
    special_instructions: Optional[str] = None
    total_amount: Optional[float] = None


class OrderOut(BaseModel):
    id: UUID
    customer_id: UUID
    status: str
    delivery_type: str
    address: Optional[str]
    special_instructions: Optional[str]
    total_amount: float | None
    created_at: datetime
    updated_at: datetime | None

    model_config = ConfigDict(from_attributes=True)