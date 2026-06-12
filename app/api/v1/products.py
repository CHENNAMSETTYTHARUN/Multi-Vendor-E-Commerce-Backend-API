from typing import List, Optional
from fastapi import APIRouter, Depends, status, Query
from sqlalchemy.orm import Session
from app.api.deps import get_db, get_current_user, RoleChecker
from app.schemas.product import ProductCreate, ProductUpdate, Product as ProductSchema
from app.services.product import product_service
from app.repositories.product import product_repo
from app.models.user import User

router = APIRouter()
allow_vendor = RoleChecker(["Vendor"])

@router.post("/", response_model=ProductSchema, status_code=status.HTTP_201_CREATED)
def create_product(
    product_in: ProductCreate, 
    db: Session = Depends(get_db),
    current_user: User = Depends(allow_vendor)
):
    return product_service.create_product(db, current_user, product_in)

@router.get("/", response_model=List[ProductSchema])
def get_products(
    skip: int = 0, 
    limit: int = 100, 
    category_id: Optional[int] = None,
    vendor_id: Optional[int] = None,
    db: Session = Depends(get_db)
):
    query = db.query(product_repo.model)
    if category_id:
        query = query.filter(product_repo.model.category_id == category_id)
    if vendor_id:
        query = query.filter(product_repo.model.vendor_id == vendor_id)
    return query.offset(skip).limit(limit).all()

@router.get("/{product_id}", response_model=ProductSchema)
def get_product(
    product_id: int, 
    db: Session = Depends(get_db)
):
    return product_service.get_product(db, product_id)

@router.put("/{product_id}", response_model=ProductSchema)
def update_product(
    product_id: int, 
    product_in: ProductUpdate, 
    db: Session = Depends(get_db),
    current_user: User = Depends(allow_vendor)
):
    return product_service.update_product(db, current_user, product_id, product_in)

@router.delete("/{product_id}", response_model=ProductSchema)
def delete_product(
    product_id: int, 
    db: Session = Depends(get_db),
    current_user: User = Depends(allow_vendor)
):
    return product_service.delete_product(db, current_user, product_id)
