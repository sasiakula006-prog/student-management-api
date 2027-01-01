from typing import Annotated

from fastapi import APIRouter,status,Path,Query,Depends,HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from sql_models import User
from schemas import StudentCreate,StudentResponse,StudentUpdate
from database import get_db
from logging_config import logger

from dependencies.auth import req_admin,get_current_user
from services import student_service

route = APIRouter(prefix='/students',tags=['Students'])


def pagination_params(skip : Annotated[int,Query(ge=0)] = 0, limit : Annotated[int,Query(ge=1,le=100)] = 10):
    return {"skip" : skip, "limit" : limit}

def get_pagination(pag : Annotated[dict,Depends(pagination_params)]):
    return pag


@route.post('/',response_model=StudentResponse,status_code=status.HTTP_201_CREATED)
def create_student(student : StudentCreate,db : Annotated[Session,Depends(get_db)],admin : Annotated[User,Depends(req_admin)]): 
    try:
        return student_service.create_student(db,student)
    except ValueError as e:
        raise HTTPException(status_code=409,detail=str(e))
    except IntegrityError:
        raise HTTPException(status_code=409,detail = "Email already exists")


@route.get('/',response_model=list[StudentResponse])
def get_students(*,pag : Annotated[dict,Depends(get_pagination)],
                department: Annotated[str|None, Query()] = None, 
                min_age: Annotated[int|None, Query()] = None,
                search: Annotated[str|None, Query(description="you can search by name or by email")] = None, 
                sort_by: Annotated[str|None, Query(pattern="^(id|name|age)$")] = None,
                order: Annotated[str, Query(pattern="^(asc|desc)$")] = "asc",
                db: Annotated[Session,Depends(get_db)], 
                token : Annotated[User,Depends(get_current_user)]):
    logger.info("fetching students")
    return student_service.get_students(db, pag["skip"], pag["limit"], department, min_age, search, sort_by, order)

@route.get('/{student_id}',response_model=StudentResponse,summary="Searching for a student by ID")
def get_student_by_id(student_id : Annotated[int, Path(ge=1)],db : Annotated[Session,Depends(get_db)], token : Annotated[User,Depends(get_current_user)]):
    try:
        logger.info("fetching student with student id=%d",student_id)
        return student_service.get_by_id(db,student_id)
    except ValueError as e:
        logger.warning("student fetching failed: %s", str(e))
        raise HTTPException(status_code= status.HTTP_404_NOT_FOUND, detail= str(e))

@route.put('/{student_id}',response_model=StudentResponse,summary= "updating the data of a student with given ID")
def update_student(student_id : Annotated[int, Path(ge=1)],student_data : StudentCreate,db : Annotated[Session,Depends(get_db)],admin : Annotated[User,Depends(req_admin)]):
    try:
        logger.info("updating the student details: id=%d",student_id)
        return student_service.update_student(student_id,student_data,db)
    except ValueError as e:
        logger.warning("Student update failed: %s", str(e))
        raise HTTPException(status_code= status.HTTP_404_NOT_FOUND, detail= str(e))
    except IntegrityError:
        logger.warning("Student update failed: duplicate email, id=%s", student_id)
        raise HTTPException(status_code=409,detail="email already exist")

@route.patch('/{student_id}',response_model=StudentResponse,summary= "updating the data of a student with given ID")
def update_student_patch(student_id : Annotated[int, Path(ge=1)],student_data : StudentUpdate, db : Annotated[Session,Depends(get_db)], admin : Annotated[User,Depends(req_admin)]):
    try:
        r = student_service.update_student_partial(student_id, student_data, db)
        logger.info("updating student details: id=%s", student_id)
        return r
    except ValueError as e:
        logger.warning("Student partial update failed: %s", str(e))
        raise HTTPException(status_code= status.HTTP_404_NOT_FOUND, detail= str(e))
    except IntegrityError:
        logger.warning("Student update failed: duplicate email, id=%d", student_id)
        raise HTTPException(status_code=409,detail="email already exist")

        
@route.delete('/{student_id}',summary= "deleting the data of a student with given ID")
def delete_student(student_id : Annotated[int, Path(ge=1)], db : Annotated[Session,Depends(get_db)], admin : Annotated[User,Depends(req_admin)]):
    try:
        r = student_service.delete_student(student_id, db)
        logger.info("deleting the student: id= %d", student_id)
        return r
    except ValueError:
        logger.warning("deletion failed: Student with id=%d is not found", student_id)
        raise HTTPException(status_code= status.HTTP_404_NOT_FOUND, detail= f"Student with id:{student_id} is not found")