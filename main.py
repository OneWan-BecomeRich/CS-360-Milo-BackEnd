from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from typing import  Annotated, List
import models
from database import engine, SessionLocal
from pydantic import BaseModel
from Routers import mlmodels, products, users, auth, sales, advertisements, recommendations, shopaccounts

app=FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

models.Base.metadata.create_all(bind=engine)

app.include_router(mlmodels.router)
app.include_router(products.router)
app.include_router(users.router)
app.include_router(auth.router)
app.include_router(sales.router)
app.include_router(advertisements.router)
app.include_router(recommendations.router)
app.include_router(shopaccounts.router)
# Base model for Joins

class ProductUserBase(BaseModel):
    user_name:str
    product_name:str
    category:str
    price:float
    inventorycount:int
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