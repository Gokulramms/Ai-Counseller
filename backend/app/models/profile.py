from sqlalchemy import Column, Integer, String, Float, JSON, ForeignKey, Text, DateTime
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.core.database import Base


class Profile(Base):
    __tablename__ = "profiles"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), unique=True, nullable=False)
    
    # Academic background
    degree = Column(String, nullable=False)  # Bachelor's, Master's, PhD
    gpa = Column(Float)
    field_of_study = Column(String, nullable=False)
    
    # Study goals
    preferred_countries = Column(JSON)  # List of countries
    programs = Column(JSON)  # List of programs interested in
    career_goals = Column(Text)
    
    # Budget
    tuition_budget = Column(Float)  # Maximum tuition willing to pay
    living_budget = Column(Float)  # Monthly living expenses budget
    
    # Exam readiness
    exam_scores = Column(JSON)  # {"IELTS": 7.5, "GRE": 320, etc.}
    exam_dates = Column(JSON)  # {"TOEFL": "2024-03-15", etc.}
    
    # Additional info
    work_experience_years = Column(Float, default=0)
    extracurriculars = Column(Text)
    
    # Profile quality tracking
    completeness_percent = Column(Integer, default=0)  # 0-100, calculated on each update
    last_updated = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationship
    user = relationship("User", back_populates="profile")
    
    def calculate_completeness(self) -> int:
        """
        Calculate profile completeness percentage.
        Each field contributes to overall score.
        """
        score = 0
        total_fields = 10
        
        if self.degree: score += 10
        if self.gpa: score += 10
        if self.field_of_study: score += 10
        if self.preferred_countries: score += 10
        if self.programs: score += 10
        if self.career_goals: score += 10
        if self.tuition_budget: score += 10
        if self.living_budget: score += 10
        if self.exam_scores: score += 10
        if self.work_experience_years > 0: score += 10
        
        return score
