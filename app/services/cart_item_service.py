from typing import List
from sqlalchemy.orm import Session
from fastapi import HTTPException
from starlette import status

from app.models.cart_item import CartItem
from app.repository.cart_item_repository import CartItemRepository
from app.repository.product_repository import ProductRepository
from app.schemas.request.cart_item_request import CartItemCreateRequest
from app.schemas.response.cart_item_response import GetAllCartItemsResponse, CartItemResponse


class CartItemService:

    @classmethod
    def get_all_cart_item(cls, session: Session) -> GetAllCartItemsResponse:
        cart_item_list: List[CartItem] = CartItemRepository.get_all(session=session)
        return GetAllCartItemsResponse(cartItems=cart_item_list)

    @classmethod
    def create_cart_item(cls, data: CartItemCreateRequest, session: Session) -> CartItemResponse:
        product = ProductRepository.get_by_id(session=session, product_id=data.product_id)
        if not product:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Product with id={data.product_id} not found")
        if data.quantity <= 0:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=f"Quantity must be greater than 0")
        existing_item = CartItemRepository.get_by_product_id(session=session, product_id=data.product_id)
        if existing_item:
            existing_item.quantity += data.quantity
            session.commit()
            session.refresh(existing_item)
            return CartItemResponse.model_validate(existing_item)
        item = CartItemRepository.create(session=session, product_id=data.product_id, quantity=data.quantity)
        return CartItemResponse.model_validate(item)

    @classmethod
    def delete_cart_item(cls, cart_item_id: int, session: Session) -> None:
        deleted = CartItemRepository.delete(session=session, cart_item_id=cart_item_id)
        if not deleted:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Cart item not found")

    @classmethod
    def delete_all_cart_items(cls, session: Session) -> int:
        count = CartItemRepository.delete_all(session=session)
        return count



