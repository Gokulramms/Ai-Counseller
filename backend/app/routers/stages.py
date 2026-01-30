"""
Stage Management Router
Handles stage progression and status queries
"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import Optional, List

from app.core.database import get_db
from app.models.user import User, UserStage
from app.models.stage_transition import TriggerType
from app.utils.auth import get_current_user
from app.services.stage_transition_service import StageTransitionService
from app.utils.stage_guards import get_user_with_stage_info


router = APIRouter()


class StageProgressRequest(BaseModel):
    target_stage: Optional[UserStage] = None
    notes: Optional[str] = None


class StageProgressResponse(BaseModel):
    success: bool
    message: str
    current_stage: str
    next_stage: Optional[str]


@router.get("/status")
def get_stage_status(
    stage_data: dict = Depends(get_user_with_stage_info),
    db: Session = Depends(get_db)
):
    """
    Get current stage status with unlock requirements.
    This is called frequently by frontend to show progress.
    """
    user: User = stage_data["user"]
    stage_service = StageTransitionService(db)
    
    return {
        "current_stage": user.current_stage.value,
        "stage_info": stage_data["stage_info"],
        "next_stage": stage_data["next_stage"].value if stage_data["next_stage"] else None,
        "can_progress": stage_data["can_progress"],
        "unlock_requirements": [
            {
                "met": req.met,
                "description": req.description
            }
            for req in stage_data["unlock_requirements"]
        ],
        "onboarding_completed_at": user.onboarding_completed_at.isoformat() if user.onboarding_completed_at else None
    }


@router.post("/progress", response_model=StageProgressResponse)
def progress_to_next_stage(
    request: StageProgressRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Attempt to progress to next stage.
    If target_stage is provided, try to reach that stage.
    Otherwise, progress to immediate next stage.
    """
    stage_service = StageTransitionService(db)
    
    # Determine target
    if request.target_stage:
        target = request.target_stage
    else:
        target = stage_service.get_next_stage(current_user.current_stage)
        if not target:
            raise HTTPException(
                status_code=400,
                detail="You are already at the final stage"
            )
    
    # Attempt transition
    success, error = stage_service.transition_to_stage(
        user=current_user,
        target_stage=target,
        triggered_by=TriggerType.USER,
        notes=request.notes
    )
    
    if not success:
        # Get requirements to show user what's missing
        requirements = stage_service.get_unlock_requirements(current_user, target)
        raise HTTPException(
            status_code=403,
            detail={
                "error": "REQUIREMENTS_NOT_MET",
                "message": error,
                "requirements": [
                    {"met": req.met, "description": req.description}
                    for req in requirements
                ]
            }
        )
    
    # Refresh user to get updated stage
    db.refresh(current_user)
    next_stage = stage_service.get_next_stage(current_user.current_stage)
    
    return StageProgressResponse(
        success=True,
        message=f"Successfully progressed to {current_user.current_stage.value}",
        current_stage=current_user.current_stage.value,
        next_stage=next_stage.value if next_stage else None
    )


@router.get("/history")
def get_stage_history(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get user's stage transition history"""
    from app.models.stage_transition import StageTransition
    
    transitions = db.query(StageTransition).filter(
        StageTransition.user_id == current_user.id
    ).order_by(StageTransition.created_at.desc()).all()
    
    return {
        "transitions": [t.to_dict() for t in transitions]
    }


@router.get("/all-stages")
def get_all_stages(db: Session = Depends(get_db)):
    """Get information about all stages (for UI reference)"""
    stage_service = StageTransitionService(db)
    
    return {
        "stages": [
            {
                "value": stage.value,
                "level": stage_service.get_stage_level(stage),
                **stage_service.get_stage_info(stage)
            }
            for stage in StageTransitionService.STAGE_ORDER
        ]
    }
