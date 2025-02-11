#pip install sqlalchemy
import time
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base

#URL_DATABASE = 'postgresql://milouser:miloUserPass@localhost:5432/milofirstphase'
#containers communicate via their service name


URL_DATABASE = 'postgresql://milouser:miloUserPass@milo-db:5432/milofirstphase'

for i in range(10):
    try:
        engine= create_engine(URL_DATABASE)
        SessionLocal=sessionmaker(autocommit=False,autoflush=False,bind=engine)
        Base= declarative_base()
    except:
        print("waiting for database connection...")
        time.sleep(5)

        