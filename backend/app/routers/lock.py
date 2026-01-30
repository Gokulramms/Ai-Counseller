from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.models.user import User
from app.models.shortlist import Shortlist
from app.utils.auth import get_current_user

router = APIRouter()


@router.get("/list")
def get_locked_universities(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get user's locked universities (shortlisted)"""
    # Using Shortlist as the lock mechanism
    locked = db.query(Shortlist).filter(
        Shortlist.user_id == current_user.id
    ).all()
    
    return locked
