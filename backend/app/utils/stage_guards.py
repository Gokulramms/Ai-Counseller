"""
Stage Guards - Route-level enforcement
Use as FastAPI dependencies to protect routes by stage
"""
from fastapi import HTTPException, status, Depends
from sqlalchemy.orm import Session
from typing import Optional

from app.models.user import User, UserStage
from app.core.database import get_db
from app.utils.auth import get_current_user
from app.services.stage_transition_service import StageTransitionService


class StageGuardError(HTTPException):
    """Custom exception for stage-related blocks"""
    def __init__(
        self,
        current_stage: UserStage,
        required_stage: UserStage,
        requirements: list,
        detail: str = "Stage requirements not met"
    ):
        super().__init__(
            status_code=status.HTTP_403_FORBIDDEN,
            detail={
                "error": "STAGE_LOCKED",
                "message": detail,
                "current_stage": current_stage.value,
                "required_stage": required_stage.value,
                "requirements": [
                    {
                        "met": req.met,
                        "description": req.description
                    }
                    for req in requirements
                ]
            }
        )


def require_stage(minimum_stage: UserStage):
    """
    Dependency factory for stage-based route protection.
    
    Usage:
        @router.get("/universities", dependencies=[Depends(require_stage(UserStage.DISCOVERY_ENABLED))])
        def get_universities(...):
            ...
    """
    def stage_checker(
        current_user: User = Depends(get_current_user),
        db: Session = Depends(get_db)
    ):
        stage_service = StageTransitionService(db)
        
        if not stage_service.can_access_stage(current_user, minimum_stage):
            # Get requirements for next stage
            next_stage = stage_service.get_next_stage(current_user.current_stage)
            if next_stage:
                requirements = stage_service.get_unlock_requirements(current_user, next_stage)
            else:
                requirements = []
            
            raise StageGuardError(
                current_stage=current_user.current_stage,
                required_stage=minimum_stage,
                requirements=requirements,
                detail=f"You must reach {minimum_stage.value} stage to access this feature"
            )
        
        return current_user
    
    return stage_checker


def require_exact_stage(exact_stage: UserStage):
    """
    Require user to be in an EXACT stage (not higher, not lower).
    Useful for stage-specific actions like "complete onboarding".
    """
    def stage_checker(
        current_user: User = Depends(get_current_user),
        db: Session = Depends(get_db)
    ):
        if current_user.current_stage != exact_stage:
            stage_service = StageTransitionService(db)
            requirements = stage_service.get_unlock_requirements(current_user, exact_stage)
            
            raise StageGuardError(
                current_stage=current_user.current_stage,
                required_stage=exact_stage,
                requirements=requirements,
                detail=f"This action is only available in {exact_stage.value} stage"
            )
        
        return current_user
    
    return stage_checker


def get_user_with_stage_info(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
) -> dict:
    """
    Dependency that returns user + stage information.
    Useful for routes that need to show stage-aware UI.
    """
    stage_service = StageTransitionService(db)
    next_stage = stage_service.get_next_stage(current_user.current_stage)
    
    requirements = []
    if next_stage:
        requirements = stage_service.get_unlock_requirements(current_user, next_stage)
    
    return {
        "user": current_user,
        "stage_info": stage_service.get_stage_info(current_user.current_stage),
        "next_stage": next_stage,
        "unlock_requirements": requirements,
        "can_progress": all(req.met for req in requirements) if requirements else False
    }
