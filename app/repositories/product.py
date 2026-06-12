from typing import Optional, List
from sqlalchemy.orm import Session
from app.repositories.base import CRUDBase
from app.models.product import Product
from app.schemas.product import ProductCreate, ProductUpdate

class CRUDProduct(CRUDBase[Product, ProductCreate, ProductUpdate]):
    def get_by_vendor(self, db: Session, *, vendor_id: int, skip: int = 0, limit: int = 100) -> List[Product]:
        return db.query(Product).filter(Product.vendor_id == vendor_id).offset(skip).limit(limit).all()

product_repo = CRUDProduct(Product)
