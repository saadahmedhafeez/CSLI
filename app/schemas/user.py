from pydantic import BaseModel, EmailStr
from .base import CommonFieldsSchema

class UserBase(BaseModel):
    username: str
    email: EmailStr
    role: str

class UserCreate(BaseModel):
    username: str
    email: EmailStr
    password: str

class UserRead(UserBase, CommonFieldsSchema):
    pass
