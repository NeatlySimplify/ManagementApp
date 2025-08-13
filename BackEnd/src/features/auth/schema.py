from pydantic import BaseModel, EmailStr
from uuid import uuid4, UUID


class Login(BaseModel):
    email: EmailStr
    password: str

class LoginOnToken(BaseModel):
    email: EmailStr
    token: UUID

class Email(BaseModel):
    email: EmailStr


class Register(Login):
    name: str
    token: UUID = uuid4()
    type_tag: str
