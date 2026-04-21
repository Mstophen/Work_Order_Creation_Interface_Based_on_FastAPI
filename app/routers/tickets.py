"""工单管理路由"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import func
from typing import List

from app.database import get_db
from app.models import User, Ticket, TicketStatus, PriorityLevel
from app.schemas import (
    TicketCreate, TicketResponse, TicketUpdate, TicketDetailResponse,
    TicketStatusEnum, PriorityLevelEnum
)

router = APIRouter(prefix="/tickets", tags=["工单管理"])


@router.post("/", response_model=TicketResponse, status_code=status.HTTP_201_CREATED)
def create_ticket(ticket: TicketCreate, creator_id: int, db: Session = Depends(get_db)):
    """创建新工单"""
    creator = db.query(User).filter(User.id == creator_id).first()
    if not creator:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="创建者用户不存在"
        )
    
    db_ticket = Ticket(
        title=ticket.title,
        description=ticket.description,
        category=ticket.category,
        priority=PriorityLevel(ticket.priority.value),
        status=TicketStatus.PENDING,
        creator_id=creator_id
    )
    db.add(db_ticket)
    db.commit()
    db.refresh(db_ticket)
    return db_ticket


@router.get("/", response_model=List[TicketResponse])
def list_tickets(
    status_filter: TicketStatusEnum = None,
    priority_filter: PriorityLevelEnum = None,
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    """获取工单列表（支持过滤）"""
    query = db.query(Ticket)
    
    if status_filter:
        query = query.filter(Ticket.status == TicketStatus(status_filter.value))
    if priority_filter:
        query = query.filter(Ticket.priority == PriorityLevel(priority_filter.value))
    
    tickets = query.offset(skip).limit(limit).all()
    return tickets


@router.get("/{ticket_id}", response_model=TicketDetailResponse)
def get_ticket(ticket_id: int, db: Session = Depends(get_db)):
    """获取工单详情（包含创建者、分配者和评论）"""
    ticket = db.query(Ticket).filter(Ticket.id == ticket_id).first()
    if not ticket:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="工单不存在"
        )
    return ticket


@router.put("/{ticket_id}", response_model=TicketResponse)
def update_ticket(ticket_id: int, ticket_update: TicketUpdate, db: Session = Depends(get_db)):
    """更新工单信息"""
    db_ticket = db.query(Ticket).filter(Ticket.id == ticket_id).first()
    if not db_ticket:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="工单不存在"
        )
    
    update_data = ticket_update.model_dump(exclude_unset=True)
    
    if "status" in update_data and update_data["status"] == TicketStatusEnum.resolved:
        from datetime import datetime
        update_data["resolved_at"] = datetime.utcnow()
    
    if "status" in update_data:
        update_data["status"] = TicketStatus(update_data["status"].value)
    if "priority" in update_data:
        update_data["priority"] = PriorityLevel(update_data["priority"].value)
    
    for field, value in update_data.items():
        setattr(db_ticket, field, value)
    
    db.commit()
    db.refresh(db_ticket)
    return db_ticket


@router.delete("/{ticket_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_ticket(ticket_id: int, db: Session = Depends(get_db)):
    """删除工单"""
    db_ticket = db.query(Ticket).filter(Ticket.id == ticket_id).first()
    if not db_ticket:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="工单不存在"
        )
    
    db.delete(db_ticket)
    db.commit()
    return None


@router.get("/stats/summary")
def get_ticket_summary(db: Session = Depends(get_db)):
    """获取工单统计摘要"""
    total = db.query(func.count(Ticket.id)).scalar()
    pending = db.query(func.count(Ticket.id)).filter(Ticket.status == TicketStatus.PENDING).scalar()
    in_progress = db.query(func.count(Ticket.id)).filter(Ticket.status == TicketStatus.IN_PROGRESS).scalar()
    resolved = db.query(func.count(Ticket.id)).filter(Ticket.status == TicketStatus.RESOLVED).scalar()
    closed = db.query(func.count(Ticket.id)).filter(Ticket.status == TicketStatus.CLOSED).scalar()
    
    return {
        "total": total,
        "pending": pending,
        "in_progress": in_progress,
        "resolved": resolved,
        "closed": closed
    }
