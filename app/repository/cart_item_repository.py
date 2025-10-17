from sqlalchemy.orm import Session
from typing import cast, Optional
from app.models.cart_item import CartItem


class CartItemRepository:

    @staticmethod
    def create(session: Session, product_id: int, quantity: int) -> CartItem:
        new_item = CartItem(product_id=product_id, quantity=quantity)
        session.add(new_item)
        session.commit()
        session.refresh(new_item)
        return new_item

    @staticmethod
    def get_by_id(session: Session, cart_item_id: int):
        cart_item = cast(Optional[CartItem], session.get(CartItem, cart_item_id))
        return cart_item

    @staticmethod
    def get_by_product_id(session: Session, product_id: int):
        return session.query(CartItem).filter(CartItem.product_id == product_id).first()

    @staticmethod
    def get_all(session: Session):
        return session.query(CartItem).all()

    @staticmethod
    def update(session: Session, cart_item_id: int, **kwargs):
        with session.begin():
            cart_item = cast(Optional[CartItem], session.get(CartItem, cart_item_id))
            if not cart_item:
                return None
            for key, value in kwargs.items():
                if hasattr(cart_item, key):
                    setattr(cart_item, key, value)
            session.flush()
            session.refresh(cart_item)
        return cart_item

    @staticmethod
    def delete(session: Session, cart_item_id: int) -> bool:
        cart_item = session.query(CartItem).filter(CartItem.id == cart_item_id).first()
        if not cart_item:
            return False
        session.delete(cart_item)
        session.commit()
        return True

    @staticmethod
    def delete_all(session: Session) -> int:
        deleted = session.query(CartItem).delete()
        session.commit()
        return deleted
