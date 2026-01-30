"""
Profile Scoring Service - Calculate profile strength scores
"""
from typing import Dict
from app.models.profile import Profile
from app.models.profile_strength import ProfileStrength
from sqlalchemy.orm import Session


class ProfileScoringService:
    """
    Calculate profile strength scores for gamification and insights.
    Scores are cached in ProfileStrength model.
    """
    
    CALCULATION_VERSION = "1.0"
    
    def __init__(self, db: Session):
        self.db = db
    
    def calculate_scores(self, profile: Profile) -> Dict[str, any]:
        """
        Calculate all profile scores.
        Returns dict with component scores and overall score.
        """
        
        # Academic Score (0-100)
        academic_score = self._calculate_academic_score(profile)
        
        # Exam Score (0-100)
        exam_score = self._calculate_exam_score(profile)
        
        # Budget Score (0-100)
        budget_score = self._calculate_budget_score(profile)
        
        # Experience Score (0-100)
        experience_score = self._calculate_experience_score(profile)
        
        # Goal Clarity Score (0-100)
        goal_clarity_score = self._calculate_goal_clarity_score(profile)
        
        # Completeness (0-100)
        completeness = profile.calculate_completeness()
        
        # Overall score (weighted average)
        overall_score = int(
            academic_score * 0.30 +
            exam_score * 0.25 +
            budget_score * 0.15 +
            experience_score * 0.15 +
            goal_clarity_score * 0.15
        )
        
        # Generate insights
        strengths, gaps, recommendations = self._generate_insights(
            profile, academic_score, exam_score, budget_score, 
            experience_score, goal_clarity_score
        )
        
        return {
            "overall_score": overall_score,
            "academic_score": academic_score,
            "exam_score": exam_score,
            "budget_score": budget_score,
            "experience_score": experience_score,
            "goal_clarity_score": goal_clarity_score,
            "completeness_percent": completeness,
            "strengths": strengths,
            "gaps": gaps,
            "recommendations": recommendations
        }
    
    def update_profile_strength(self, profile: Profile) -> ProfileStrength:
        """Calculate and save/update ProfileStrength for a user"""
        scores = self.calculate_scores(profile)
        
        # Check if strength record exists
        strength = self.db.query(ProfileStrength).filter(
            ProfileStrength.user_id == profile.user_id
        ).first()
        
        if not strength:
            strength = ProfileStrength(user_id=profile.user_id)
            self.db.add(strength)
        
        # Update all fields
        strength.overall_score = scores["overall_score"]
        strength.academic_score = scores["academic_score"]
        strength.exam_score = scores["exam_score"]
        strength.budget_score = scores["budget_score"]
        strength.experience_score = scores["experience_score"]
        strength.goal_clarity_score = scores["goal_clarity_score"]
        strength.completeness_percent = scores["completeness_percent"]
        strength.strengths = scores["strengths"]
        strength.gaps = scores["gaps"]
        strength.recommendations = scores["recommendations"]
        strength.calculation_version = self.CALCULATION_VERSION
        
        self.db.commit()
        self.db.refresh(strength)
        
        return strength
    
    def _calculate_academic_score(self, profile: Profile) -> int:
        """Score academic background (0-100)"""
        score = 0
        
        if profile.degree:
            score += 20
        if profile.field_of_study:
            score += 20
        if profile.gpa:
            # GPA scoring: 4.0 = 60 points, scale proportionally
            score += int(min(60, (profile.gpa / 4.0) * 60))
        
        return min(100, score)
    
    def _calculate_exam_score(self, profile: Profile) -> int:
        """Score exam readiness (0-100)"""
        score = 0
        
        exam_scores = profile.exam_scores or {}
        
        # Check for standard exams
        if "GRE" in exam_scores or "GMAT" in exam_scores:
            score += 40
        if "TOEFL" in exam_scores or "IELTS" in exam_scores:
            score += 40
        
        # Check for planned exams
        exam_dates = profile.exam_dates or {}
        if "GRE" in exam_dates or "GMAT" in exam_dates:
            score += 10
        if "TOEFL" in exam_dates or "IELTS" in exam_dates:
            score += 10
        
        return min(100, score)
    
    def _calculate_budget_score(self, profile: Profile) -> int:
        """Score budget clarity (0-100)"""
        score = 0
        
        if profile.tuition_budget and profile.tuition_budget > 0:
            score += 50
            # Bonus for reasonable budget
            if profile.tuition_budget >= 20000:
                score += 25
        
        if profile.living_budget and profile.living_budget > 0:
            score += 25
        
        return min(100, score)
    
    def _calculate_experience_score(self, profile: Profile) -> int:
        """Score work experience and extracurriculars (0-100)"""
        score = 0
        
        if profile.work_experience and len(profile.work_experience) > 50:
            score += 50
        elif profile.work_experience and len(profile.work_experience) > 20:
            score += 30
        
        if profile.extracurriculars and len(profile.extracurriculars) > 50:
            score += 50
        elif profile.extracurriculars and len(profile.extracurriculars) > 20:
            score += 30
        
        return min(100, score)
    
    def _calculate_goal_clarity_score(self, profile: Profile) -> int:
        """Score goal clarity (0-100)"""
        score = 0
        
        if profile.preferred_countries and len(profile.preferred_countries) > 0:
            score += 25
        if profile.programs_of_interest and len(profile.programs_of_interest) > 0:
            score += 25
        if profile.career_goals and len(profile.career_goals) > 50:
            score += 50
        elif profile.career_goals and len(profile.career_goals) > 20:
            score += 30
        
        return min(100, score)
    
    def _generate_insights(
        self, profile: Profile,
        academic_score, exam_score, budget_score, 
        experience_score, goal_clarity_score
    ) -> tuple:
        """Generate strengths, gaps, and recommendations"""
        
        strengths = []
        gaps = []
        recommendations = []
        
        # Academic insights
        if academic_score >= 80:
            strengths.append("Strong academic background")
        elif academic_score < 50:
            gaps.append("Academic profile needs strengthening")
            recommendations.append("Consider online courses or certifications to boost GPA equivalency")
        
        # Exam insights
        if exam_score >= 80:
            strengths.append("Excellent exam readiness")
        elif exam_score < 40:
            gaps.append("Missing standardized test scores")
            recommendations.append("Schedule GRE/GMAT and TOEFL/IELTS immediately")
        
        # Budget insights
        if budget_score >= 75:
            strengths.append("Clear financial planning")
        else:
            gaps.append("Budget clarity needed")
            recommendations.append("Research university costs and plan funding sources")
        
        # Experience insights
        if experience_score >= 70:
            strengths.append("Rich professional and extracurricular experience")
        else:
            gaps.append("Limited documented experience")
            recommendations.append("Detail your work experience and extracurricular activities")
        
        # Goal insights
        if goal_clarity_score >= 75:
            strengths.append("Clear career goals")
        else:
            gaps.append("Career goals need clarification")
            recommendations.append("Define specific career objectives and target programs")
        
        return strengths, gaps, recommendations
