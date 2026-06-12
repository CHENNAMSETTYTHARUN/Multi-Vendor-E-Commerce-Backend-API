from typing import Optional, List
from sqlalchemy.orm import Session
from app.repositories.base import CRUDBase
from app.models.cart import Cart
from app.models.cart_item import CartItem
from app.models.wishlist import Wishlist
from app.models.review import Review
from app.schemas.customer import CartItemCreate, CartItemUpdate, WishlistCreate, ReviewCreate, ReviewUpdate

class CRUDCart(CRUDBase[Cart, Cart, Cart]):
    def get_by_user_id(self, db: Session, *, user_id: int) -> Optional[Cart]:
        return db.query(Cart).filter(Cart.user_id == user_id).first()

class CRUDCartItem(CRUDBase[CartItem, CartItemCreate, CartItemUpdate]):
    def get_by_cart_and_product(self, db: Session, *, cart_id: int, product_id: int) -> Optional[CartItem]:
        return db.query(CartItem).filter(CartItem.cart_id == cart_id, CartItem.product_id == product_id).first()

class CRUDWishlist(CRUDBase[Wishlist, WishlistCreate, WishlistCreate]):
    def get_by_user_id(self, db: Session, *, user_id: int) -> List[Wishlist]:
        return db.query(Wishlist).filter(Wishlist.user_id == user_id).all()
        
    def get_by_user_and_product(self, db: Session, *, user_id: int, product_id: int) -> Optional[Wishlist]:
        return db.query(Wishlist).filter(Wishlist.user_id == user_id, Wishlist.product_id == product_id).first()

class CRUDReview(CRUDBase[Review, ReviewCreate, ReviewUpdate]):
    def get_by_product_id(self, db: Session, *, product_id: int) -> List[Review]:
        return db.query(Review).filter(Review.product_id == product_id).all()
        
    def get_by_user_and_product(self, db: Session, *, user_id: int, product_id: int) -> Optional[Review]:
        return db.query(Review).filter(Review.user_id == user_id, Review.product_id == product_id).first()

cart_repo = CRUDCart(Cart)
cart_item_repo = CRUDCartItem(CartItem)
wishlist_repo = CRUDWishlist(Wishlist)
review_repo = CRUDReview(Review)
