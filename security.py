from pwdlib import PasswordHash
import hashlib

password_hash = PasswordHash.recommended()


def hash_password(password:str) -> str:
    return password_hash.hash(password)
    

def verify_password(plain_password : str,hashed_password: str):
    return password_hash.verify(plain_password,hashed_password)

dummy_password = password_hash.hash("DUMMY_PASSWORD")

def hash_refresh_token(refresh_token : str ):
    return hashlib.sha256(refresh_token.encode()).hexdigest()