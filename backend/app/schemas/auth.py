"""
Authentication & User Pydantic Schemas.
"""

from pydantic import BaseModel, EmailStr, ConfigDict
from typing import Literal, Optional
from datetime import datetime

class UserBase(BaseModel):
    name: str
    email: EmailStr
    role: Literal["ADMIN", "ANALYST", "CLINICIAN", "RESEARCHER"] = "ANALYST"

class UserCreate(UserBase):
    password: str

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class UserResponse(UserBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    is_active: bool
    created_at: datetime

class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: UserResponse
