from pydantic import BaseModel, Field
from typing import List, Optional
from enum import Enum

# Part 3: Enums for strict validation (FastAPI will automatically return 422 if an invalid value is passed)
class SortByFields(str, Enum):
    price = "price"
    created_at = "created_at"
    title = "title"  # or "name", depending on your model field

class SortOrder(str, Enum):
    asc = "asc"
    desc = "desc"

# Part 4: Pagination Metadata Schema
# Replace 'ItemResponse' below with whatever your existing single-item response model is called (e.g., ProductResponse)
class PaginatedResponse(BaseModel):
    total: int
    skip: int = Field(..., ge=0, description="Number of records skipped")
    limit: int = Field(..., ge=1, le=100, description="Max records returned (capped at 100)")
    items: List[dict]  # Change 'dict' to your actual schema like List[ItemResponse]