from decimal import Decimal
from pydantic import BaseModel, Field


class ProductCreateSchema(BaseModel):
    category_id: int
    name: str = Field(min_length=2, max_length=120)
    description: str | None = Field(default=None, max_length=1000)
    sku: str = Field(min_length=2, max_length=80)
    barcode: str | None = Field(default=None, max_length=80)
    sale_price: Decimal = Field(gt=0)
    current_stock: int = Field(default=0, ge=0)
    min_stock: int = Field(default=0, ge=0)
    image_url: str | None = None
    image_public_id: str | None = None


class ProductUpdateSchema(BaseModel):
    category_id: int
    name: str = Field(min_length=2, max_length=120)
    description: str | None = Field(default=None, max_length=1000)
    sku: str = Field(min_length=2, max_length=80)
    barcode: str | None = Field(default=None, max_length=80)
    sale_price: Decimal = Field(gt=0)
    min_stock: int = Field(default=0, ge=0)
    image_url: str | None = None
    image_public_id: str | None = None