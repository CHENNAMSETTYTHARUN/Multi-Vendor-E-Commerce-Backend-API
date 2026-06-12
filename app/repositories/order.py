from typing import Optional, List
from sqlalchemy.orm import Session
from app.repositories.base import CRUDBase
from app.models.order import Order
from app.models.order_item import OrderItem
from app.models.payment import Payment
from app.schemas.order import OrderBase, PaymentCreate
from pydantic import BaseModel

class CRUDOrder(CRUDBase[Order, OrderBase, OrderBase]):
    def get_by_user_id(self, db: Session, *, user_id: int, skip: int = 0, limit: int = 100) -> List[Order]:
        return db.query(Order).filter(Order.user_id == user_id).offset(skip).limit(limit).all()

class CRUDOrderItem(CRUDBase[OrderItem, BaseModel, BaseModel]):
    pass

class CRUDPayment(CRUDBase[Payment, PaymentCreate, BaseModel]):
    def get_by_order_id(self, db: Session, *, order_id: int) -> Optional[Payment]:
        return db.query(Payment).filter(Payment.order_id == order_id).first()

order_repo = CRUDOrder(Order)
order_item_repo = CRUDOrderItem(OrderItem)
payment_repo = CRUDPayment(Payment)
