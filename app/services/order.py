import random
import uuid
from sqlalchemy.orm import Session
from app.repositories.order import order_repo, order_item_repo, payment_repo
from app.repositories.customer import cart_repo
from app.repositories.product import product_repo
from app.repositories.inventory_log import inventory_log_repo
from app.schemas.order import PaymentCreate
from app.schemas.inventory_log import InventoryLogCreate
from app.core.exceptions import BadRequestException, NotFoundException, ForbiddenException
from app.models.user import User
from app.models.order import Order
from app.models.order_item import OrderItem
from app.models.payment import Payment

class OrderService:
    @staticmethod
    def place_order(db: Session, user: User) -> Order:
        cart = cart_repo.get_by_user_id(db, user_id=user.id)
        if not cart or not cart.items:
            raise BadRequestException("Cart is empty")

        total_amount = 0
        for item in cart.items:
            product = product_repo.get(db, id=item.product_id)
            if not product or product.quantity < item.quantity:
                raise BadRequestException(f"Product {product.product_name if product else item.product_id} is out of stock or not enough quantity")
            total_amount += product.price * item.quantity

        order = Order(user_id=user.id, total_amount=total_amount)
        db.add(order)
        db.commit()
        db.refresh(order)

        for item in cart.items:
            product = product_repo.get(db, id=item.product_id)
            order_item = OrderItem(
                order_id=order.id,
                product_id=product.id,
                quantity=item.quantity,
                price_at_time=product.price
            )
            db.add(order_item)
            
            # Deduct inventory
            product.quantity -= item.quantity
            db.add(product)
            
            # Inventory log
            log_in = InventoryLogCreate(
                product_id=product.id,
                quantity_changed=item.quantity,
                action="OUT"
            )
            inventory_log_repo.create(db, obj_in=log_in)

        # Clear cart
        for item in cart.items:
            db.delete(item)

        db.commit()
        db.refresh(order)
        return order

    @staticmethod
    def cancel_order(db: Session, user: User, order_id: int) -> Order:
        order = order_repo.get(db, id=order_id)
        if not order or order.user_id != user.id:
            raise NotFoundException("Order not found")
        if order.status in ["Shipped", "Delivered", "Cancelled"]:
            raise BadRequestException("Order cannot be cancelled")
            
        order.status = "Cancelled"
        
        # Return inventory
        for item in order.items:
            product = product_repo.get(db, id=item.product_id)
            if product:
                product.quantity += item.quantity
                db.add(product)
                log_in = InventoryLogCreate(
                    product_id=product.id,
                    quantity_changed=item.quantity,
                    action="IN"
                )
                inventory_log_repo.create(db, obj_in=log_in)
                
        db.add(order)
        db.commit()
        db.refresh(order)
        return order

    @staticmethod
    def process_payment(db: Session, user: User, order_id: int) -> Payment:
        order = order_repo.get(db, id=order_id)
        if not order or order.user_id != user.id:
            raise NotFoundException("Order not found")
        
        existing_payment = payment_repo.get_by_order_id(db, order_id=order_id)
        if existing_payment and existing_payment.status == "Success":
            raise BadRequestException("Order is already paid")

        # Mock Payment Gateway Logic
        is_success = random.choices([True, False], weights=[0.9, 0.1])[0]
        
        status = "Success" if is_success else "Failed"
        transaction_id = str(uuid.uuid4()) if is_success else None

        if existing_payment:
            existing_payment.status = status
            existing_payment.transaction_id = transaction_id
            db.add(existing_payment)
            payment = existing_payment
        else:
            payment = Payment(
                order_id=order.id,
                amount=order.total_amount,
                status=status,
                transaction_id=transaction_id
            )
            db.add(payment)
            
        if is_success:
            order.status = "Confirmed"
            db.add(order)

        db.commit()
        db.refresh(payment)
        return payment

order_service = OrderService()
