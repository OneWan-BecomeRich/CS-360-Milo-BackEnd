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
    prefix="/advertisements",
    tags=["Advertisements"]
)

class AdvertisementBase(BaseModel):
    userid: int
    campaignname: str
    startdate:datetime
    enddate:datetime
    clicks:int
    conversions:float

class AdvertisementCreate(AdvertisementBase):
    pass

class AdvertisementResponse(BaseModel):
    id:int
    campaignname: str
    created_at: datetime
    updated_at: datetime

@router.get("/",response_model=List[AdvertisementBase])
def get_advertisements(db:db_dependency):
    return db.query(models.Advertisements).all()