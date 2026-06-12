from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime
from decimal import Decimal

class OrderItemBase(BaseModel):
    product_id: int
    quantity: int
    price_at_time: Decimal

class OrderItemInDBBase(OrderItemBase):
    id: int
    order_id: int

    class Config:
        from_attributes = True

class OrderItem(OrderItemInDBBase):
    pass

class OrderBase(BaseModel):
    pass

class OrderInDBBase(OrderBase):
    id: int
    user_id: int
    total_amount: Decimal
    status: str
    created_at: datetime
    updated_at: datetime
    items: List[OrderItem] = []

    class Config:
        from_attributes = True

class Order(OrderInDBBase):
    pass

class PaymentBase(BaseModel):
    order_id: int
    amount: Decimal

class PaymentCreate(PaymentBase):
    pass

class PaymentInDBBase(PaymentBase):
    id: int
    status: str
    transaction_id: Optional[str]
    created_at: datetime

    class Config:
        from_attributes = True

class Payment(PaymentInDBBase):
    pass
