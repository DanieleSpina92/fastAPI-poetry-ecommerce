from sqlalchemy.orm import Session
from app.models.order_item import OrderItem


class OrderItemRepository:

    @staticmethod
    def create(session: Session, order_item: OrderItem):
        session.add(order_item)
        session.flush()
        session.refresh(order_item)
        return order_item