from typing import Annotated
from fastapi import Depends,HTTPException
from jwt_handler import get_token,verify_token
from sqlalchemy.orm import Session
from sql_models import User
from database import get_db

def get_current_user(token : Annotated[str,Depends(get_token)], db : Annotated[Session,Depends(get_db)]):
    payload = verify_token(token)
    if not payload:
        raise HTTPException(status_code=401, detail="Unautherized")
    if payload.get("type") != "access":
        raise HTTPException(status_code=401, detail="Unautherized")
    user_id = payload["sub"]
    if not user_id or not user_id.isdigit():
        raise HTTPException(status_code=401, detail="Unautherized")
    user = db.get(User,int(user_id))
    if not user:
        raise HTTPException(status_code=401, detail="Unautherized")
    return user

def req_admin(user : Annotated[User,Depends(get_current_user)]):
    if user.role == "admin":
        return user
    raise HTTPException(status_code=403,detail="Forbidden")