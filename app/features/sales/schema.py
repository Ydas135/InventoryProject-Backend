from pydantic import BaseModel, Field


class SaleItemCreateSchema(BaseModel):
    product_id: int
    quantity: int = Field(gt=0)


class SaleCreateSchema(BaseModel):
    items: list[SaleItemCreateSchema] = Field(min_length=1)