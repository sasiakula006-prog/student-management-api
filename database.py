from sqlalchemy import create_engine,URL
from sqlalchemy.orm import sessionmaker


db_url = URL.create(
    drivername="mysql+pymysql",
    username="root",
    password="sasi@2006",
    host="localhost",
    port=3306,
    database="student_management"
)

engine = create_engine(url=db_url)

SessionLocal = sessionmaker(bind=engine,autoflush = False,autocommit = False)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()