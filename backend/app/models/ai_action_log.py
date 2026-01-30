from sqlalchemy import Column, Integer, String, ForeignKey, DateTime, Boolean, Text, JSON
from sqlalchemy.orm import relationship, Mapped, mapped_column
from sqlalchemy.sql import func
from datetime import datetime
from typing import Optional
import enum
from app.core.database import Base


class AIActionType(str, enum.Enum):
    """Types of actions the AI can perform"""
    SHORTLIST_UNIVERSITY = "shortlist_university"
    REMOVE_SHORTLIST = "remove_shortlist"
    LOCK_UNIVERSITY = "lock_university"
    UNLOCK_UNIVERSITY = "unlock_university"
    CREATE_TASK = "create_task"
    UPDATE_TASK = "update_task"
    PROVIDE_INSIGHT = "provide_insight"
    RECOMMEND_UNIVERSITIES = "recommend_universities"
    ANALYZE_PROFILE = "analyze_profile"


class AIActionLog(Base):
    """
    Audit trail for all AI actions.
    Critical for transparency and debugging.
    Every action the AI takes must be logged here.
    """
    __tablename__ = "ai_action_logs"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    
    # Action details
    action_type: Mapped[AIActionType] = mapped_column(String(50), nullable=False, index=True)
    action_data = Column(JSON, nullable=True)  # Stores action parameters (e.g., university_id, risk_level)
    
    # AI reasoning (critical for explainability)
    reasoning = Column(Text, nullable=True)
    confidence_score = Column(Integer, nullable=True)  # 0-100
    
    # Metadata
    model_used = Column(String(50), nullable=True)  # e.g., "gemini-2.0-flash", "claude-sonnet-4"
    prompt_tokens = Column(Integer, nullable=True)
    completion_tokens = Column(Integer, nullable=True)
    
    # Execution results
    success = Column(Boolean, default=True, nullable=False)
    error_message = Column(Text, nullable=True)
    
    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now(), index=True)
    
    # Relationships
    user = relationship("User", back_populates="ai_action_logs")
    
    def to_dict(self):
        """Convert to dictionary for API responses"""
        return {
            "id": self.id,
            "action_type": self.action_type.value if self.action_type else None,
            "action_data": self.action_data,
            "reasoning": self.reasoning,
            "confidence_score": self.confidence_score,
            "model_used": self.model_used,
            "success": self.success,
            "error_message": self.error_message,
            "created_at": self.created_at.isoformat() if self.created_at else None
        }
