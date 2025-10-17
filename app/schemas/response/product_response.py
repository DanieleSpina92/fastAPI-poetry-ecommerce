from typing import List

from pydantic import BaseModel


class ProductResponse(BaseModel):
    id: int
    name: str
    description: str
    price: float
    stock: int

    model_config = {
        "from_attributes": True
    }


class GetAllProductResponse(BaseModel):
    products: List[ProductResponse]
