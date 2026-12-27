from typing import Annotated

from fastapi import Path,APIRouter,Depends,HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from fastapi.security import OAuth2PasswordRequestForm

from sql_models import User
from schemas import UserCreate,UserResponse,RefreshTokenRequest,UserRoleUpdate
from database import get_db
from logging_config import logger

from dependencies.auth import get_current_user,req_admin
from services import auth_service


route = APIRouter(prefix='/auth',tags=["Authentication"])


@route.post('/register',response_model=UserResponse,status_code=201)
def create_user(user_input : UserCreate, db:Annotated[Session, Depends(get_db)]):  
    try:
        result = auth_service.create_user(db, user_input)
        logger.info("User registered successfully")
        return result
    except ValueError as e:
        logger.warning("User registraion failed: %s", str(e))
        raise HTTPException(status_code=409, detail= str(e))
    except IntegrityError:
        logger.warning("User registraion failed: duplicate email")
        raise HTTPException(status_code=409, detail="email already exist")

@route.post('/login')
def login_user(user_input: Annotated[OAuth2PasswordRequestForm,Depends()], db: Annotated[Session,Depends(get_db)]):
    try:
        result = auth_service.login_user(db, user_input.username, user_input.password)
        logger.info("Logged in successfully")
        return result
    except ValueError as e:
        logger.warning("Login failed: %s", str(e))
        raise HTTPException(status_code=401, detail= str(e))

@route.get('/profile',response_model=UserResponse)
def get_profile(current_user : Annotated[User,Depends(get_current_user)], admin : Annotated[User,Depends(req_admin)]):
    return current_user

@route.post('/refresh')
def refresh_access_token(refresh_token : RefreshTokenRequest, db : Annotated[Session,Depends(get_db)]):
    try:
        result = auth_service.refresh_access_token(db,refresh_token.refresh_token)
        logger.info("Access token refreshed successfully")
        return result
    except ValueError as e:
        logger.warning("Token refresh failed: %s", str(e))
        raise HTTPException(status_code=401, detail= str(e))
    
@route.post('/logout')
def logout_user(refresh_token : RefreshTokenRequest, db : Annotated[Session,Depends(get_db)]):
    try:
        result = auth_service.logout_user(db, refresh_token.refresh_token)
        logger.info("User logged out successfully")
        return result
    except ValueError as e:
        logger.warning("Log out failed: %s", str(e))
        raise HTTPException(status_code=401, detail= str(e))
    except Exception:
        logger.exception("Unexpected error during logout")
        raise HTTPException(status_code=500, detail="Logout failed")

@route.patch('/users/{user_id}/role', response_model=UserResponse)
def change_role(user_id : Annotated[int,Path(ge=1)], role: UserRoleUpdate, admin : Annotated[User,Depends(req_admin)], db : Annotated[Session,Depends(get_db)]):
    try:
        result = auth_service.change_user_role(db, admin, user_id, role.role.value)
        logger.info("Role changed : user id= %s", user_id)
        return result
    except ValueError as e:
        logger.warning("Role change failed: %s", str(e))
        raise HTTPException(status_code=404, detail= str(e))
    except PermissionError as e:
        logger.warning("Role change failed: %s", str(e))
        raise HTTPException(status_code=403, detail= str(e))
    except Exception:
        logger.exception("Unexpected error during user role change")
        raise HTTPException(status_code= 500, detail='Role was not changed')