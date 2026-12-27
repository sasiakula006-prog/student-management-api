from sqlalchemy import select,asc,desc,or_
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from sql_models import Student
from schemas import StudentCreate,StudentUpdate

def create(db: Session, student: StudentCreate):
    s = Student(**student.model_dump())
    try:
        db.add(s)
        db.commit()
        db.refresh(s)
        return s
    except IntegrityError:
        db.rollback()
        raise 

def get_all(db: Session, skip: int, limit: int, department: str|None = None, min_age: int|None = None, search: str|None =None, sort_by: str|None = None, order: str = "asc"):
    smt = select(Student)
    if department:
        smt = smt.where(Student.department==department)
    if min_age is not None:
        smt = smt.where(Student.age>=min_age)

    cols = {
        "id": Student.id,
        "name": Student.name,
        "age": Student.age
    }

    if search:
        smt = smt.where(or_(
            Student.name.ilike(f"%{search}%"),
            Student.email.ilike(f"{search}%")
        ))

    if sort_by in cols:
        smt = smt.order_by(desc(cols[sort_by]) if order == "desc" else asc(cols[sort_by]))

    return db.execute(smt.offset(skip).limit(limit)).scalars().all()

def get_by_email(db:Session,email):
    return db.execute(select(Student).where(Student.email==email)).scalar_one_or_none()

def get_by_id(db: Session, id: int):
    return db.get(Student,id)

def update(s: Student, db: Session, student_data: StudentCreate):
    for key,val in student_data.model_dump().items():
        setattr(s,key,val)
    try:
        db.commit()
        db.refresh(s)
        return s
    except IntegrityError:
        db.rollback()
        raise

def update_partial(s: Student, db: Session, student_data: StudentUpdate):
    try:
        for key,val in student_data.model_dump(exclude_unset=True).items():
            setattr(s,key,val)
        db.commit()
        db.refresh(s)
        return s
    except IntegrityError:
        db.rollback()
        raise

def delete(s: Student, db: Session):
    db.delete(s)
    db.commit()
