"""
University Scoring Service - Dream/Target/Safe classification
"""
from typing import Dict, Tuple, Optional
from app.models.university import University
from app.models.profile import Profile


class UniversityScoringService:
    """
    Classify universities as Dream/Target/Safe based on user profile.
    Calculate acceptance chances and generate explanations.
    """
    
    def classify_university(
        self, 
        university: University, 
        profile: Profile
    ) -> Tuple[str, int, str]:
        """
        Classify university and calculate acceptance chance.
        Returns: (risk_level, acceptance_percent, explanation)
        """
        
        # Calculate GPA match
        gpa_match_score = self._calculate_gpa_match(university, profile)
        
        # Calculate budget fit
        budget_fit_score = self._calculate_budget_fit(university, profile)
        
        # Calculate overall acceptance chance
        acceptance_chance = self._calculate_acceptance_chance(
            university, profile, gpa_match_score, budget_fit_score
        )
        
        # Determine risk level
        if acceptance_chance >= 70:
            risk_level = "safe"
        elif acceptance_chance >= 40:
            risk_level = "target"
        else:
            risk_level = "dream"
        
        # Generate explanation
        explanation = self._generate_explanation(
            university, profile, risk_level, 
            gpa_match_score, budget_fit_score, acceptance_chance
        )
        
        return risk_level, acceptance_chance, explanation
    
    def _calculate_gpa_match(self, university: University, profile: Profile) -> int:
        """Calculate GPA match score (0-100)"""
        if not profile.gpa or not university.average_gpa:
            return 50  # Neutral if data missing
        
        gpa_diff = profile.gpa - university.average_gpa
        
        if gpa_diff >= 0.5:
            return 100  # Well above average
        elif gpa_diff >= 0.2:
            return 85
        elif gpa_diff >= -0.1:
            return 70  # Around average
        elif gpa_diff >= -0.3:
            return 50
        else:
            return 30  # Below average
    
    def _calculate_budget_fit(self, university: University, profile: Profile) -> int:
        """Calculate budget fit score (0-100)"""
        if not profile.tuition_budget or not university.tuition_fee:
            return 50
        
        if university.tuition_fee <= profile.tuition_budget * 0.8:
            return 100  # Well within budget
        elif university.tuition_fee <= profile.tuition_budget:
            return 80
        elif university.tuition_fee <= profile.tuition_budget * 1.2:
            return 50  # Slightly over budget
        else:
            return 20  # Significantly over budget
    
    def _calculate_acceptance_chance(
        self, 
        university: University, 
        profile: Profile,
        gpa_match_score: int,
        budget_fit_score: int
    ) -> int:
        """Calculate overall acceptance chance (0-100)"""
        
        # Base chance from acceptance rate
        base_chance = int(university.acceptance_rate) if university.acceptance_rate else 50
        
        # Adjust based on GPA match
        if gpa_match_score >= 85:
            chance = base_chance * 1.3
        elif gpa_match_score >= 70:
            chance = base_chance * 1.1
        elif gpa_match_score >= 50:
            chance = base_chance
        else:
            chance = base_chance * 0.6
        
        # Consider competitiveness
        if university.competitiveness_score:
            if university.competitiveness_score >= 90:
                chance *= 0.7
            elif university.competitiveness_score >= 75:
                chance *= 0.85
        
        return int(min(95, max(5, chance)))
    
    def _generate_explanation(
        self,
        university: University,
        profile: Profile,
        risk_level: str,
        gpa_match_score: int,
        budget_fit_score: int,
        acceptance_chance: int
    ) -> str:
        """Generate human-readable explanation"""
        
        explanation_parts = []
        
        # Overall classification
        if risk_level == "safe":
            explanation_parts.append(f"✅ **Safe Choice** ({acceptance_chance}% estimated chance)")
        elif risk_level == "target":
            explanation_parts.append(f"🎯 **Target School** ({acceptance_chance}% estimated chance)")
        else:
            explanation_parts.append(f"🌟 **Dream School** ({acceptance_chance}% estimated chance)")
        
        # GPA analysis
        if profile.gpa and university.average_gpa:
            diff = profile.gpa - university.average_gpa
            if diff >= 0.2:
                explanation_parts.append(f"Your GPA ({profile.gpa}) is above their average ({university.average_gpa})")
            elif diff >= -0.1:
                explanation_parts.append(f"Your GPA ({profile.gpa}) matches their average ({university.average_gpa})")
            else:
                explanation_parts.append(f"Your GPA ({profile.gpa}) is below their average ({university.average_gpa}), but still possible")
        
        # Budget analysis
        if profile.tuition_budget and university.tuition_fee:
            if university.tuition_fee <= profile.tuition_budget:
                explanation_parts.append(f"Within your budget (${int(university.tuition_fee):,} vs ${int(profile.tuition_budget):,})")
            else:
                over = university.tuition_fee - profile.tuition_budget
                explanation_parts.append(f"⚠️ Over budget by ${int(over):,} - consider scholarships")
        
        # Program fit
        if profile.programs_of_interest and university.program_type in profile.programs_of_interest:
            explanation_parts.append(f"Offers your target program: {university.program_type}")
        
        # Country fit
        if profile.preferred_countries and university.country in profile.preferred_countries:
            explanation_parts.append(f"Located in preferred country: {university.country}")
        
        return " • ".join(explanation_parts)
    
    def get_balanced_shortlist(
        self,
        universities: list[University],
        profile: Profile,
        target_count: int = 8
    ) -> Dict[str, list]:
        """
        Generate a balanced shortlist with Dream/Target/Safe mix.
        Recommended: 2 Dream, 4 Target, 2 Safe
        """
        
        classified = {
            "dream": [],
            "target": [],
            "safe": []
        }
        
        for uni in universities:
            risk_level, chance, explanation = self.classify_university(uni, profile)
            classified[risk_level].append({
                "university": uni,
                "acceptance_chance": chance,
                "explanation": explanation
            })
        
        # Sort each category by acceptance chance
        for category in classified:
            classified[category].sort(key=lambda x: x["acceptance_chance"], reverse=True)
        
        # Build balanced shortlist
        shortlist = {
            "dream": classified["dream"][:2],
            "target": classified["target"][:4],
            "safe": classified["safe"][:2]
        }
        
        return shortlist
