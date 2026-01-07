from mcp_tools.mcp_instance import mcp
from models.order import Order, OrderItem
from schemas.order import OrderOut, OrderItemCreate
from db.session import SessionLocal
from uuid import UUID

@mcp.tool(
    name="create_order",
    description="Create a new order with items for a customer."
)
def create_order(
    customer_id: UUID,
    delivery_type: str,
    address: str | None = None,
    special_instructions: str | None = None,
    total_amount: float | None = None,
    items: list[OrderItemCreate] = []
) -> OrderOut:

    db = SessionLocal()
    try:
        order = Order(
            customer_id=customer_id,
            delivery_type=delivery_type,
            address=address,
            special_instructions=special_instructions,
            total_amount=total_amount,
        )
        db.add(order)
        db.flush()

        for item in items:
            db.add(
                OrderItem(
                    order_id=order.id,
                    item_name=item.item_name,
                    quantity=item.quantity,
                    price=item.price,
                )
            )

        db.commit()
        db.refresh(order)
        return OrderOut.from_orm(order)
    finally:
        db.close()


@mcp.tool(
    name="update_order_status",
    description="Update the status of an order."
)
def update_order_status(order_id: UUID, status: str) -> OrderOut:
    db = SessionLocal()
    try:
        order = db.query(Order).get(order_id)
        order.status = status
        db.commit()
        db.refresh(order)
        return OrderOut.from_orm(order)
    finally:
        db.close()