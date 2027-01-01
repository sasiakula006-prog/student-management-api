import os

from dotenv import load_dotenv
from sqlalchemy import create_engine,URL
from sqlalchemy.orm import sessionmaker
from pathlib import Path

from logging_config import logger

load_dotenv("sms.env")

def get_secret(file_env_name: str):
    file_path = os.getenv(file_env_name)
    if file_path:
        return Path(file_path).read_text().strip()
    raise RuntimeError("password is not set")

required_vars = ["DB_USERNAME", "DB_HOST", "DB_NAME"]

for var in required_vars:
    if not os.getenv(var):
        logger.warning("%s is not set", var)
        raise RuntimeError(f"{var} is not set")

db_url = URL.create(
    drivername="mysql+pymysql",
    username= os.getenv("DB_USERNAME"),
    password= get_secret("DB_PASSWORD_FILE"),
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