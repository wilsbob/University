from pydantic import BaseModel, EmailStr

class UserRegister(BaseModel):
    nombre: str
    email: EmailStr
    password: str

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class UserResponse(BaseModel):
    uid: str
    nombre: str
    email: str
    rol: str

class TokenResponse(BaseModel):
    access_token: str
    token_type: str = 'bearer'