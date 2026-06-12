from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime
from app.schemas.product import Product

# Cart Items
class CartItemBase(BaseModel):
    product_id: int
    quantity: int

class CartItemCreate(CartItemBase):
    pass

class CartItemUpdate(BaseModel):
    quantity: int

class CartItemInDBBase(CartItemBase):
    id: int
    cart_id: int

    class Config:
        from_attributes = True

class CartItem(CartItemInDBBase):
    pass

# Carts
class CartBase(BaseModel):
    pass

class CartInDBBase(CartBase):
    id: int
    user_id: int
    created_at: datetime
    items: List[CartItem] = []

    class Config:
        from_attributes = True

class Cart(CartInDBBase):
    pass

# Wishlist
class WishlistBase(BaseModel):
    product_id: int

class WishlistCreate(WishlistBase):
    pass

class WishlistInDBBase(WishlistBase):
    id: int
    user_id: int
    created_at: datetime

    class Config:
        from_attributes = True

class Wishlist(WishlistInDBBase):
    pass

# Review
class ReviewBase(BaseModel):
    product_id: int
    rating: int
    comment: Optional[str] = None

class ReviewCreate(ReviewBase):
    pass

class ReviewUpdate(BaseModel):
    rating: Optional[int] = None
    comment: Optional[str] = None

class ReviewInDBBase(ReviewBase):
    id: int
    user_id: int
    created_at: datetime

    class Config:
        from_attributes = True

class Review(ReviewInDBBase):
    pass
