from typing import List
from pydantic import BaseModel


class CartItemResponse(BaseModel):

    id: int
    product_id: int
    quantity: int

    model_config = {
        "from_attributes": True
    }


class GetAllCartItemsResponse(BaseModel):
    cartItems: List[CartItemResponse]
