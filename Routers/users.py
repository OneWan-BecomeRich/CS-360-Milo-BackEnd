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

#Router creation
router=APIRouter(
    prefix="/users",
    tags=["users"]
)

#users
class UserBase(BaseModel):
    name:str
    email:EmailStr
    subscriptionplan:str
    
class UserCreate(UserBase):
    password: str

class UserResponse(BaseModel):
    id:int
    name:str
    created_at: datetime
    updated_at: datetime

db_dependency=Annotated[Session,Depends(get_db)]


@router.get("/", response_model=List[UserBase])
def read_users(db:db_dependency):
    return db.query(models.Users).all()

@router.post("/",response_model=UserResponse)
def post_users(user: UserCreate,db:db_dependency):
    user_duplicated=db.query(models.Users).filter(models.Users.email==user.email).first()
    if(user_duplicated):
        raise HTTPException(status_code=400, detail="Email is already registered buddy!")
    
    # new_user=models.Users(
    #     name=user.name,
    #     email=user.email,
    #     password=user.password,
    #     subscriptionplan=user.subscriptionplan

    # )

    new_user=models.Users(**user.model_dump())

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user
