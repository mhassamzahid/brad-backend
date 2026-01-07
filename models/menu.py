from sqlalchemy import Column, Text, Boolean, Numeric
from sqlalchemy.dialects.postgresql import UUID
import uuid
from db.base import Base

class MenuItem(Base):
    __tablename__ = "menu_items"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(Text)
    category = Column(Text)
    price = Column(Numeric)
    available = Column(Boolean, default=True)