from typing import Annotated
import os

import jwt
from datetime import datetime, timedelta, timezone
from fastapi import Depends
from fastapi.security import OAuth2PasswordBearer

from dotenv import load_dotenv
from pathlib import Path

def get_secret(file_env_name: str):
    file_path = os.getenv(file_env_name)

    if file_path:
        return Path(file_path).read_text().strip()

    raise RuntimeError("Secret is not set")

load_dotenv("sms.env")

SECRET_KEY = get_secret("SECRET_KEY_FILE")

ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30
REFRESH_TOKEN_EXPIRE_DAYS = 7

def create_access_token(data : dict):
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({'exp': expire, 'type' : 'access'})
    return jwt.encode(to_encode,SECRET_KEY,algorithm=ALGORITHM)

def create_refresh_token(data : dict):
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + timedelta(days=REFRESH_TOKEN_EXPIRE_DAYS)
    to_encode.update({'exp' : expire, 'type' : 'refresh'})
    return jwt.encode(to_encode,SECRET_KEY,algorithm=ALGORITHM)

oauth2_schema = OAuth2PasswordBearer(tokenUrl='/auth/login')

def get_token(token : Annotated[str,Depends(oauth2_schema)]):
    return token

def verify_token(token : str):
    try:
        payload = jwt.decode(token,SECRET_KEY,algorithms=[ALGORITHM])
        return payload
    except jwt.InvalidTokenError:
        return None

def verify_refresh_token(token: str):
    try:
        payload = jwt.decode(token,SECRET_KEY,algorithms=[ALGORITHM])
        if payload.get('type') == 'refresh':
            return payload
        return None
    except jwt.InvalidTokenError:
        return None      

    