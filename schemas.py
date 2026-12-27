from pydantic import BaseModel,Field,ConfigDict,EmailStr
from enum import Enum

class StudentCreate(BaseModel):
    name : str = Field(min_length=2,max_length=50)
    age : int = Field(gt=0,le=100)
    department : str
    email : EmailStr 

class StudentResponse(BaseModel):
    model_config = ConfigDict(from_attributes= True)

    id : int
    name : str 
    age : int
    department : str 
    email : EmailStr 

class StudentUpdate(BaseModel):
    name : str|None = Field(default=None,min_length=2,max_length=50)
    age : int|None = Field(default=None,gt=0,le=100)
    department : str|None = None
    email : EmailStr|None = None

class UserCreate(BaseModel):
    email : EmailStr
    password : str  = Field(min_length=8)

class UserResponse(BaseModel):
    id : int
    email : EmailStr
    role : str

class RefreshTokenRequest(BaseModel):
    refresh_token: str

class UserRoleName(str,Enum):
    STUDENT = 'student'
    ADMIN = 'admin'

class UserRoleUpdate(BaseModel):
    role: UserRoleName