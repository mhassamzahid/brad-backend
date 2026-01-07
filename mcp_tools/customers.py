from mcp_tools.mcp_instance import mcp
from models.customer import Customer
from schemas.customer import CustomerOut
from db.session import SessionLocal

@mcp.tool(
    name="get_or_create_customer",
    description="Find a customer by phone or create them if not found."
)
def get_or_create_customer(full_name: str, phone: str) -> CustomerOut:
    db = SessionLocal()
    try:
        customer = db.query(Customer).filter(Customer.phone == phone).first()
        if not customer:
            customer = Customer(full_name=full_name, phone=phone)
            db.add(customer)
            db.commit()
            db.refresh(customer)

        return CustomerOut.from_orm(customer)
    finally:
        db.close()