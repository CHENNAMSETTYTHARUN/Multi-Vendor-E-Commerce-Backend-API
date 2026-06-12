from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class VendorBase(BaseModel):
    business_name: str
    gst_number: str
    contact_number: str
    address: str

class VendorCreate(VendorBase):
    pass

class VendorUpdate(BaseModel):
    business_name: Optional[str] = None
    contact_number: Optional[str] = None
    address: Optional[str] = None
    status: Optional[str] = None

class VendorInDBBase(VendorBase):
    id: int
    user_id: int
    status: str
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

class Vendor(VendorInDBBase):
    pass
