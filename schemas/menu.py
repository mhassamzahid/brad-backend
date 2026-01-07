from pydantic import BaseModel, ConfigDict
from uuid import UUID

class MenuItemCreate(BaseModel):
    name: str
    category: str | None = None
    price: float | None = None
    available: bool = True

class MenuItemUpdate(BaseModel):
    name: str | None = None
    category: str | None = None
    price: float | None = None
    available: bool | None = None

class MenuItemOut(MenuItemCreate):
    id: UUID

    model_config = ConfigDict(from_attributes=True)