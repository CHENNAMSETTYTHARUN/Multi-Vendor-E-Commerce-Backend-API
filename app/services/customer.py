from sqlalchemy.orm import Session
from app.repositories.customer import cart_repo, cart_item_repo, wishlist_repo, review_repo
from app.repositories.product import product_repo
from app.schemas.customer import CartItemCreate, CartItemUpdate, WishlistCreate, ReviewCreate, ReviewUpdate
from app.core.exceptions import BadRequestException, NotFoundException, ForbiddenException
from app.models.user import User
from app.models.cart import Cart
from app.models.wishlist import Wishlist
from app.models.review import Review

class CustomerService:
    @staticmethod
    def get_or_create_cart(db: Session, user_id: int) -> Cart:
        cart = cart_repo.get_by_user_id(db, user_id=user_id)
        if not cart:
            cart = Cart(user_id=user_id)
            db.add(cart)
            db.commit()
            db.refresh(cart)
        return cart

    @staticmethod
    def add_to_cart(db: Session, user: User, item_in: CartItemCreate):
        cart = CustomerService.get_or_create_cart(db, user.id)
        product = product_repo.get(db, id=item_in.product_id)
        if not product:
            raise NotFoundException("Product not found")
        if product.quantity < item_in.quantity:
            raise BadRequestException("Not enough quantity in stock")
            
        existing_item = cart_item_repo.get_by_cart_and_product(db, cart_id=cart.id, product_id=item_in.product_id)
        if existing_item:
            new_qty = existing_item.quantity + item_in.quantity
            if product.quantity < new_qty:
                raise BadRequestException("Not enough quantity in stock")
            existing_item.quantity = new_qty
            db.commit()
            db.refresh(existing_item)
            return existing_item
        else:
            return cart_item_repo.create(db, obj_in={**item_in.model_dump(), "cart_id": cart.id})

    @staticmethod
    def remove_from_cart(db: Session, user: User, item_id: int):
        cart = CustomerService.get_or_create_cart(db, user.id)
        item = cart_item_repo.get(db, id=item_id)
        if not item or item.cart_id != cart.id:
            raise NotFoundException("Cart item not found")
        return cart_item_repo.remove(db, id=item.id)

    @staticmethod
    def update_cart_item(db: Session, user: User, item_id: int, item_in: CartItemUpdate):
        cart = CustomerService.get_or_create_cart(db, user.id)
        item = cart_item_repo.get(db, id=item_id)
        if not item or item.cart_id != cart.id:
            raise NotFoundException("Cart item not found")
        
        product = product_repo.get(db, id=item.product_id)
        if product.quantity < item_in.quantity:
            raise BadRequestException("Not enough quantity in stock")
            
        return cart_item_repo.update(db, db_obj=item, obj_in=item_in)

    @staticmethod
    def add_to_wishlist(db: Session, user: User, wishlist_in: WishlistCreate):
        product = product_repo.get(db, id=wishlist_in.product_id)
        if not product:
            raise NotFoundException("Product not found")
            
        existing = wishlist_repo.get_by_user_and_product(db, user_id=user.id, product_id=wishlist_in.product_id)
        if existing:
            raise BadRequestException("Product already in wishlist")
            
        db_obj = Wishlist(user_id=user.id, product_id=wishlist_in.product_id)
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj

    @staticmethod
    def remove_from_wishlist(db: Session, user: User, wishlist_id: int):
        wishlist = wishlist_repo.get(db, id=wishlist_id)
        if not wishlist or wishlist.user_id != user.id:
            raise NotFoundException("Wishlist item not found")
        return wishlist_repo.remove(db, id=wishlist_id)

    @staticmethod
    def add_review(db: Session, user: User, review_in: ReviewCreate):
        product = product_repo.get(db, id=review_in.product_id)
        if not product:
            raise NotFoundException("Product not found")
            
        existing = review_repo.get_by_user_and_product(db, user_id=user.id, product_id=review_in.product_id)
        if existing:
            raise BadRequestException("You have already reviewed this product")
            
        db_obj = Review(user_id=user.id, product_id=review_in.product_id, rating=review_in.rating, comment=review_in.comment)
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj

    @staticmethod
    def update_review(db: Session, user: User, review_id: int, review_in: ReviewUpdate):
        review = review_repo.get(db, id=review_id)
        if not review or review.user_id != user.id:
            raise NotFoundException("Review not found")
        return review_repo.update(db, db_obj=review, obj_in=review_in)

    @staticmethod
    def delete_review(db: Session, user: User, review_id: int):
        review = review_repo.get(db, id=review_id)
        if not review or review.user_id != user.id:
            raise NotFoundException("Review not found")
        return review_repo.remove(db, id=review_id)

customer_service = CustomerService()
