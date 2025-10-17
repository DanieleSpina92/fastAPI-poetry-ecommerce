from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from starlette import status

from app.db.database import get_db
from app.schemas.request.cart_item_request import CartItemCreateRequest
from app.schemas.response.cart_item_response import GetAllCartItemsResponse, CartItemResponse
from app.services.cart_item_service import CartItemService

router = APIRouter(
    prefix="/cartItems",
    tags=["cartItems"]
)


@router.get("/", response_model=GetAllCartItemsResponse)
def get_cart_items(db: Session = Depends(get_db)):
    return CartItemService.get_all_cart_item(db)


@router.post("/", response_model=CartItemResponse)
def create_cart_item(data: CartItemCreateRequest, db: Session = Depends(get_db)):
    try:
        return CartItemService.create_cart_item(data, db)
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


@router.delete("/{cart_item_id}", status_code=204)
def delete_cart_item(cart_item_id: int, db: Session = Depends(get_db)):
    CartItemService.delete_cart_item(cart_item_id, db)


@router.delete("/", status_code=204)
def delete_all_cart_item(db: Session = Depends(get_db)):
    deleted_count = CartItemService.delete_all_cart_items(db)
    if deleted_count == 0:
        raise HTTPException(status_code=404, detail="Cart is already empty")
