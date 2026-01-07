from mcp_tools.mcp_instance import mcp
from models.menu import MenuItem
from schemas.menu import MenuItemOut
from db.session import SessionLocal

@mcp.tool(
    name="list_menu_items",
    description="List all available menu items."
)
def list_menu_items() -> list[MenuItemOut]:
    db = SessionLocal()
    try:
        items = db.query(MenuItem).filter(MenuItem.available == True).all()
        return [MenuItemOut.from_orm(i) for i in items]
    finally:
        db.close()