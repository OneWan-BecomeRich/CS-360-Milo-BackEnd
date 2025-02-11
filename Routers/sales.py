from pydantic import BaseModel
from datetime import datetime #just to avoid a warning
from database import SessionLocal
from typing import List, Annotated
from sqlalchemy.orm import Session
from fastapi import APIRouter, HTTPException, Depends
import models

def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()

db_dependency=Annotated[Session,Depends(get_db)]

#Router creation
router=APIRouter(
    prefix="/sales",
    tags=["Sales"]
)

class ProductsBase(BaseModel):
    id:int
    productid: int
    userid: int
    date:datetime
    quantity:int
    totalamount:int

class ProductsCreate(ProductsBase):
    pass

class ProductResponse(BaseModel):
    id:int
    created_at: datetime
    updated_at: datetime

@router.get("/",response_model=List[ProductResponse])
def get_sales(db:db_dependency):
    return db.query(models.Sales).all()