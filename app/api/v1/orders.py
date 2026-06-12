from typing import List
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from app.api.deps import get_db, get_current_user, RoleChecker
from app.schemas.order import Order, Payment
from app.services.order import order_service
from app.repositories.order import order_repo
from app.models.user import User

router = APIRouter()
allow_customer = RoleChecker(["Customer"])

@router.post("/", response_model=Order, status_code=status.HTTP_201_CREATED)
def place_order(
    db: Session = Depends(get_db),
    current_user: User = Depends(allow_customer)
):
    return order_service.place_order(db, current_user)

@router.get("/", response_model=List[Order])
def get_orders(
    skip: int = 0, 
    limit: int = 100, 
    db: Session = Depends(get_db),
    current_user: User = Depends(allow_customer)
):
    return order_repo.get_by_user_id(db, user_id=current_user.id, skip=skip, limit=limit)

@router.get("/{order_id}", response_model=Order)
def get_order(
    order_id: int, 
    db: Session = Depends(get_db),
    current_user: User = Depends(allow_customer)
):
    order = order_repo.get(db, id=order_id)
    if not order or order.user_id != current_user.id:
        from app.core.exceptions import NotFoundException
        raise NotFoundException("Order not found")
    return order

@router.post("/{order_id}/cancel", response_model=Order)
def cancel_order(
    order_id: int, 
    db: Session = Depends(get_db),
    current_user: User = Depends(allow_customer)
):
    return order_service.cancel_order(db, current_user, order_id)

@router.post("/{order_id}/pay", response_model=Payment)
def process_payment(
    order_id: int, 
    db: Session = Depends(get_db),
    current_user: User = Depends(allow_customer)
):
    return order_service.process_payment(db, current_user, order_id)
