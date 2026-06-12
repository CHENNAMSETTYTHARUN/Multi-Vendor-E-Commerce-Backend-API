from pydantic import BaseModel
from typing import Optional
from decimal import Decimal
from datetime import datetime

class ProductBase(BaseModel):
    product_name: str
    description: Optional[str] = None
    category_id: int
    price: Decimal
    status: Optional[str] = "Active"

class ProductCreate(ProductBase):
    quantity: int

class ProductUpdate(BaseModel):
    product_name: Optional[str] = None
    description: Optional[str] = None
    category_id: Optional[int] = None
    price: Optional[Decimal] = None
    status: Optional[str] = None

class ProductInDBBase(ProductBase):
    id: int
    quantity: int
    vendor_id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

class Product(ProductInDBBase):
    pass
