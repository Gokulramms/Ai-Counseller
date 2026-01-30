"""
Profile router with strength calculation endpoint
"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.user import User
from app.models.profile import Profile
from app.utils.auth import get_current_user
from app.services.scoring.profile_scoring import ProfileScoringService

router = APIRouter()


@router.get("/strength")
def get_profile_strength(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get cached or calculate profile strength scores"""
    
    # Get profile
    profile = db.query(Profile).filter(Profile.user_id == current_user.id).first()
    if not profile:
        raise HTTPException(status_code=404, detail="Profile not found")
    
    # Calculate/update strength
    scoring_service = ProfileScoringService(db)
    strength = scoring_service.update_profile_strength(profile)
    
    return strength.to_dict()


@router.post("/recalculate-strength")
def recalculate_profile_strength(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Force recalculation of profile strength"""
    
    profile = db.query(Profile).filter(Profile.user_id == current_user.id).first()
    if not profile:
        raise HTTPException(status_code=404, detail="Profile not found")
    
    scoring_service = ProfileScoringService(db)
    strength = scoring_service.update_profile_strength(profile)
    
    return {"message": "Profile strength recalculated", "strength": strength.to_dict()}
