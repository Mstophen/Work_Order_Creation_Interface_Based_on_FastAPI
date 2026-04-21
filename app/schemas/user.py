"""用户相关 Pydantic 模式"""
from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field


# ========== User Schemas ==========
class UserBase(BaseModel):
    username: str = Field(..., min_length=3, max_length=50)
    email: str


class UserCreate(UserBase):
    password: str = Field(..., min_length=6)


class UserUpdate(BaseModel):
    username: Optional[str] = Field(None, min_length=3, max_length=50)
    email: Optional[str] = None


class UserResponse(UserBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True
