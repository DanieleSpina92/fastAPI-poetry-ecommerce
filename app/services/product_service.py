from typing import List, Optional

from fastapi import HTTPException
from sqlalchemy.orm import Session
from starlette import status

from app.models.product import Product
from app.repository.product_repository import ProductRepository
from app.schemas.request.product_request import ProductCreateRequest, ProductUpdateRequest
from app.schemas.response.product_response import ProductResponse, GetAllProductResponse


class ProductService:

    @classmethod
    def get_all_products(cls, session: Session) -> GetAllProductResponse:
        product_list: List[Product] = ProductRepository.get_all(session=session)
        return GetAllProductResponse(products=product_list)

    @classmethod
    def get_product_by_id(cls, product_id: int, session: Session) -> ProductResponse:
        product = ProductRepository.get_by_id(session=session, product_id=product_id)
        if not product:
            return None
        return ProductResponse.model_validate(product)

    @classmethod
    def create_product(cls, data: ProductCreateRequest, session: Session) -> ProductResponse:
        product = Product(
            name=data.name,
            description=data.description,
            price=data.price,
            stock=data.stock
        )
        product = ProductRepository.create(session=session, product=product)
        return ProductResponse.model_validate(product)

    @classmethod
    def update_product(cls, product_id: int, data: ProductUpdateRequest, session: Session) -> Optional[ProductResponse]:
        updated_product = ProductRepository.update(
            session=session,
            product_id=product_id,
            name=data.name,
            description=data.description,
            price=data.price,
            stock=data.stock
        )
        if not updated_product:
            return None
        return ProductResponse.model_validate(updated_product)

    @classmethod
    def delete_product(cls, product_id: int, session: Session) -> None:
        deleted = ProductRepository.delete(session=session, product_id=product_id)
        if not deleted:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product not found")


