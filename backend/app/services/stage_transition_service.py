"""
Stage Transition Service - STRICT enforcement layer
Handles all stage progression logic with validation and audit logging.
"""
from sqlalchemy.orm import Session
from typing import Optional, Dict, List
from datetime import datetime

from app.models.user import User, UserStage
from app.models.stage_transition import StageTransition, TriggerType
from app.models.profile import Profile


class StageUnlockRequirement:
    """Represents what's needed to unlock a stage"""
    def __init__(self, met: bool, description: str):
        self.met = met
        self.description = description


class StageTransitionService:
    """
    Central service for managing stage transitions.
    All stage changes MUST go through this service.
    """
    
    # Stage progression order
    STAGE_ORDER = [
        UserStage.ONBOARDING_REQUIRED,
        UserStage.DASHBOARD_ACTIVE,
        UserStage.DISCOVERY_ENABLED,
        UserStage.SHORTLIST_IN_PROGRESS,
        UserStage.UNIVERSITY_LOCKED,
        UserStage.APPLICATION_PREP,
    ]
    
    def __init__(self, db: Session):
        self.db = db
    
    def get_stage_level(self, stage: UserStage) -> int:
        """Get numeric level of a stage (0-indexed)"""
        try:
            return self.STAGE_ORDER.index(stage)
        except ValueError:
            return 0
    
    def can_access_stage(self, user: User, required_stage: UserStage) -> bool:
        """Check if user has reached the required stage"""
        user_level = self.get_stage_level(user.current_stage)
        required_level = self.get_stage_level(required_stage)
        return user_level >= required_level
    
    def get_unlock_requirements(self, user: User, target_stage: UserStage) -> List[StageUnlockRequirement]:
        """
        Get list of requirements to unlock a target stage.
        Each requirement has met=True/False and a description.
        """
        requirements = []
        
        if target_stage == UserStage.DASHBOARD_ACTIVE:
            # Must complete onboarding (profile exists and is reasonably filled)
            profile = self.db.query(Profile).filter(Profile.user_id == user.id).first()
            
            if not profile:
                requirements.append(StageUnlockRequirement(
                    met=False,
                    description="Complete your profile in the onboarding section"
                ))
            else:
                # Check profile completeness
                completeness = profile.calculate_completeness()
                if completeness < 50:
                    requirements.append(StageUnlockRequirement(
                        met=False,
                        description=f"Complete at least 50% of your profile (currently {completeness}%)"
                    ))
                else:
                    requirements.append(StageUnlockRequirement(
                        met=True,
                        description="Profile is complete"
                    ))
        
        elif target_stage == UserStage.DISCOVERY_ENABLED:
            # Must have visited dashboard / acknowledged AI insights
            # For prototype: just need to be in DASHBOARD_ACTIVE
            if user.current_stage == UserStage.DASHBOARD_ACTIVE:
                requirements.append(StageUnlockRequirement(
                    met=True,
                    description="Dashboard is active"
                ))
            else:
                requirements.append(StageUnlockRequirement(
                    met=False,
                    description="Complete onboarding first"
                ))
        
        elif target_stage == UserStage.SHORTLIST_IN_PROGRESS:
            # Auto-progresses when user views universities
            # No hard blocker
            requirements.append(StageUnlockRequirement(
                met=True,
                description="Viewing universities"
            ))
        
        elif target_stage == UserStage.UNIVERSITY_LOCKED:
            # Must have at least 1 locked university
            locked_count = len(user.locked_universities)
            if locked_count > 0:
                requirements.append(StageUnlockRequirement(
                    met=True,
                    description=f"You have locked {locked_count} universit{'y' if locked_count == 1 else 'ies'}"
                ))
            else:
                requirements.append(StageUnlockRequirement(
                    met=False,
                    description="Lock at least 1 university to proceed"
                ))
        
        elif target_stage == UserStage.APPLICATION_PREP:
            # Must have locked universities
            locked_count = len(user.locked_universities)
            if locked_count == 0:
                requirements.append(StageUnlockRequirement(
                    met=False,
                    description="Lock universities before starting application prep"
                ))
            else:
                requirements.append(StageUnlockRequirement(
                    met=True,
                    description=f"Ready to prepare applications for {locked_count} universit{'y' if locked_count == 1 else 'ies'}"
                ))
        
        return requirements
    
    def can_progress_to_stage(self, user: User, target_stage: UserStage) -> bool:
        """Check if all requirements are met to progress to target stage"""
        requirements = self.get_unlock_requirements(user, target_stage)
        return all(req.met for req in requirements)
    
    def transition_to_stage(
        self,
        user: User,
        target_stage: UserStage,
        triggered_by: TriggerType = TriggerType.USER,
        notes: Optional[str] = None,
        metadata: Optional[Dict] = None
    ) -> tuple[bool, Optional[str]]:
        """
        Attempt to transition user to a new stage.
        Returns (success, error_message)
        """
        # Validate progression is sequential
        current_level = self.get_stage_level(user.current_stage)
        target_level = self.get_stage_level(target_stage)
        
        # Allow staying in same stage
        if current_level == target_level:
            return True, None
        
        # Don't allow skipping stages
        if target_level > current_level + 1:
            return False, f"Cannot skip stages. Complete {self.STAGE_ORDER[current_level + 1].value} first."
        
        # Don't allow going backwards (unless system override)
        if target_level < current_level and triggered_by != TriggerType.SYSTEM:
            return False, "Cannot go backwards in stages"
        
        # Check unlock requirements
        if not self.can_progress_to_stage(user, target_stage):
            requirements = self.get_unlock_requirements(user, target_stage)
            unmet = [req.description for req in requirements if not req.met]
            return False, f"Requirements not met: {'; '.join(unmet)}"
        
        # Record the transition
        transition = StageTransition(
            user_id=user.id,
            from_stage=user.current_stage,
            to_stage=target_stage,
            triggered_by=triggered_by,
            notes=notes,
            transition_metadata=metadata or {}
        )
        self.db.add(transition)
        
        # Update user's current stage
        old_stage = user.current_stage
        user.current_stage = target_stage
        
        # Special handling for specific stages
        if target_stage == UserStage.DASHBOARD_ACTIVE and not user.onboarding_completed_at:
            user.onboarding_completed_at = datetime.utcnow()
        
        self.db.commit()
        
        return True, None
    
    def get_next_stage(self, current_stage: UserStage) -> Optional[UserStage]:
        """Get the next stage in progression"""
        try:
            current_index = self.STAGE_ORDER.index(current_stage)
            if current_index < len(self.STAGE_ORDER) - 1:
                return self.STAGE_ORDER[current_index + 1]
            return None  # Already at final stage
        except ValueError:
            return None
    
    def get_stage_info(self, stage: UserStage) -> Dict:
        """Get human-readable info about a stage"""
        stage_info = {
            UserStage.ONBOARDING_REQUIRED: {
                "title": "Onboarding Required",
                "description": "Complete your profile to get started",
                "icon": "🚀"
            },
            UserStage.DASHBOARD_ACTIVE: {
                "title": "Dashboard Active",
                "description": "View your profile insights and AI recommendations",
                "icon": "📊"
            },
            UserStage.DISCOVERY_ENABLED: {
                "title": "Discovery Enabled",
                "description": "Browse and explore universities",
                "icon": "🔍"
            },
            UserStage.SHORTLIST_IN_PROGRESS: {
                "title": "Shortlist in Progress",
                "description": "Build your university shortlist",
                "icon": "⭐"
            },
            UserStage.UNIVERSITY_LOCKED: {
                "title": "Universities Locked",
                "description": "Committed to universities - ready to apply",
                "icon": "🔒"
            },
            UserStage.APPLICATION_PREP: {
                "title": "Application Preparation",
                "description": "Follow your personalized application checklist",
                "icon": "✅"
            },
        }
        return stage_info.get(stage, {"title": stage.value, "description": "", "icon": "📍"})


def get_stage_service(db: Session) -> StageTransitionService:
    """Factory function to get stage service instance"""
    return StageTransitionService(db)
