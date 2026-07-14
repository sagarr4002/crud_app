from fastapi import FastAPI, APIRouter, Depends, Query
from sqlalchemy.orm import Session
from sqlalchemy import asc, desc
from typing import Optional

# Import your models, schemas, and database connection
from .schemas import SortByFields, SortOrder, PaginatedResponse
from .models import Product
from .database import get_db

# 1. Initialize the FastAPI app (Fixes NameError: name 'app' is not defined)
app = FastAPI()

@app.get("/Product", response_model=PaginatedResponse)
def get_Product(
    # Part 1: Filtering parameters
    category: Optional[str] = None,
    min_price: Optional[float] = Query(None, ge=0),
    max_price: Optional[float] = Query(None, ge=0),
    # Part 2: Search parameter
    search: Optional[str] = None,
    # Part 3: Sorting parameters with default values
    sort_by: SortByFields = Query(SortByFields.price),
    order: SortOrder = Query(SortOrder.asc),
    # Part 4: Pagination parameters with validation
    skip: int = Query(0, ge=0),
    limit: int = Query(10, ge=1, le=100),
    db: Session = Depends(get_db)
):
    # Start with the base query
    query = db.query(Product)
    
    # --- PART 1: FILTERING (AND Logic) ---
    if category:
        query = query.filter(Product.category == category)
    if min_price is not None:
        query = query.filter(Product.price >= min_price)
    if max_price is not None:
        query = query.filter(Product.price <= max_price)
        
    # --- PART 2: SEARCH (Case-insensitive partial match) ---
    if search:
        # Note: If your Product model uses .name instead of .title, change Product.title to Product.name below
        query = query.filter(Product.title.ilike(f"%{search}%"))
        
    # --- PART 4: METADATA COUNT ---
    # Must count the filtered rows BEFORE applying limit/offset
    total_records = query.count()
    
    # --- PART 3: SORTING ---
    # Map the validated Enum strings to your actual database model columns
    column_mapping = {
        SortByFields.price: Product.price,
        SortByFields.created_at: Product.created_at,
        SortByFields.title: Product.title  # Change to Product.name if your model uses 'name' instead of 'title'
    }
    sort_column = column_mapping[sort_by]
    
    if order == SortOrder.asc:
        query = query.order_by(asc(sort_column))
    else:
        query = query.order_by(desc(sort_column))
        
    # --- PART 4 & 5: PAGINATION & EXECUTION ---
    # 2. Changed variable name to 'products' to avoid overwriting the 'Product' class
    products = query.offset(skip).limit(limit).all()
    
    # 3. Key must be "items" to match your PaginatedResponse schema and prompt requirements
    return {
        "total": total_records,
        "skip": skip,
        "limit": limit,
        "items": products
    }