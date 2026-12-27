import os

from dotenv import load_dotenv
from sqlalchemy import create_engine,URL
from sqlalchemy.orm import sessionmaker

load_dotenv("sms.env")

db_url = URL.create(
    drivername="mysql+pymysql",
    username= os.getenv("DB_USERNAME"),
    password= os.getenv("DB_PASSWORD"),
    host= os.getenv("DB_HOST"),
    port= os.getenv("DB_PORT","3306"),
    database= os.getenv("DB_NAME")
)

engine = create_engine(url=db_url)

SessionLocal = sessionmaker(bind=engine,autoflush = False,autocommit = False)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()