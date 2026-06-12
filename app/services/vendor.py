from sqlalchemy.orm import Session
from app.repositories.vendor import vendor_repo
from app.schemas.vendor import VendorCreate, VendorUpdate
from app.core.exceptions import BadRequestException, NotFoundException, ForbiddenException
from app.models.vendor import Vendor
from app.models.user import User

class VendorService:
    @staticmethod
    def create_vendor_profile(db: Session, user: User, vendor_in: VendorCreate) -> Vendor:
        existing = vendor_repo.get_by_user_id(db, user_id=user.id)
        if existing:
            raise BadRequestException("Vendor profile already exists for this user")
        
        existing_gst = vendor_repo.get_by_gst(db, gst_number=vendor_in.gst_number)
        if existing_gst:
            raise BadRequestException("Vendor with this GST number already exists")

        # Create vendor profile with user_id injected
        db_obj = Vendor(
            user_id=user.id,
            business_name=vendor_in.business_name,
            gst_number=vendor_in.gst_number,
            contact_number=vendor_in.contact_number,
            address=vendor_in.address,
        )
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj

    @staticmethod
    def get_vendor_profile(db: Session, vendor_id: int) -> Vendor:
        vendor = vendor_repo.get(db, id=vendor_id)
        if not vendor:
            raise NotFoundException("Vendor profile not found")
        return vendor

    @staticmethod
    def get_vendor_by_user(db: Session, user_id: int) -> Vendor:
        vendor = vendor_repo.get_by_user_id(db, user_id=user_id)
        if not vendor:
            raise NotFoundException("Vendor profile not found")
        return vendor

    @staticmethod
    def update_vendor_profile(db: Session, user: User, vendor_in: VendorUpdate) -> Vendor:
        vendor = VendorService.get_vendor_by_user(db, user.id)
        return vendor_repo.update(db, db_obj=vendor, obj_in=vendor_in)

vendor_service = VendorService()
