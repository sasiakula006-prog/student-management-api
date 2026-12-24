from typing import Annotated

from fastapi import Path,APIRouter,Depends,HTTPException
from security import hash_password,verify_password,dummy_password,hash_refresh_token
from sql_models import User,RefreshToken
from schemas import UserCreate,UserResponse,RefreshTokenRequest,UserRoleUpdate
from sqlalchemy import select
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from database import get_db
from jwt_handler import verify_token,get_token,create_access_token,create_refresh_token,verify_refresh_token,REFRESH_TOKEN_EXPIRE_DAYS
from fastapi.security import OAuth2PasswordRequestForm
from datetime import datetime,timezone,timedelta

route = APIRouter(prefix='/auth',tags=["Authentication"])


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

@route.post('/register',response_model=UserResponse,status_code=201)
def create_user(user_input : UserCreate, db:Annotated[Session, Depends(get_db)]):
    u = User(email = user_input.email,hased_password = hash_password(user_input.password))
    try:
        db.add(u)
        db.commit()
        db.refresh(u)
        return u
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409, detail="email already exist")



@route.post('/login')
def login_user(user_input: Annotated[OAuth2PasswordRequestForm,Depends()], db: Annotated[Session,Depends(get_db)]):
    u = db.execute(select(User).where(User.email == user_input.username)).scalar_one_or_none()
    if u and verify_password(user_input.password,u.hased_password):
        r_token = create_refresh_token({'sub' : str(u.id)})
        rt = RefreshToken(user_id = u.id, token_hash = hash_refresh_token(r_token), expires_at = datetime.now(timezone.utc)+timedelta(days=REFRESH_TOKEN_EXPIRE_DAYS))
        db.add(rt)
        db.commit()
        return {"access_token" : create_access_token({'sub' : str(u.id)}), "refresh_token" : r_token,"token_type" : "bearer"}
    verify_password(user_input.password,dummy_password)
    raise HTTPException(status_code=401, detail="Unautherized")

@route.get('/profile',response_model=UserResponse)
def get_profile(current_user : Annotated[User,Depends(get_current_user)], admin : Annotated[User,Depends(req_admin)]):
    return current_user

@route.post('/refresh')
def refresh_access_token(refresh_token : RefreshTokenRequest, db : Annotated[Session,Depends(get_db)], admin : Annotated[User,Depends(req_admin)]):
    data = verify_refresh_token(refresh_token.refresh_token)
    if not data or not data.get('sub'):
        raise HTTPException(status_code=401, detail="Invalid or expired refresh token")
    user = db.get(User,int(data.get("sub")))
    if not user:
        raise HTTPException(status_code=401, detail="Invalid or expired refresh token")
    old_token = db.execute(select(RefreshToken).where(RefreshToken.token_hash == hash_refresh_token(refresh_token.refresh_token)).with_for_update()).scalar_one_or_none()
    if not old_token or old_token.revoked:
        raise HTTPException(status_code=401, detail="Invalid or expired refresh token")
    old_token.revoked = True
    new_token = create_refresh_token({"sub" : str(user.id)})
    new_rt = RefreshToken(user_id = user.id, token_hash = hash_refresh_token(new_token), expires_at = datetime.now(timezone.utc)+timedelta(days=REFRESH_TOKEN_EXPIRE_DAYS))
    try:
        db.add(new_rt)
        db.commit()
    except Exception:
        db.rollback()
        raise HTTPException(status_code=500, detail="Token rotation failed")
    return {"access_token" : create_access_token({"sub": str(user.id)}), "refresh_token" : new_token, "token_type" : "bearer"}
    
@route.post('/logout')
def logout_user(refresh_token : RefreshTokenRequest, db : Annotated[Session,Depends(get_db)]):
    token = db.execute(select(RefreshToken).where(RefreshToken.token_hash == hash_refresh_token(refresh_token.refresh_token)).with_for_update()).scalar_one_or_none()
    if not token or token.revoked:
        raise HTTPException(status_code=401, detail= "unautherized")
    token.revoked = True
    try:
        db.commit()
    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Logout failed"
        )
    return {"message" : "logged out successfully"}

@route.patch('/users/{user_id}/role', response_model=UserResponse)
def change_role(user_id : Annotated[int,Path(ge=1)], role: UserRoleUpdate, admin : Annotated[User,Depends(req_admin)], db : Annotated[Session,Depends(get_db)]):
    u = db.get(User,user_id)
    if not u:
        raise HTTPException(status_code= 404, detail= "User Not Found")
    if admin.id == user_id:
        raise HTTPException(status_code= 403, detail= "role can't be changed")
    try:
        u.role = role.role.value
        db.commit()
        db.refresh(u)
        return u
    except Exception:
        db.rollback()
        raise HTTPException(status_code= 500, detail='role was not changed')
