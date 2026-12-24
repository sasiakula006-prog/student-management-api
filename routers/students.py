from typing import Annotated
from fastapi import APIRouter,status,Path,Query,Depends,HTTPException
from schemas import StudentCreate,StudentResponse,StudentUpdate
from sql_models import Student
from database import get_db
from sqlalchemy.orm import Session
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from routers.auth import req_admin,get_current_user
from sql_models import User

route = APIRouter(prefix='/students',tags=['Students'])


def pagination_params(skip : Annotated[int,Query(ge=0)] = 0, limit : Annotated[int,Query(ge=1,le=100)] = 10):
    return {"skip" : skip, "limit" : limit}

def get_pagination(pag : Annotated[dict,Depends(pagination_params)]):
    return pag


@route.post('/',response_model=StudentResponse,status_code=status.HTTP_201_CREATED)
def create_student(student : StudentCreate,db : Annotated[Session,Depends(get_db)],admin : Annotated[User,Depends(req_admin)]): 
    new_student = Student(**student.model_dump())
    try:
        db.add(new_student)
        db.commit()
        db.refresh(new_student)
        return new_student
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409,detail="email already exist")

@route.get('/',response_model=list[StudentResponse])
def get_students(pag : Annotated[dict,Depends(get_pagination)],db: Annotated[Session,Depends(get_db)], token : Annotated[str,Depends(get_current_user)]):
    students = db.execute(select(Student).offset(pag["skip"]).limit(pag["limit"])).scalars().all()
    return students

@route.get('/{student_id}',response_model=StudentResponse,summary="Searching for a student by ID")
def get_student_by_id(student_id : Annotated[int, Path(ge=1)],db : Annotated[Session,Depends(get_db)], token : Annotated[str,Depends(get_current_user)]):
    student = db.get(Student,student_id)
    if not student:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f'Student with ID: {student_id} is not found')
    return student

@route.put('/{student_id}',response_model=StudentResponse,summary= "updating the data of a student with given ID")
def update_student(student_id : Annotated[int, Path(ge=1)],student_data : StudentCreate,db : Annotated[Session,Depends(get_db)],admin : Annotated[User,Depends(req_admin)]):
    s = db.get(Student,student_id)
    if not s:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f'Student with ID: {student_id} is not found')
    try:
        for key,val in student_data.model_dump().items():
            setattr(s,key,val)
        db.commit()
        db.refresh(s)
        return s
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409,detail="email already exist")

@route.patch('/{student_id}',response_model=StudentResponse,summary= "updating the data of a student with given ID")
def update_student_patch(student_id : Annotated[int, Path(ge=1)],student_data : StudentUpdate, db : Annotated[Session,Depends(get_db)], admin : Annotated[User,Depends(req_admin)]):
    s = db.get(Student,student_id)
    if not s:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f'Student with ID: {student_id} is not found')
    try:
        for key,val in student_data.model_dump(exclude_unset=True).items():
            setattr(s,key,val)
        db.commit()
        db.refresh(s)
        return s
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409,detail="email already exist")

        
@route.delete('/{student_id}',summary= "deleting the data of a student with given ID")
def delete_student(student_id : Annotated[int, Path(ge=1)], db : Annotated[Session,Depends(get_db)], admin : Annotated[User,Depends(req_admin)]):
    s = db.get(Student,student_id)
    if not s:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f'Student with ID: {student_id} is not found')
    db.delete(s)
    db.commit()
    return {"message":f"student with id : {student_id} is deleted from the database"}