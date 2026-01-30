from pydantic import BaseModel
from typing import Optional, List, Dict


class ProfileCreate(BaseModel):
    degree: str
    gpa: Optional[float] = None
    field_of_study: str
    preferred_countries: List[str]
    programs: List[str]
    career_goals: Optional[str] = None
    tuition_budget: float
    living_budget: float
    exam_scores: Optional[Dict[str, float]] = {}
    exam_dates: Optional[Dict[str, str]] = {}
    work_experience_years: Optional[float] = 0
    extracurriculars: Optional[str] = None


class ProfileUpdate(BaseModel):
    degree: Optional[str] = None
    gpa: Optional[float] = None
    field_of_study: Optional[str] = None
    preferred_countries: Optional[List[str]] = None
    programs: Optional[List[str]] = None
    career_goals: Optional[str] = None
    tuition_budget: Optional[float] = None
    living_budget: Optional[float] = None
    exam_scores: Optional[Dict[str, float]] = None
    exam_dates: Optional[Dict[str, str]] = None
    work_experience_years: Optional[float] = None
    extracurriculars: Optional[str] = None


class ProfileResponse(BaseModel):
    id: int
    user_id: int
    degree: str
    gpa: Optional[float]
    field_of_study: str
    preferred_countries: List[str]
    programs: List[str]
    career_goals: Optional[str]
    tuition_budget: float
    living_budget: float
    exam_scores: Dict[str, float]
    exam_dates: Dict[str, str]
    work_experience_years: float
    extracurriculars: Optional[str]
    
    class Config:
        from_attributes = True
