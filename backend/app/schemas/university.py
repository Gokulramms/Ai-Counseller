from pydantic import BaseModel
from typing import Optional, Dict, List


class UniversityResponse(BaseModel):
    id: int
    name: str
    country: str
    program: str
    tuition_cost: float
    living_cost: float
    acceptance_rate: Optional[float]
    min_gpa: Optional[float]
    requirements: Dict[str, float]
    ranking: Optional[int]
    description: Optional[str]
    application_deadline: Optional[str]
    
    class Config:
        from_attributes = True


class UniversityFilter(BaseModel):
    countries: Optional[List[str]] = None
    max_tuition: Optional[float] = None
    programs: Optional[List[str]] = None
    min_acceptance_rate: Optional[float] = None


class ShortlistCreate(BaseModel):
    university_id: int
    risk_level: str  # "dream", "target", "safe"


class ShortlistResponse(BaseModel):
    id: int
    university_id: int
    risk_level: str
    university: UniversityResponse
    
    class Config:
        from_attributes = True
