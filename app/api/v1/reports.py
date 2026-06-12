from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func
from app.api.deps import get_db, RoleChecker, get_current_user
from app.models.user import User
from app.models.vendor import Vendor
from app.models.product import Product
from app.models.order import Order
from app.models.order_item import OrderItem
from app.models.payment import Payment

router = APIRouter()
allow_admin = RoleChecker(["Super Admin"])
allow_vendor = RoleChecker(["Vendor"])

@router.get("/admin/dashboard", dependencies=[Depends(allow_admin)])
def get_admin_dashboard(db: Session = Depends(get_db)):
    total_users = db.query(User).count()
    total_vendors = db.query(Vendor).count()
    total_products = db.query(Product).count()
    total_orders = db.query(Order).count()
    revenue_report = db.query(func.sum(Payment.amount)).filter(Payment.status == "Success").scalar() or 0.0

    return {
        "total_users": total_users,
        "total_vendors": total_vendors,
        "total_products": total_products,
        "total_orders": total_orders,
        "revenue_generated": revenue_report
    }

@router.get("/vendor/dashboard", dependencies=[Depends(allow_vendor)])
def get_vendor_dashboard(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    vendor = db.query(Vendor).filter(Vendor.user_id == current_user.id).first()
    if not vendor:
        return {"total_products": 0, "total_orders": 0, "revenue_generated": 0.0}

    total_products = db.query(Product).filter(Product.vendor_id == vendor.id).count()
    
    orders = db.query(Order).join(OrderItem).filter(OrderItem.product_id.in_(
        db.query(Product.id).filter(Product.vendor_id == vendor.id)
    )).distinct().count()
    
    revenue = db.query(func.sum(OrderItem.price_at_time * OrderItem.quantity)).join(Order).join(Payment).filter(
        OrderItem.product_id.in_(db.query(Product.id).filter(Product.vendor_id == vendor.id)),
        Payment.status == "Success"
    ).scalar() or 0.0

    return {
        "total_products": total_products,
        "total_orders": orders,
        "revenue_generated": revenue
    }
