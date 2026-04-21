"""评论相关 Pydantic 模式"""
from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field


# ========== Comment Schemas ==========
class CommentBase(BaseModel):
    content: str = Field(..., min_length=1)


class CommentCreate(CommentBase):
    ticket_id: int


class CommentUpdate(BaseModel):
    content: Optional[str] = Field(None, min_length=1)


class CommentResponse(CommentBase):
    id: int
    ticket_id: int
    author_id: int
    created_at: datetime

    class Config:
        from_attributes = True
