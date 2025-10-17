from typing import Optional, cast
from sqlalchemy.orm import Session, joinedload
from app.models.order import Order


class OrderRepository:

    @staticmethod
    def get_all(session: Session):
        return session.query(Order).all()

    @staticmethod
    def get_by_id(order_id: int, session: Session) -> Optional[Order]:
        order = session.query(Order).options(joinedload(Order.items)).filter(Order.id == order_id).first()
        return cast(Optional[Order], order)

    @staticmethod
    def create(session: Session, order: Order) -> Order:
        session.add(order)
        session.flush()
        session.refresh(order)
        return order


