"""工单相关 Pydantic 模式"""
from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel, Field
from enum import Enum


# 枚举类定义
class TicketStatusEnum(str, Enum):
    pending = "pending"
    in_progress = "in_progress"
    resolved = "resolved"
    closed = "closed"


class PriorityLevelEnum(str, Enum):
    low = "low"
    medium = "medium"
    high = "high"
    urgent = "urgent"


# ========== Ticket Schemas ==========
class TicketBase(BaseModel):
    title: str = Field(..., min_length=5, max_length=200)
    description: str = Field(..., min_length=10)
    category: Optional[str] = "general"
    priority: PriorityLevelEnum = PriorityLevelEnum.medium


class TicketCreate(TicketBase):
    pass


class TicketUpdate(BaseModel):
    title: Optional[str] = Field(None, min_length=5, max_length=200)
    description: Optional[str] = Field(None, min_length=10)
    status: Optional[TicketStatusEnum] = None
    priority: Optional[PriorityLevelEnum] = None
    category: Optional[str] = None
    assigned_user_id: Optional[int] = None


class TicketResponse(TicketBase):
    id: int
    status: TicketStatusEnum
    creator_id: int
    assigned_user_id: Optional[int] = None
    created_at: datetime
    updated_at: datetime
    resolved_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class TicketDetailResponse(TicketResponse):
    creator: dict
    assigned_user: Optional[dict] = None
    comments: List[dict] = []
