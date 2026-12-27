from sqlalchemy import URL,create_engine
from sqlalchemy.orm import sessionmaker
from database import get_db
from sql_models import Base
from main import app
import pytest
from sql_models import User,Student
from jwt_handler import create_access_token
from security import hash_password
from dotenv import load_dotenv
from logging_config import logger

import os

load_dotenv("sms.env")

required_vars = ["TEST_DB_USERNAME", "TEST_DB_PASSWORD", "DB_HOST", "TEST_DB_NAME"]

for var in required_vars:
    if not os.getenv(var):
        logger.warning("%s is not set", var)
        raise RuntimeError(f"{var} is not set")

db_url = URL.create(
    drivername="mysql+pymysql",
    username= os.getenv("TEST_DB_USERNAME"),
    password=os.getenv("TEST_DB_PASSWORD"),
    host=os.getenv("BD_HOST"),
    port= int(os.getenv("DB_PORT", "3306")),
    database=os.getenv("TEST_DB_NAME")
)

engine = create_engine(url=db_url)

TestSessionLocal = sessionmaker(bind=engine,autoflush=False,autocommit=False)

def override_get_db():
    db = TestSessionLocal()
    print("Using TEST DATABASE")
    try:
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = override_get_db

Base.metadata.create_all(engine)

@pytest.fixture(autouse=True)
def clean_test_db():
    with engine.begin() as conn:
        for table in reversed(Base.metadata.sorted_tables):
            conn.execute(table.delete())

    yield

    with engine.begin() as conn:
        for table in reversed(Base.metadata.sorted_tables):
            conn.execute(table.delete())

@pytest.fixture
def admin_token():
    db = TestSessionLocal()

    admin = User(
        email="admin_test@example.com",
        hased_password=hash_password("testpassword"),
        role="admin"
    )

    db.add(admin)
    db.commit()
    db.refresh(admin)

    token = create_access_token({"sub": str(admin.id)})

    db.close()

    return {"Authorization": f"Bearer {token}"}

@pytest.fixture
def student():
    db = TestSessionLocal()

    s = Student(id=1,
        name="Bavanish",
        age=20,
        department="Metallurgy",
        email="bavanish_test@example.com"
    )
    db.add(s)
    db.commit()
    db.refresh(s)
    db.close()
    return s

@pytest.fixture
def student_token():
    db = TestSessionLocal()

    student = User(
        email="student_test@example.com",
        hased_password=hash_password("testpassword"),
        role="student"
    )

    db.add(student)
    db.commit()
    db.refresh(student)

    token = create_access_token({"sub": str(student.id)})

    db.close()

    return {"Authorization": f"Bearer {token}"}