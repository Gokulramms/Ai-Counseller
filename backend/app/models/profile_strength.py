from sqlalchemy import Column, Integer, ForeignKey, DateTime, JSON, Float, String
from sqlalchemy.orm import relationship, Mapped, mapped_column
from sqlalchemy.sql import func
from datetime import datetime
from typing import Optional
from app.core.database import Base


class ProfileStrength(Base):
    """
    Cached calculation of user profile strength.
    Updated whenever profile changes.
    Used for dashboard display and AI context.
    """
    __tablename__ = "profile_strengths"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), unique=True, nullable=False, index=True)
    
    # Overall score (0-100)
    overall_score = Column(Integer, nullable=False, default=0)
    
    # Component scores (0-100 each)
    academic_score = Column(Integer, nullable=False, default=0)  # GPA, degree level, field
    exam_score = Column(Integer, nullable=False, default=0)  # IELTS, TOEFL, GRE, etc.
    budget_score = Column(Integer, nullable=False, default=0)  # Budget completeness
    experience_score = Column(Integer, nullable=False, default=0)  # Work experience, extracurriculars
    goal_clarity_score = Column(Integer, nullable=False, default=0)  # Career goals, program clarity
    
    # Profile completeness (percentage)
    completeness_percent = Column(Integer, nullable=False, default=0)  # 0-100
    
    # Detailed breakdown
    strengths = Column(JSON, nullable=True)  # ["High GPA (3.8)", "3 years work experience"]
    gaps = Column(JSON, nullable=True)  # ["No IELTS score", "Budget not specified"]
    recommendations = Column(JSON, nullable=True)  # ["Take IELTS by March", "Research scholarships"]
    
    # Calculation metadata
    calculation_version = Column(String, nullable=True)  # For tracking algorithm changes
    calculated_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships
    user = relationship("User", back_populates="profile_strength", uselist=False)
    
    def to_dict(self):
        """Convert to dictionary for API responses"""
        return {
            "overall_score": self.overall_score,
            "breakdown": {
                "academic": self.academic_score,
                "exams": self.exam_score,
                "budget": self.budget_score,
                "experience": self.experience_score,
                "goals": self.goal_clarity_score
            },
            "completeness": self.completeness_percent,
            "strengths": self.strengths or [],
            "gaps": self.gaps or [],
            "recommendations": self.recommendations or [],
            "last_updated": self.calculated_at.isoformat() if self.calculated_at else None
        }
    
    @property
    def grade(self) -> str:
        """Convert score to letter grade for UX"""
        if self.overall_score >= 90:
            return "A+"
        elif self.overall_score >= 80:
            return "A"
        elif self.overall_score >= 70:
            return "B"
        elif self.overall_score >= 60:
            return "C"
        else:
            return "D"
