from pydantic import BaseModel, EmailStr
from datetime import datetime #just to avoid a warning
from database import SessionLocal
from typing import List, Annotated
from sqlalchemy.orm import Session
from fastapi import APIRouter, HTTPException, Depends,status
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
    tags=["Users"]
)

user_dependency=Annotated[models.Users,Depends(validate_user)]

#users
class UserBase(BaseModel):
    id:int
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
    
    class Config:
        from_attributes = True

db_dependency=Annotated[Session,Depends(get_db)]
#db: db_dependency
#db: Session=Depends(get_db)


@router.get("/", response_model=List[UserBase])
def read_users(db:db_dependency):
    return db.query(models.Users).all()

@router.get("/all",response_model=List[UserBase])
def get_some_users(db:db_dependency,skip:int=1,limit:int=5):
    users=db.query(models.Users).offset(skip).limit(limit).all()
    
    return users


@router.get("/me",response_model=UserResponse)
def current_user(user:user_dependency): 
    return user

@router.get("/{user_id}",response_model=UserBase)
def read_single_user(db:db_dependency,user_id:int):
    user= db.query(models.Users).filter(models.Users.id==user_id).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,
                            detail="Please make sure you select an id that already exists")
    return user
    
@router.put("/{user_id}",response_model=UserBase)
def change_user_info(db:db_dependency,user_id:int,user:user_dependency,user_data:UserBase):
    getUser=db.query(models.Users).filter(models.Users.id==user_id).first()
    
    if not getUser:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,
                            detail="User not found sorry!!")
        
    if user.id!=getUser.id:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,
                            detail="Authenticated user has no rights to change credentials")
    getUser.name=user_data.name
    getUser.email=user_data.email
    getUser.subscriptionplan=user_data.subscriptionplan
    
    db.commit()
    db.refresh(getUser)
    
    return getUser

@router.delete("/{user_id}",response_model=UserBase)
def delete_user(db:db_dependency,user_id:int,auth_user:user_dependency):
    get_user=db.query(models.Users).filter(models.Users.id==user_id).first()
    
    if not get_user:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,
                            detail="User not found, check the id")
    if auth_user.id!=get_user.id:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,
                            detail="You are not authorize to delete this user")
    db.delete(get_user)
    db.commit()
    return get_user
    
    







#new_user=models.Users(**user.model_dump())
 # new_user=models.Users(
    #     name=user.name,
    #     email=user.email,
    #     password=user.password,
    #     subscriptionplan=user.subscriptionplan

    # )