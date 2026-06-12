from pydantic import BaseModel
from datetime import datetime

class InventoryLogBase(BaseModel):
    product_id: int
    quantity_changed: int
    action: str

class InventoryLogCreate(InventoryLogBase):
    pass

class InventoryLogInDBBase(InventoryLogBase):
    id: int
    timestamp: datetime

    class Config:
        from_attributes = True

class InventoryLog(InventoryLogInDBBase):
    pass
