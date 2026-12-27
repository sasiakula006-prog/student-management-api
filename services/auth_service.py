from datetime import datetime,timezone,timedelta

from schemas import UserCreate
from sql_models import User,RefreshToken
from security import hash_password,verify_password,hash_refresh_token,dummy_password
from jwt_handler import create_access_token,create_refresh_token,verify_refresh_token,REFRESH_TOKEN_EXPIRE_DAYS

from repositories import auth_repository

def create_user(db, user_input: UserCreate):
    existing_user = auth_repository.get_by_email(db,user_input.email)
    if existing_user:
        raise ValueError("Email already registered")
    u = User(email = user_input.email,hased_password = hash_password(user_input.password))
    return auth_repository.create_user(db,u)

def login_user(db, email: str, password):
    user = auth_repository.get_by_email(db,email)
    if user and verify_password(password, user.hased_password):
        r_token = create_refresh_token({'sub' : str(user.id)})
        rt = RefreshToken(user_id = user.id, token_hash = hash_refresh_token(r_token), expires_at = datetime.now(timezone.utc)+timedelta(days=REFRESH_TOKEN_EXPIRE_DAYS))
        auth_repository.create_refresh_token(db, rt)
        return {"access_token": create_access_token({"sub": str(user.id)}),
                "refresh_token": rt,
                "token_type": "bearer"}
    verify_password(password, dummy_password)
    return ValueError("Invalid credentials")

def refresh_access_token(db, token: str):
    data = verify_refresh_token(token)
    if not data or not data.get("sub"):
        raise ValueError("Invalid or expired refresh_token")
    
    user_id = data["sub"]
    if not user_id.isdigit():
        raise ValueError("Invalid or expired refresh_token")

    user = db.get(User,int(user_id))
    if not user:
        raise ValueError("Invalid or expired refresh token")

    old_token = auth_repository.get_refresh_token(db, hash_refresh_token(token))
    if not old_token or old_token.revoked:
        raise ValueError("Invalid or expired refresh_token")

    new_token = create_refresh_token({"sub": user_id})
    new_rt = RefreshToken(user_id=user.id,
        token_hash=hash_refresh_token(new_token),
        expires_at=datetime.now(timezone.utc) +
                   timedelta(days=REFRESH_TOKEN_EXPIRE_DAYS))

    auth_repository.rotate_refresh_token(db,old_token,new_rt)

    return {"access_token": create_access_token({"sub": str(user.id)}),
        "refresh_token": new_token,
        "token_type": "bearer"}

def logout_user(db, token: str):
    rt = auth_repository.get_refresh_token(db, hash_refresh_token(token))
    if not rt or rt.revoked:
        raise ValueError("unautherized")
    auth_repository.revoke_refresh_token(db, rt)
    return {"message" : "logged out successfully"}

def get_user_by_id(db, id):
    user = auth_repository.get_by_id(db, id)

def change_user_role(db, admin: User,user_id, role):
    user = auth_repository.get_by_id(db, user_id)
    if not user:
        raise ValueError("User Not Found")
    if user_id == admin.id:
        raise PermissionError("Role can't be changed")
    return auth_repository.change_role(db, user, role)