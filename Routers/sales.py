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

# class Sales(Base):
#     __tablename__ = 'sales'

#     id = Column(Integer, primary_key=True)
#     productid = Column(Integer, ForeignKey('products.id'), nullable=False)
#     userid = Column(Integer, ForeignKey('users.id'), nullable=False)
#     date = Column(DateTime)
#     quantity = Column(Integer, nullable=False)
#     totalamount = Column(Float, nullable=False)
#     created_at = Column(DateTime,default=func.now())
#     updated_at = Column(DateTime,default=func.now(),onupdate=func.now())


class ProductsBase(BaseModel):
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