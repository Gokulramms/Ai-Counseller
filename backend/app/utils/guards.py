from fastapi import HTTPException, status
from app.models.user import User, UserStage


def require_stage(user: User, required_stage: UserStage, allow_higher: bool = True):
    """
    Check if user has reached the required stage.
    
    Args:
        user: The current user
        required_stage: The minimum required stage
        allow_higher: If True, allow users in higher stages to access
    
    Raises:
        HTTPException: If user hasn't reached the required stage
    """
    stage_order = {
        UserStage.ONBOARDING_REQUIRED: 0,
        UserStage.DASHBOARD_ACTIVE: 1,
        UserStage.DISCOVERY_ENABLED: 2,
        UserStage.SHORTLIST_IN_PROGRESS: 3,
        UserStage.UNIVERSITY_LOCKED: 4,
        UserStage.APPLICATION_PREP: 5,
    }
    
    user_stage_level = stage_order.get(user.current_stage, 0)
    required_stage_level = stage_order.get(required_stage, 0)
    
    if allow_higher:
        if user_stage_level < required_stage_level:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=f"You must complete {required_stage.value} stage first"
            )
    else:
        if user_stage_level != required_stage_level:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=f"This action is only available in {required_stage.value} stage"
            )


def can_progress_to_stage(user: User, target_stage: UserStage, db) -> bool:
    """
    Check if user can progress to the target stage.
    Returns True if conditions are met, False otherwise.
    """
    if target_stage == UserStage.DASHBOARD_ACTIVE:
        # Must have completed profile
        return user.profile is not None
    
    elif target_stage == UserStage.DISCOVERY_ENABLED:
        # Must have interacted with counsellor (can be lenient for prototype)
        return user.current_stage in [UserStage.DASHBOARD_ACTIVE, UserStage.DISCOVERY_ENABLED, UserStage.SHORTLIST_IN_PROGRESS, UserStage.UNIVERSITY_LOCKED, UserStage.APPLICATION_PREP]
    
    elif target_stage == UserStage.SHORTLIST_IN_PROGRESS:
        # Must have shortlisted at least one university
        return len(user.shortlists) > 0
    
    elif target_stage == UserStage.APPLICATION_PREP:
        # Must have locked at least one university
        return len(user.locked_universities) > 0
    
    return False
