"""工单模型"""
from datetime import datetime
from sqlalchemy import Column, Integer, String, Text, DateTime, Enum, ForeignKey
from sqlalchemy.orm import relationship
import enum

from app.database import Base


class TicketStatus(str, enum.Enum):
    """工单状态枚举"""
    PENDING = "pending"      # 待处理
    IN_PROGRESS = "in_progress"  # 处理中
    RESOLVED = "resolved"    # 已解决
    CLOSED = "closed"        # 已关闭


class PriorityLevel(str, enum.Enum):
    """优先级枚举"""
    LOW = "low"              # 低
    MEDIUM = "medium"        # 中
    HIGH = "high"            # 高
    URGENT = "urgent"        # 紧急


class Ticket(Base):
    """工单模型"""
    __tablename__ = "tickets"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(200), nullable=False)
    description = Column(Text, nullable=False)
    status = Column(Enum(TicketStatus), default=TicketStatus.PENDING)
    priority = Column(Enum(PriorityLevel), default=PriorityLevel.MEDIUM)
    category = Column(String(50), default="general")  # 分类
    
    creator_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    assigned_user_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    resolved_at = Column(DateTime, nullable=True)

    # 关系
    creator = relationship("User", foreign_keys=[creator_id], back_populates="tickets_created")
    assigned_user = relationship("User", foreign_keys=[assigned_user_id], back_populates="tickets_assigned")
    comments = relationship("Comment", back_populates="ticket", order_by="Comment.created_at")

    def __repr__(self):
        return f"<Ticket(id={self.id}, title='{self.title}', status='{self.status.value}')>"
