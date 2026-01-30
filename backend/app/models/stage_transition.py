from sqlalchemy import Column, Integer, String, ForeignKey, DateTime, JSON, Enum as SQLEnum
from sqlalchemy.orm import relationship, Mapped, mapped_column
from sqlalchemy.sql import func
from datetime import datetime
import enum
from app.core.database import Base
from app.models.user import UserStage


class TriggerType(str, enum.Enum):
    """Who/what triggered the stage transition"""
    USER = "user"  # User manually requested progression
    AI = "ai"  # AI agent moved user to next stage
    SYSTEM = "system"  # Automatic system progression
    ADMIN = "admin"  # Admin override


class StageTransition(Base):
    """
    Audit trail for stage progression.
    Tracks every time a user moves between stages.
    Critical for understanding user journey and debugging locks.
    """
    __tablename__ = "stage_transitions"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    
    # Stage change
    from_stage: Mapped[UserStage] = mapped_column(SQLEnum(UserStage), nullable=True)  # Null for first stage
    to_stage: Mapped[UserStage] = mapped_column(SQLEnum(UserStage), nullable=False, index=True)
    
    # Who triggered it
    triggered_by: Mapped[TriggerType] = mapped_column(SQLEnum(TriggerType), nullable=False)
    
    # Additional context
    transition_metadata = Column(JSON, nullable=True)  # e.g., {"reason": "completed onboarding", "unlock_requirements_met": true}
    notes = Column(String, nullable=True)
    
    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now(), index=True)
    
    # Relationships
    user = relationship("User", back_populates="stage_transitions")
    
    def to_dict(self):
        """Convert to dictionary for API responses"""
        return {
            "id": self.id,
            "user_id": self.user_id,
            "from_stage": self.from_stage.value if self.from_stage else None,
            "to_stage": self.to_stage.value,
            "triggered_by": self.triggered_by.value,
            "metadata": self.transition_metadata,  # Return as 'metadata' for API compatibility
            "notes": self.notes,
            "created_at": self.created_at.isoformat() if self.created_at else None
        }
