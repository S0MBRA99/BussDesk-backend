from pydantic import BaseModel, EmailStr, Field
from datetime import datetime


# Schema para registro de usuario
class UserRegister(BaseModel):
    name: str = Field(..., min_length=2, max_length=100)
    email: EmailStr
    phone: str = Field(..., min_length=10, max_length=20)
    password: str = Field(..., min_length=8)


# Schema para login
class UserLogin(BaseModel):
    email: EmailStr
    password: str


# Schema para la respuesta (sin mostrar la contraseña)
class UserResponse(BaseModel):
    id: int
    name: str
    email: str
    phone: str
    created_at: datetime | None = None

    class Config:
        from_attributes = True  # Permite convertir modelos SQLAlchemy a Pydantic


# Schema para el token de respuesta
class Token(BaseModel):
    access_token: str
    token_type: str


# Schema para datos del token
class TokenData(BaseModel):
    email: str | None = None