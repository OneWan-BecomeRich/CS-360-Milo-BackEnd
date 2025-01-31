from pydantic import BaseModel, EmailStr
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
    prefix="/products",
    tags=["products"]
)


class ProductsBase(BaseModel):
    userid: int
    name: str
    category:str
    cost:float
    price:float
    inventorycount:int

class ProductsCreate(ProductsBase):
    pass

class ProductResponse(BaseModel):
    id:int
    name:str
    created_at: datetime
    updated_at: datetime


@router.get("/", response_model=List[ProductsBase])
def read_products(db:db_dependency):
    return db.query(models.Products).all()



