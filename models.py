#pip install psycopg2
#not recommended: pip install sqlacodegen alembic  (I hate it!)
##sqlacodegen postgresql://username:password@host:port/database_name --outfile models.py
##URL_DATABASE = 'postgresql://milouser:miloUserPass@localhost:5432/milofirstphase'
#sqlacodegen postgresql://milouser:miloUserPass@localhost:5432/milofirstphase --outfile modelsfile.py

from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, Text, func
from sqlalchemy.orm import relationship
from database import Base

#Importance of relationships
# Before
# user = session.query(Users).first()
# shop_accounts = session.query(ShopAccounts).filter_by(user_id=user.id).all()
# After
# user = session.query(Users).first()
# shop_accounts = user.shop_accounts  # Much simpler!

class Users(Base):
    __tablename__ = 'users'

    id = Column(Integer, primary_key=True,autoincrement=True)
    name = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False)
    password = Column(String, nullable=False)  # Store hashed passwords
    subscriptionplan = Column(String,nullable=True)
    created_at = Column(DateTime, default=func.now())
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())

    shop_accounts=relationship('ShopAccounts',back_populates='user')
    products = relationship("Products", back_populates="user")
    sales = relationship("Sales", back_populates="user")
    advertisements = relationship("Advertisements", back_populates="user")


class ShopAccounts(Base):
    __tablename__ = 'shop_accounts'

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey('users.id'), nullable=False)
    shopname = Column(String, nullable=False)
    apiKey = Column("apikey",String)  # Store encrypted API keys
    apiSecret = Column("apisecret",String)
    apiToken = Column("apitoken",String)
    created_at = Column(DateTime, default=func.now())
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())

    user = relationship("Users", back_populates="shop_accounts")
    recommendations = relationship("Recommendations", back_populates="shop_account")

class Products(Base):
    __tablename__ = 'products'

    id = Column(Integer, primary_key=True)
    userid = Column(Integer, ForeignKey('users.id'), nullable=False)
    name = Column(String, nullable=False)
    category = Column(String)
    cost = Column(Float, nullable=False)
    price = Column(Float, nullable=False)
    inventorycount = Column(Integer, nullable=False)
    created_at = Column(DateTime,default=func.now())
    updated_at = Column(DateTime,default=func.now(),onupdate=func.now())

    user=relationship('Users',back_populates='products')
    sales=relationship('Sales',back_populates='product')

class Sales(Base):
    __tablename__ = 'sales'

    id = Column(Integer, primary_key=True)
    productid = Column(Integer, ForeignKey('products.id'), nullable=False)
    userid = Column(Integer, ForeignKey('users.id'), nullable=False)
    date = Column(DateTime)
    quantity = Column(Integer, nullable=False)
    totalamount = Column(Float, nullable=False)
    created_at = Column(DateTime,default=func.now())
    updated_at = Column(DateTime,default=func.now(),onupdate=func.now())

    product=relationship("Products",back_populates='sales')
    user = relationship("Users", back_populates="sales")


class Advertisements(Base):
    __tablename__ = 'advertisements'

    id = Column(Integer, primary_key=True)
    userid = Column(Integer, ForeignKey('users.id'), nullable=False)
    campaignname = Column(String, nullable=False)
    startdate = Column(DateTime)
    enddate = Column(DateTime)
    clicks = Column(Integer, default=0)
    conversions = Column(Float, default=0.0)
    created_at = Column(DateTime,default=func.now())
    updated_at = Column(DateTime,default=func.now(),onupdate=func.now())

    user = relationship("Users", back_populates="advertisements")

class Recommendations(Base):
    __tablename__ = 'recommendations'

    id = Column(Integer, primary_key=True)
    shop_account_id = Column(Integer, ForeignKey('shop_accounts.id'), nullable=False)
    mlmodel_id = Column(Integer, ForeignKey('mlmodels.id'), nullable=False)
    type = Column(String, nullable=False)
    message = Column(Text)
    status = Column(String, default='Pending')
    priority = Column(String, default='Medium')
    created_at = Column(DateTime, default=func.now())
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())

    shop_account = relationship("ShopAccounts", back_populates="recommendations")
    ml_model = relationship("Mlmodels", back_populates="recommendations")


class Mlmodels(Base):
    __tablename__ = 'mlmodels'

    id = Column(Integer, primary_key=True)
    modelname = Column(String, nullable=False)
    description = Column(Text)
    apiKey = Column("apikey",String)  # Store encrypted API keys
    apiSecret = Column("apisecret",String)
    apiToken = Column("apitoken",String)
    version = Column(String, nullable=False)
    created_at = Column(DateTime, default=func.now())
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())

    recommendations = relationship("Recommendations", back_populates="ml_model")