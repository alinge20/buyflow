from datetime import datetime
from typing import Optional

from pydantic import BaseModel, EmailStr, Field, field_validator
import re


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


class TokenPayload(BaseModel):
    sub: str
    exp: int


class UserBase(BaseModel):
    id: int
    name: str
    email: EmailStr
    role: str
    registered_at: datetime

    class Config:
        from_attributes = True


class UserCreate(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    email: EmailStr
    # Password policy: min 8 chars, at least 1 uppercase, 1 lowercase, 1 number
    password: str = Field(min_length=8, max_length=255)
    role: str = Field(default="cliente")

    @field_validator("password")
    @classmethod
    def validate_password_strength(cls, v: str) -> str:
        pattern = re.compile(r"^(?=.*[a-z])(?=.*[A-Z])(?=.*\d).{8,}$")
        if not pattern.match(v):
            raise ValueError(
                "La contraseña debe tener al menos 8 caracteres e incluir mayúsculas, minúsculas y números"
            )
        return v

    @field_validator("role")
    @classmethod
    def validate_role(cls, v: str) -> str:
        allowed = {"cliente", "admin"}
        if v not in allowed:
            raise ValueError(f"Rol inválido. Debe ser uno de: {', '.join(sorted(allowed))}")
        return v


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class UserPublic(BaseModel):
    id: int
    name: str
    email: EmailStr
    role: str

    class Config:
        from_attributes = True
