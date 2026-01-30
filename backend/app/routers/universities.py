from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional
from app.core.database import get_db
from app.models.user import User
from app.models.university import University
from app.models.shortlist import Shortlist
from app.utils.auth import get_current_user
from pydantic import BaseModel

router = APIRouter()


class ShortlistCreate(BaseModel):
    university_id: int


@router.get("/list")
def get_universities_list(
    country: Optional[str] = None,
    max_tuition: Optional[float] = None,
    program: Optional[str] = None,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get list of all universities with optional filters"""
    
    query = db.query(University)
    
    # Apply filters if provided
    if country:
        query = query.filter(University.country == country)
    if max_tuition:
        query = query.filter(University.tuition_fee <= max_tuition)
    if program:
        query = query.filter(University.program_type == program)
    
    # Get all universities
    universities = query.order_by(University.ranking).all()
    
    return universities


@router.get("/{university_id}")
def get_university(
    university_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get university details"""
    
    university = db.query(University).filter(University.id == university_id).first()
    if not university:
        raise HTTPException(status_code=404, detail="University not found")
    
    return university


@router.post("/shortlist")
def add_to_shortlist(
    shortlist_data: ShortlistCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Add university to shortlist"""
    
    # Check if university exists
    university = db.query(University).filter(University.id == shortlist_data.university_id).first()
    if not university:
        raise HTTPException(status_code=404, detail="University not found")
    
    # Check if already shortlisted
    existing = db.query(Shortlist).filter(
        Shortlist.user_id == current_user.id,
        Shortlist.university_id == shortlist_data.university_id
    ).first()
    
    if existing:
        return {"message": "University already in shortlist"}
    
    # Create shortlist entry
    shortlist = Shortlist(
        user_id=current_user.id,
        university_id=shortlist_data.university_id
    )
    
    db.add(shortlist)
    db.commit()
    
    return {"message": "University added to shortlist successfully"}


@router.get("/shortlist/my")
def get_my_shortlist(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get user's shortlisted universities"""
    shortlists = db.query(Shortlist).filter(Shortlist.user_id == current_user.id).all()
    
    return shortlists


@router.delete("/shortlist/{university_id}")
def remove_from_shortlist(
    university_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Remove university from shortlist"""
    shortlist = db.query(Shortlist).filter(
        Shortlist.user_id == current_user.id,
        Shortlist.university_id == university_id
    ).first()
    
    if not shortlist:
        raise HTTPException(status_code=404, detail="University not in shortlist")
    
    db.delete(shortlist)
    db.commit()
    
    return {"message": "University removed from shortlist"}
