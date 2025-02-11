#pip install "python-jose[cryptography]"
#pip install "passlib[bcrypt]"
#pip install python-multipart

from pydantic import BaseModel, EmailStr
from datetime import datetime,timedelta, timezone#just to avoid a warning
from database import SessionLocal
from typing import List, Annotated, Optional
from sqlalchemy.orm import Session
from fastapi import APIRouter, HTTPException, Depends, Form, Response, Request
from passlib.context import CryptContext
from fastapi.security import  OAuth2PasswordBearer
from starlette import status
from jose import jwt, JWTError
import models
from dotenv import load_dotenv
import os

load_dotenv(".env")
SECRET_KEY=os.getenv("SECRET_KEY")
ALGORITHM=os.getenv("ALGORITHM")
TIME_EXPIRATION=int(os.getenv("TIME_EXPIRATION"))

def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()

db_dependency=Annotated[Session,Depends(get_db)]
#Router creation
router=APIRouter(
    prefix="/auth",
    tags=["Authentification"]
)


bcrypt_context=CryptContext(schemes=['bcrypt'],deprecated='auto')
oauth2_bearer=OAuth2PasswordBearer(tokenUrl='auth/login')

class OAuth2EmailRequestForm:
    def __init__(self, email: str = Form(...), password: str = Form(...)):
        self.email = email
        self.password = password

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

class Token(BaseModel):
    access_token: str
    token_type: str


#here we just create a new user
#@router.post("/")
@router.post("/",status_code=status.HTTP_201_CREATED,response_model=UserResponse)
async def create_user(db:db_dependency,create_user:UserCreate):
    duplicatedUser=db.query(models.Users).filter(models.Users.email==create_user.email).first()
    if duplicatedUser:
        raise HTTPException(status_code=400, detail="Email is already registered buddy!")

    newUser=models.Users(
        name=create_user.name,
        email=create_user.email,
        subscriptionplan=create_user.subscriptionplan,
        password=bcrypt_context.hash(create_user.password)
    )

    db.add(newUser)
    db.commit()
    db.refresh(newUser)
    
    return newUser

#checks if the user is in the database. if it is we return it
def authenticate_user(email:str,password:str,db:db_dependency):
    user=db.query(models.Users).filter(models.Users.email==email).first()

    if not user:
        return False
    if not bcrypt_context.verify(password,user.password):
        return False
    return user

#here we use the OAuth2EmailRequestForm to ask specifically for email and password and return a valid token
#if the credentials are incorrect we return 401 HTTP exception
@router.post("/login",response_model=Token)
async def login_access_token(db:db_dependency,data_form:Annotated[OAuth2EmailRequestForm,Depends()],
                             response: Response):
    user=authenticate_user(data_form.email,data_form.password,db)

    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,
                            detail="The username or password do not match")
    
    token=create_token(user.email,user.id,timedelta(minutes=TIME_EXPIRATION))
    response.set_cookie(
        key="auth_token",
        value=token,
        httponly=True,
        secure=False,  #this is change to true for production over HTTPS
        samesite="Lax",)
    
    #print("set cookie response: ",response.headers.get("Set-Cookie"))

    return {'access_token':token,'token_type':'bearer'}



#here we create the toke usin jwt to encode 
def create_token(email:str,user_id:int,expires_delta:timedelta):
    payload={'sub':email,'id':user_id}
    expires=datetime.now(timezone.utc)+expires_delta
    payload.update({'exp':expires})
    return jwt.encode(payload,SECRET_KEY,ALGORITHM)



async def validate_user(db:db_dependency,request:Request):
    
    #print("These are the cookies",request.cookies)
    token=request.cookies.get("auth_token")
    
    if not token:
        #print("no auth token received")
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED
                            ,detail="User not authenticated no token found")
    try:
        payload=jwt.decode(token,SECRET_KEY,ALGORITHM)
        email: str = payload.get("sub")  # Use .get() to avoid KeyError
        user_id: int = payload.get("id")
        
        #print("decoded payload",payload)

        if email is None or user_id is None:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,
                                detail="the token was procesed but could not validate email or password")
        
        user=db.query(models.Users).filter(models.Users.email==email).first()

        if user is None:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,
                                detail="User not found in the database")

        return user

    except JWTError:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,
                            detail="We could not validate the user")


@router.get("/protected")
def protected_route(user:models.Users=Depends(validate_user)):
    return{"message": f"Welcome user {user.name}, you are authenticated"}

@router.post("/logout")
def logout(response:Response):
    response.delete_cookie("auth_token")
    return {"message":"logout successfully"}