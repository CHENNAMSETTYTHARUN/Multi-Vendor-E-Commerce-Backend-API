from sqlalchemy.orm import Session
from app.repositories.product import product_repo
from app.repositories.inventory_log import inventory_log_repo
from app.schemas.product import ProductCreate, ProductUpdate
from app.schemas.inventory_log import InventoryLogCreate
from app.core.exceptions import NotFoundException, ForbiddenException
from app.models.product import Product
from app.models.user import User
from app.services.vendor import vendor_service

class ProductService:
    @staticmethod
    def create_product(db: Session, user: User, product_in: ProductCreate) -> Product:
        vendor = vendor_service.get_vendor_by_user(db, user.id)
        
        db_obj = Product(
            product_name=product_in.product_name,
            description=product_in.description,
            category_id=product_in.category_id,
            price=product_in.price,
            quantity=product_in.quantity,
            vendor_id=vendor.id,
            status=product_in.status
        )
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)

        if product_in.quantity > 0:
            log_in = InventoryLogCreate(
                product_id=db_obj.id,
                quantity_changed=product_in.quantity,
                action="IN"
            )
            inventory_log_repo.create(db, obj_in=log_in)

        return db_obj

    @staticmethod
    def get_product(db: Session, product_id: int) -> Product:
        product = product_repo.get(db, id=product_id)
        if not product:
            raise NotFoundException("Product not found")
        return product

    @staticmethod
    def update_product(db: Session, user: User, product_id: int, product_in: ProductUpdate) -> Product:
        product = ProductService.get_product(db, product_id)
        vendor = vendor_service.get_vendor_by_user(db, user.id)
        
        if product.vendor_id != vendor.id:
            raise ForbiddenException("You can only update your own products")
            
        return product_repo.update(db, db_obj=product, obj_in=product_in)

    @staticmethod
    def delete_product(db: Session, user: User, product_id: int) -> Product:
        product = ProductService.get_product(db, product_id)
        vendor = vendor_service.get_vendor_by_user(db, user.id)
        
        if product.vendor_id != vendor.id:
            raise ForbiddenException("You can only delete your own products")
            
        return product_repo.remove(db, id=product.id)

product_service = ProductService()
