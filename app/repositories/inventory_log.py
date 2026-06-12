from sqlalchemy.orm import Session
from app.repositories.base import CRUDBase
from app.models.inventory_log import InventoryLog
from app.schemas.inventory_log import InventoryLogCreate, InventoryLogBase

class CRUDInventoryLog(CRUDBase[InventoryLog, InventoryLogCreate, InventoryLogBase]):
    pass

inventory_log_repo = CRUDInventoryLog(InventoryLog)
