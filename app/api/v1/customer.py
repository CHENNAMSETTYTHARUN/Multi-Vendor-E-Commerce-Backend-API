from typing import List
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from app.api.deps import get_db, get_current_user, RoleChecker
from app.schemas.customer import Cart, CartItemCreate, CartItemUpdate, CartItem, Wishlist, WishlistCreate, Review, ReviewCreate, ReviewUpdate
from app.services.customer import customer_service
from app.models.user import User
from app.repositories.customer import wishlist_repo

router = APIRouter()
allow_customer = RoleChecker(["Customer"])

# CART ENDPOINTS
@router.get("/cart", response_model=Cart)
def get_cart(
    db: Session = Depends(get_db),
    current_user: User = Depends(allow_customer)
):
    return customer_service.get_or_create_cart(db, current_user.id)

@router.post("/cart/items", response_model=CartItem, status_code=status.HTTP_201_CREATED)
def add_to_cart(
    item_in: CartItemCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(allow_customer)
):
    return customer_service.add_to_cart(db, current_user, item_in)

@router.put("/cart/items/{item_id}", response_model=CartItem)
def update_cart_item(
    item_id: int,
    item_in: CartItemUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(allow_customer)
):
    return customer_service.update_cart_item(db, current_user, item_id, item_in)

@router.delete("/cart/items/{item_id}", response_model=CartItem)
def remove_from_cart(
    item_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(allow_customer)
):
    return customer_service.remove_from_cart(db, current_user, item_id)

# WISHLIST ENDPOINTS
@router.get("/wishlist", response_model=List[Wishlist])
def get_wishlist(
    db: Session = Depends(get_db),
    current_user: User = Depends(allow_customer)
):
    return wishlist_repo.get_by_user_id(db, user_id=current_user.id)

@router.post("/wishlist", response_model=Wishlist, status_code=status.HTTP_201_CREATED)
def add_to_wishlist(
    wishlist_in: WishlistCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(allow_customer)
):
    return customer_service.add_to_wishlist(db, current_user, wishlist_in)

@router.delete("/wishlist/{wishlist_id}", response_model=Wishlist)
def remove_from_wishlist(
    wishlist_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(allow_customer)
):
    return customer_service.remove_from_wishlist(db, current_user, wishlist_id)

# REVIEW ENDPOINTS
@router.post("/reviews", response_model=Review, status_code=status.HTTP_201_CREATED)
def add_review(
    review_in: ReviewCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(allow_customer)
):
    return customer_service.add_review(db, current_user, review_in)

@router.put("/reviews/{review_id}", response_model=Review)
def update_review(
    review_id: int,
    review_in: ReviewUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(allow_customer)
):
    return customer_service.update_review(db, current_user, review_id, review_in)

@router.delete("/reviews/{review_id}", response_model=Review)
def delete_review(
    review_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(allow_customer)
):
    return customer_service.delete_review(db, current_user, review_id)
