from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from starlette import status

from app.db.database import get_db
from app.schemas.request.order_request import OrderCreateRequest
from app.schemas.response.order_response import GetAllOrderResponse, OrderResponse
from app.services.order_service import OrderService

router = APIRouter(
    prefix="/orders",
    tags=["orders"]
)


@router.get("/", response_model=GetAllOrderResponse)
def get_all_orders(db: Session = Depends(get_db)):
    return OrderService.get_all_orders(db)


@router.get("/{order_id}", response_model=OrderResponse)
def get_order_by_id(order_id: int, db: Session = Depends(get_db)):
    result = OrderService.get_order_by_id(order_id, db)
    if not result:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Order Not found")
    return result


@router.post("/", response_model=OrderResponse)
def create_order(data: OrderCreateRequest, db: Session = Depends(get_db)):
    try:
        order = OrderService.create_order_from_cart(
            session=db,
            customer_name=data.customer_name,
            customer_email=data.customer_email,
            shipping_address=data.shipping_address
        )
        return order
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))

