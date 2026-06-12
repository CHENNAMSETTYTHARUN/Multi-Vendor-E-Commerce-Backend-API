from typing import List
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from app.api.deps import get_db, RoleChecker
from app.schemas.category import CategoryCreate, CategoryUpdate, Category as CategorySchema
from app.services.category import category_service
from app.repositories.category import category_repo
from app.models.user import User

router = APIRouter()
allow_admin = RoleChecker(["Super Admin"])

@router.post("/", response_model=CategorySchema, status_code=status.HTTP_201_CREATED)
def create_category(
    category_in: CategoryCreate, 
    db: Session = Depends(get_db),
    current_user: User = Depends(allow_admin)
):
    return category_service.create_category(db, category_in)

@router.get("/", response_model=List[CategorySchema])
def get_categories(
    skip: int = 0, 
    limit: int = 100, 
    db: Session = Depends(get_db)
):
    return category_repo.get_multi(db, skip=skip, limit=limit)

@router.get("/{category_id}", response_model=CategorySchema)
def get_category(
    category_id: int, 
    db: Session = Depends(get_db)
):
    return category_service.get_category(db, category_id)

@router.put("/{category_id}", response_model=CategorySchema)
def update_category(
    category_id: int, 
    category_in: CategoryUpdate, 
    db: Session = Depends(get_db),
    current_user: User = Depends(allow_admin)
):
    return category_service.update_category(db, category_id, category_in)

@router.delete("/{category_id}", response_model=CategorySchema)
def delete_category(
    category_id: int, 
    db: Session = Depends(get_db),
    current_user: User = Depends(allow_admin)
):
    return category_service.delete_category(db, category_id)
