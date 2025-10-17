from typing import Optional
from pydantic import BaseModel


class ProductCreateRequest(BaseModel):
    name: str
    description: Optional[str] = None
    price: float
    stock: int

    model_config = {"from_attributes": True}


class ProductUpdateRequest(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    price: Optional[float] = None
    stock: Optional[int] = None

    model_config = {"from_attributes": True}
