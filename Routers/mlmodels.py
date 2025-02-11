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
    prefix="/mlmodels",
    tags=["Ml Models"]
)

#pydantic models
class MLMBase(BaseModel):
    id:int
    modelname: str
    apiKey:str


@router.get("/",response_model=List[MLMBase])
async def read_models(db:db_dependency):
    return db.query(models.Mlmodels).all()
