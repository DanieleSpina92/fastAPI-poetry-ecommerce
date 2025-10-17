from pydantic import BaseModel


class OrderCreateRequest(BaseModel):
    customer_name: str
    customer_email: str
    shipping_address: str
