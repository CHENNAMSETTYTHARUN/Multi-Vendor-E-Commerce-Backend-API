from typing import Optional
from sqlalchemy.orm import Session
from app.repositories.base import CRUDBase
from app.models.vendor import Vendor
from app.schemas.vendor import VendorCreate, VendorUpdate

class CRUDVendor(CRUDBase[Vendor, VendorCreate, VendorUpdate]):
    def get_by_user_id(self, db: Session, *, user_id: int) -> Optional[Vendor]:
        return db.query(Vendor).filter(Vendor.user_id == user_id).first()

    def get_by_gst(self, db: Session, *, gst_number: str) -> Optional[Vendor]:
        return db.query(Vendor).filter(Vendor.gst_number == gst_number).first()

vendor_repo = CRUDVendor(Vendor)
