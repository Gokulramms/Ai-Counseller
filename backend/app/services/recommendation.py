# University recommendation service
from sqlalchemy.orm import Session
from app.models.university import University
from app.models.profile import Profile
from app.models.shortlist import RiskLevel
from typing import List, Dict


def calculate_risk_level(profile: Profile, university: University) -> RiskLevel:
    """
    Calculate risk level (Dream/Target/Safe) based on profile and university.
    This is a simplified algorithm for the prototype.
    """
    # Budget check
    if university.tuition_cost > profile.tuition_budget * 1.2:
        return RiskLevel.DREAM  # Stretch financially
    
    # GPA check
    if profile.gpa and university.min_gpa:
        gpa_diff = profile.gpa - university.min_gpa
        
        if gpa_diff >= 0.5:
            return RiskLevel.SAFE  # Well above minimum
        elif gpa_diff >= 0:
            return RiskLevel.TARGET  # Meets requirement
        else:
            return RiskLevel.DREAM  # Below minimum (reach)
    
    # Acceptance rate check
    if university.acceptance_rate:
        if university.acceptance_rate < 20:
            return RiskLevel.DREAM
        elif university.acceptance_rate < 50:
            return RiskLevel.TARGET
        else:
            return RiskLevel.SAFE
    
    # Default to target if we can't determine
    return RiskLevel.TARGET


def filter_universities(
    db: Session,
    countries: List[str] = None,
    max_tuition: float = None,
    programs: List[str] = None
) -> List[University]:
    """Filter universities based on criteria"""
    query = db.query(University)
    
    if countries:
        query = query.filter(University.country.in_(countries))
    
    if max_tuition:
        query = query.filter(University.tuition_cost <= max_tuition)
    
    if programs:
        query = query.filter(University.program.in_(programs))
    
    return query.all()
