from sqlalchemy import Column, Integer, String, Float, JSON, Text, Boolean
from sqlalchemy.orm import relationship
from app.core.database import Base


class University(Base):
    __tablename__ = "universities"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False, index=True)
    country = Column(String, nullable=False, index=True)
    city = Column(String, nullable=False)
    program_type = Column(String, nullable=False)
    
    # Visual
    image_url = Column(String)
    logo_url = Column(String)
    
    # Costs
    tuition_fee = Column(Float, nullable=False)
    living_cost = Column(Float, default=1000)
    
    # Admission info
    acceptance_rate = Column(Float, default=50)
    min_gpa = Column(Float, default=3.0)
    avg_admitted_gpa = Column(Float, nullable=True)  # Average GPA of admitted students
    requirements = Column(JSON)  # {"IELTS": 6.5, "GRE": 310, etc.}
    
    # Additional info
    ranking = Column(Integer)
    description = Column(Text)
    website = Column(String)
    application_deadline = Column(String)
    
    # Features
    scholarships_available = Column(Boolean, default=True)
    campus_size = Column(String)
    student_population = Column(Integer)
    
    # Competitiveness scoring (NEW)
    competitiveness_score = Column(Integer, nullable=True)  # 1-100, higher = more competitive
    dream_threshold_gpa = Column(Float, nullable=True)  # GPA above which it's considered Target
    safe_threshold_gpa = Column(Float, nullable=True)  # GPA above which it's considered Safe
    
    # Relationships
    shortlists = relationship("Shortlist", back_populates="university", cascade="all, delete-orphan")
    locked_by = relationship("LockedUniversity", back_populates="university", cascade="all, delete-orphan")
    todos = relationship("Todo", back_populates="university")
    applications = relationship("Application", back_populates="university", cascade="all, delete-orphan")
