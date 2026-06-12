from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from app.api.deps import get_db, get_current_active_user, RoleChecker
from app.schemas.vendor import VendorCreate, VendorUpdate, Vendor as VendorSchema
from app.services.vendor import vendor_service
from app.models.user import User

router = APIRouter()
allow_vendor = RoleChecker(["Vendor"])

@router.post("/", response_model=VendorSchema, status_code=status.HTTP_201_CREATED)
def create_vendor_profile(
    vendor_in: VendorCreate, 
    db: Session = Depends(get_db),
    current_user: User = Depends(allow_vendor)
):
    return vendor_service.create_vendor_profile(db, current_user, vendor_in)

@router.get("/me", response_model=VendorSchema)
def get_vendor_profile(
    db: Session = Depends(get_db),
    current_user: User = Depends(allow_vendor)
):
    return vendor_service.get_vendor_by_user(db, current_user.id)

@router.put("/me", response_model=VendorSchema)
def update_vendor_profile(
    vendor_in: VendorUpdate, 
    db: Session = Depends(get_db),
    current_user: User = Depends(allow_vendor)
):
    return vendor_service.update_vendor_profile(db, current_user, vendor_in)

@router.get("/{vendor_id}", response_model=VendorSchema)
def get_vendor_by_id(
    vendor_id: int, 
    db: Session = Depends(get_db)
):
    return vendor_service.get_vendor_profile(db, vendor_id)
