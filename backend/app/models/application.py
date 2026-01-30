from sqlalchemy import Column, Integer, String, DateTime, Enum as SQLEnum, Boolean, Text, ForeignKey, JSON
from sqlalchemy.orm import relationship, Mapped, mapped_column
from sqlalchemy.sql import func
from datetime import datetime
from typing import Optional
import enum
from app.core.database import Base


class ApplicationStatus(str, enum.Enum):
    """Application status tracking"""
    DRAFT = "draft"  # User is still filling out the application
    PENDING = "pending"  # Submitted, waiting for admin review
    UNDER_REVIEW = "under_review"  # Admin is reviewing
    APPROVED = "approved"  # Application approved
    REJECTED = "rejected"  # Application rejected


class Application(Base):
    """
    University application model.
    Tracks user applications to universities with admin approval workflow.
    """
    __tablename__ = "applications"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    university_id = Column(Integer, ForeignKey("universities.id", ondelete="CASCADE"), nullable=False, index=True)
    status: Mapped[ApplicationStatus] = mapped_column(SQLEnum(ApplicationStatus), default=ApplicationStatus.DRAFT, nullable=False, index=True)
    
    # Application Details
    intended_major: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    start_term: Mapped[Optional[str]] = mapped_column(String(50), nullable=True)  # e.g., "Fall 2024"
    funding_required: Mapped[bool] = mapped_column(Boolean, default=False)
    additional_info: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    
    # Documents (stored as JSON with URLs)
    documents: Mapped[Optional[dict]] = mapped_column(JSON, nullable=True)
    # Example: {"transcript": "url", "sop": "url", "lor": "url"}
    
    # Admin Review Fields
    admin_notes: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    rejection_reason: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    reviewed_by: Mapped[Optional[int]] = mapped_column(Integer, ForeignKey("users.id"), nullable=True)
    reviewed_at: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True), nullable=True)
    
    # Timestamps
    submitted_at: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True), nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships
    user = relationship("User", foreign_keys=[user_id], back_populates="applications")
    university = relationship("University", back_populates="applications")
    reviewer = relationship("User", foreign_keys=[reviewed_by])
