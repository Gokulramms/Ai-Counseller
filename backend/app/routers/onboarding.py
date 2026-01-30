from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.models.user import User, UserStage
from app.models.profile import Profile
from app.schemas.profile import ProfileCreate, ProfileResponse
from app.utils.auth import get_current_user

router = APIRouter()


@router.post("/profile", response_model=ProfileResponse, status_code=status.HTTP_201_CREATED)
def create_profile(
    profile_data: ProfileCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Create user profile during onboarding"""
    # Check if profile already exists
    if current_user.profile:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Profile already exists"
        )
    
    # Create profile
    new_profile = Profile(
        user_id=current_user.id,
        **profile_data.model_dump()
    )
    
    db.add(new_profile)
    
    # Update user stage to DASHBOARD_ACTIVE (profile completed)
    current_user.current_stage = UserStage.DASHBOARD_ACTIVE
    
    db.commit()
    db.refresh(new_profile)
    
    return new_profile


@router.get("/profile", response_model=ProfileResponse)
def get_profile(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get user profile"""
    if not current_user.profile:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Profile not found. Please complete onboarding."
        )
    
    return current_user.profile


@router.get("/status")
def get_onboarding_status(current_user: User = Depends(get_current_user)):
    """Check if user has completed onboarding"""
    return {
        "completed": current_user.profile is not None,
        "current_stage": current_user.current_stage.value
    }
