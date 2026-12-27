from sqlalchemy import select
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from sql_models  import User,RefreshToken

def create_user(db: Session, user:User):
    try:
        db.add(user)
        db.commit()
        db.refresh(user)
        return user
    except IntegrityError:
        db.rollback()
        raise

def get_by_email(db: Session, email: str):
    return db.execute(select(User).where(User.email==email)).scalar_one_or_none() 

def get_by_id(db: Session, id: int):
    return db.get(User, id)

def create_refresh_token(db: Session, token):
    try:
        db.add(token)
        db.commit()
        db.refresh(token)
    except Exception:
        db.rollback()
        raise

def get_refresh_token(db: Session, token_hash: str):    
    return db.execute(select(RefreshToken).where(RefreshToken.token_hash==token_hash).with_for_update()).scalar_one_or_none()

def rotate_refresh_token(db: Session, old_token: RefreshToken, new_token: RefreshToken):
    try:      
        old_token.revoked = True
        db.refresh(old_token)
        db.add(new_token)
        db.commit()
        db.refresh(new_token)
        return new_token
    except Exception:
        db.rollback()
        raise

def revoke_refresh_token(db: Session, token: RefreshToken):
    token.revoked = True
    db.commit()
    db.refresh(token)
    return token

def change_role(db: Session, user: User, role):
    try:
        user.role = role
        db.commit()
        db.refresh(user)
        return user
    except Exception:
        db.rollback()
        raise
