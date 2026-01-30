# Stage management service
from sqlalchemy.orm import Session
from app.models.user import User, UserStage
from app.utils.guards import can_progress_to_stage


def update_user_stage(user: User, target_stage: UserStage, db: Session) -> bool:
    """
    Update user's current stage if conditions are met.
    Returns True if successful, False otherwise.
    """
    if can_progress_to_stage(user, target_stage, db):
        user.current_stage = target_stage
        db.commit()
        return True
    return False


def get_next_stage(current_stage: UserStage) -> UserStage:
    """Get the next stage in progression"""
    stage_progression = {
        UserStage.ONBOARDING_REQUIRED: UserStage.DASHBOARD_ACTIVE,
        UserStage.DASHBOARD_ACTIVE: UserStage.DISCOVERY_ENABLED,
        UserStage.DISCOVERY_ENABLED: UserStage.SHORTLIST_IN_PROGRESS,
        UserStage.SHORTLIST_IN_PROGRESS: UserStage.UNIVERSITY_LOCKED,
        UserStage.UNIVERSITY_LOCKED: UserStage.APPLICATION_PREP,
        UserStage.APPLICATION_PREP: UserStage.APPLICATION_PREP,  # Final stage
    }
    return stage_progression.get(current_stage, current_stage)
