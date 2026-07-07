from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from . import crud, models, schemas
from .database import engine, get_db

# Ensure all database tables are generated on start
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Products CRUD API")

@app.post("/items", response_model=schemas.ProductResponse, status_code=status.HTTP_201_CREATED)
def create_item(product: schemas.ProductCreate, db: Session = Depends(get_db)):
    return crud.create_product(db=db, product=product)

@app.get("/items", response_model=List[schemas.ProductResponse])
def read_items(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    return crud.get_products(db=db, skip=skip, limit=limit)

@app.get("/items/{id}", response_model=schemas.ProductResponse)
def read_item(id: int, db: Session = Depends(get_db)):
    db_product = crud.get_product(db=db, product_id=id)
    if db_product is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product not found")
    return db_product

@app.put("/items/{id}", response_model=schemas.ProductResponse)
def update_item(id: int, product: schemas.ProductUpdate, db: Session = Depends(get_db)):
    db_product = crud.get_product(db=db, product_id=id)
    if db_product is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product not found")
    return crud.update_product(db=db, db_product=db_product, product_update=product)

@app.delete("/items/{id}")
def delete_item(id: int, db: Session = Depends(get_db)):
    db_product = crud.delete_product(db=db, product_id=id)
    if db_product is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product not found")
    return {"message": f"Product with ID {id} has been deleted successfully."}
