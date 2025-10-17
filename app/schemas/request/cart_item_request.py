from pydantic import BaseModel


class CartItemCreateRequest(BaseModel):
    product_id: int
    quantity: int
