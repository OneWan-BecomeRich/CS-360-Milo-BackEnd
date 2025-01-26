#pip install fastapi[all] or also include uvicorn

from fastapi import FastAPI, HTTPException, Depends
from typing import List, Annotated
import models
from database import engine, SessionLocal
from sqlalchemy.orm import Session
from pydantic import BaseModel, EmailStr
from datetime import datetime #just to avoid a warning


app=FastAPI()
models.Base.metadata.create_all(bind=engine)


#----------------------------------------------------------------------------
#users
class UserBase(BaseModel):
    name:str
    email:EmailStr
    subscriptionplan:str
    
    class Config:
        from_attributes =True

class UserCreate(UserBase):
    password: str

class UserResponse(BaseModel):
    id:int
    name:str
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes  = True

#----------------------------------------------------------------------------
#products

class ProductsBase(BaseModel):
    userid: int
    name: str
    category:str
    cost:float
    price:float
    inventorycount:int

    class Config:
        from_attributes =True

class ProductsCreate(ProductsBase):
    pass

class ProductResponse(BaseModel):
    id:int
    name:str
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes =True

#----------------------------------------------------------------------------
# Base model for Joins

class ProductUserBase(BaseModel):
    user_name:str
    product_name:str
    category:str
    price:float
    inventorycount:int

    class Config:
        from_attributes =True
#----------------------------------------------------------------------------

def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()

db_dependency=Annotated[Session,Depends(get_db)]


@app.get("/")
def home():
    return {"message":"This is an API for the Milo application"}
#----------------------------------------------------------------------------
#CRUD users

@app.get("/users", response_model=List[UserBase])
def read_users(db:db_dependency):
    return db.query(models.Users).all()

@app.post("/users",response_model=UserResponse)
def post_users(user: UserCreate,db:db_dependency):
    user_duplicated=db.query(models.Users).filter(models.Users.email==user.email).first()
    if(user_duplicated):
        return HTTPException(status_code=400, detail="Email is already registered buddy!")
    
    new_user=models.Users(
        name=user.name,
        email=user.email,
        password=user.password,
        subscriptionplan=user.subscriptionplan

    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user

#----------------------------------------------------------------------------
#CRUD products

@app.get("/products", response_model=List[ProductsBase])
def read_products(db:db_dependency):
    return db.query(models.Products).all()

#----------------------------------------------------------------------------

@app.get("/user_products",response_model=List[ProductUserBase])
def read_user_products(db:db_dependency):
    query=(
        db.query(
            models.Users.name.label("user_name"),
            models.Products.name.label("product_name"),
            models.Products.category,
            models.Products.price,
            models.Products.inventorycount
        ).join(models.Users.products)
    )
    return query.all()















#Join Products-Users (also display the name) (this is before)
# @app.get("/productsUser",response_model=List[ProductUserBase])
# def read_products_users(db:db_dependency):

#     query=(
#         db.query(
#             models.Users.name.label("user_name"),
#             models.Products.name.label("product_name"),
#             models.Products.category,
#             models.Products.price,
#             models.Products.inventorycount
#         ).join(models.Users, models.Users.id==models.Products.userid)
#     )

#     return query.all()