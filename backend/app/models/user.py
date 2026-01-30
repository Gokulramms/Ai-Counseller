from sqlalchemy import Column, Integer, String, DateTime, Enum as SQLEnum, Boolean
from sqlalchemy.orm import relationship, Mapped, mapped_column
from sqlalchemy.sql import func
from datetime import datetime
from typing import Optional
import enum
from app.core.database import Base


class UserStage(str, enum.Enum):
    """
    User progression stages - STRICT enforcement required.
    Each stage unlocks specific features and requires conditions to progress.
    """
    ONBOARDING_REQUIRED = "onboarding_required"  # Initial state, must complete profile
    DASHBOARD_ACTIVE = "dashboard_active"  # Profile complete, can view insights
    DISCOVERY_ENABLED = "discovery_enabled"  # Can browse universities
    SHORTLIST_IN_PROGRESS = "shortlist_in_progress"  # Can shortlist universities
    UNIVERSITY_LOCKED = "university_locked"  # Has locked universities, can't change
    APPLICATION_PREP = "application_prep"  # Final stage, following todos


class PremiumTier(str, enum.Enum):
    FREE = "free"
    PRO = "pro"
    ENTERPRISE = "enterprise"


class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    email: Mapped[str] = mapped_column(String, unique=True, index=True)
    hashed_password: Mapped[str] = mapped_column(String)
    email_verified: Mapped[bool] = mapped_column(Boolean, default=False)
    is_admin: Mapped[bool] = mapped_column(Boolean, default=False, index=True)  # Admin role flag
    google_id: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    current_stage: Mapped[UserStage] = mapped_column(SQLEnum(UserStage), default=UserStage.ONBOARDING_REQUIRED, nullable=False, index=True)
    
    # New fields for enhanced tracking
    onboarding_completed_at: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True), nullable=True)
    premium_tier: Mapped[PremiumTier] = mapped_column(SQLEnum(PremiumTier), default=PremiumTier.FREE, nullable=False)
    
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships
    profile = relationship("Profile", back_populates="user", uselist=False, cascade="all, delete-orphan")
    shortlists = relationship("Shortlist", back_populates="user", cascade="all, delete-orphan")
    locked_universities = relationship("LockedUniversity", back_populates="user", cascade="all, delete-orphan")
    todos = relationship("Todo", back_populates="user", cascade="all, delete-orphan")
    applications = relationship("Application", foreign_keys="Application.user_id", back_populates="user", cascade="all, delete-orphan")
    
    # New relationships
    ai_action_logs = relationship("AIActionLog", back_populates="user", cascade="all, delete-orphan")
    stage_transitions = relationship("StageTransition", back_populates="user", cascade="all, delete-orphan")
    profile_strength = relationship("ProfileStrength", back_populates="user", uselist=False, cascade="all, delete-orphan")
