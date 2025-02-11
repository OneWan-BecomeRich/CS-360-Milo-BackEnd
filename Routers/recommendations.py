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
    prefix="/recommendations",
    tags=["Recommendations"]
)

class RecommendationBase(BaseModel):
    id:int
    shop_account_id: int
    mlmodel_id: int
    type:str
    message:str
    status:str
    priority:str

class RecommendationCreate(RecommendationBase):
    pass

class RecommendationResponse(BaseModel):
    id:int
    created_at: datetime
    updated_at: datetime

@router.get("/",response_model=List[RecommendationBase])
def get_sales(db:db_dependency):
    return db.query(models.Recommendations).all()