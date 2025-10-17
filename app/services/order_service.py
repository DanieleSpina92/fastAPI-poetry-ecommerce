from typing import List
from sqlalchemy.orm import Session

from app.models.order import Order
from app.models.order_item import OrderItem
from app.repository.cart_item_repository import CartItemRepository
from app.repository.order_repository import OrderRepository
from app.schemas.response.order_response import GetAllOrderResponse, OrderResponse, OrderItemResponse


class OrderService:

    @classmethod
    def get_all_orders(cls, session: Session) -> GetAllOrderResponse:
        order_list: List[Order] = OrderRepository.get_all(session=session)
        return GetAllOrderResponse(orders=order_list)

    @classmethod
    def get_order_by_id(cls, order_id: int, session: Session) -> OrderResponse:
        order = OrderRepository.get_by_id(order_id=order_id, session=session)
        if not order:
            return None
        order_response = OrderResponse.model_validate({
            "id": order.id,
            "customer_name": order.customer_name,
            "customer_email": order.customer_email,
            "shipping_address": order.shipping_address,
            "total_amount": order.total_amount,
            "created_at": order.created_at,
            "items": [
                OrderItemResponse.model_validate(item) for item in order.items
            ]
        })
        return order_response

    @classmethod
    def create_order_from_cart(cls, session: Session, customer_name: str, customer_email: str, shipping_address: str):
        cart_items = CartItemRepository.get_all(session)
        if not cart_items:
            raise Exception("Cart is empty")

        total_amount = sum(item.product.price * item.quantity for item in cart_items)
        for c in cart_items:
            print(c.id)
            print(c.product.price)
            print(c.quantity)

        order = Order(
            customer_name=customer_name,
            customer_email=customer_email,
            shipping_address=shipping_address,
            total_amount=total_amount,
        )
        session.add(order)
        session.flush()
        for item in cart_items:
            order_item = OrderItem(
                order_id=order.id,
                product_id=item.product_id,
                quantity=item.quantity,
                price=item.product.price,
            )
            session.add(order_item)
        CartItemRepository.delete_all(session)
        session.commit()
        session.refresh(order)
        return order


