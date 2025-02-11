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
    prefix="/shopaccounts",
    tags=["Shop Accounts"]
)


# class ShopAccounts(Base):
#     __tablename__ = 'shop_accounts'

#     id = Column(Integer, primary_key=True)
#     user_id = Column(Integer, ForeignKey('users.id'), nullable=False)
#     shopname = Column(String, nullable=False)
#     apiKey = Column("apikey",String)  # Store encrypted API keys
#     apiSecret = Column("apisecret",String)
#     apiToken = Column("apitoken",String)
#     created_at = Column(DateTime, default=func.now())
#     updated_at = Column(DateTime, default=func.now(), onupdate=func.now())

class ShopAccountBase(BaseModel):
    id:int
    user_id: int
    shopname:str
    apiKey:str
    apiSecret:str
    apiToken:str

class ShopAccountCreate(ShopAccountBase):
    pass

class ShopAccountResponse(BaseModel):
    id:int
    created_at: datetime
    updated_at: datetime

@router.get("/",response_model=List[ShopAccountBase])
def get_sales(db:db_dependency):
    return db.query(models.ShopAccounts).all()