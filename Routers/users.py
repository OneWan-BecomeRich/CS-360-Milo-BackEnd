from pydantic import BaseModel, EmailStr
from datetime import datetime #just to avoid a warning
from database import SessionLocal
from typing import List, Annotated
from sqlalchemy.orm import Session
from fastapi import APIRouter, HTTPException, Depends
from Routers.auth import validate_user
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

user_dependency=Annotated[models.Users,Depends(validate_user)]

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
#db: db_dependency
#db: Session=Depends(get_db)


@router.get("/", response_model=List[UserBase])
def read_users(db:db_dependency):
    return db.query(models.Users).all()


@router.get("/currentUser",response_model=UserResponse)
def current_user(user:user_dependency):
    
    return UserResponse(
        id=user.id,
        name=user.name,
        created_at=user.created_at,
        updated_at=user.updated_at
    )





#new_user=models.Users(**user.model_dump())
 # new_user=models.Users(
    #     name=user.name,
    #     email=user.email,
    #     password=user.password,
    #     subscriptionplan=user.subscriptionplan

    # )