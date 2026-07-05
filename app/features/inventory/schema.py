from typing import Literal

from pydantic import BaseModel, Field


class InventoryMovementCreateSchema(BaseModel):
    product_id: int
    movement_type: Literal["IN", "OUT", "ADJUSTMENT"]
    quantity: int = Field(gt=0)
    reason: str | None = Field(default=None, max_length=500)