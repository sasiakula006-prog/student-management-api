import os

from dotenv import load_dotenv
from sqlalchemy import create_engine,URL
from sqlalchemy.orm import sessionmaker
from logging_config import logger

load_dotenv("sms.env")

required_vars = ["DB_USERNAME", "DB_PASSWORD", "DB_HOST", "DB_NAME"]

for var in required_vars:
    if not os.getenv(var):
        logger.warning("%s is not set", var)
        raise RuntimeError(f"{var} is not set")

db_url = URL.create(
    drivername="mysql+pymysql",
    username= os.getenv("DB_USERNAME"),
    password= os.getenv("DB_PASSWORD"),
    host= os.getenv("DB_HOST"),
    port= int(os.getenv("DB_PORT","3306")),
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