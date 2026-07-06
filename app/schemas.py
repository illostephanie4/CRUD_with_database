from datetime import datetime
from typing import List, Optional

from pydantic import BaseModel, ConfigDict


class ProductBase(BaseModel):
    product_name: str
    product_description: Optional[str] = None
    product_cost: float
    product_picture: Optional[List[str]] = None


class ProductCreate(ProductBase):
    pass


class ProductUpdate(BaseModel):
    product_name: Optional[str] = None
    product_description: Optional[str] = None
    product_cost: Optional[float] = None
    product_picture: Optional[List[str]] = None


class ProductOut(ProductBase):
    model_config = ConfigDict(from_attributes=True)

    product_id: int
    created_at: datetime
    updated_at: datetime


class PaginatedProducts(BaseModel):
    total: int
    page: int
    page_size: int
    items: List[ProductOut]
