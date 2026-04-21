"""评论管理路由"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app.database import get_db
from app.models import User, Ticket, Comment
from app.schemas import (
    CommentCreate, CommentResponse,
)

router = APIRouter(prefix="/comments", tags=["评论管理"])


@router.post("/", response_model=CommentResponse, status_code=status.HTTP_201_CREATED)
def create_comment(comment: CommentCreate, author_id: int, db: Session = Depends(get_db)):
    """创建评论"""
    ticket = db.query(Ticket).filter(Ticket.id == comment.ticket_id).first()
    if not ticket:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="工单不存在"
        )
    
    author = db.query(User).filter(User.id == author_id).first()
    if not author:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="作者用户不存在"
        )
    
    db_comment = Comment(
        content=comment.content,
        ticket_id=comment.ticket_id,
        author_id=author_id
    )
    db.add(db_comment)
    db.commit()
    db.refresh(db_comment)
    return db_comment


@router.get("/ticket/{ticket_id}", response_model=List[CommentResponse])
def get_ticket_comments(ticket_id: int, db: Session = Depends(get_db)):
    """获取某工单的所有评论"""
    comments = db.query(Comment).filter(Comment.ticket_id == ticket_id).all()
    return comments
