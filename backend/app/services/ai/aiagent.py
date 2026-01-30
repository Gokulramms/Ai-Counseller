"""
AI Counsellor Agent - Main orchestration layer
Combines Gemini adapter + Action executor
"""
from sqlalchemy.orm import Session
from typing import Dict, List, Any, Optional

from app.models.user import User
from app.models.profile import Profile
from app.models.university import University
from app.models.shortlist import Shortlist
from app.services.ai.gemini_adapter import GeminiAdapter
from app.services.ai.action_executor import AIActionExecutor


class AICounsellorAgent:
    """
    Main AI agent that combines reasoning (Gemini) and execution.
    This is the ONLY interface for AI interactions.
    """
    
    def __init__(self, db: Session, user: User, context: Dict = None):
        self.db = db
        self.user = user
        self.context = context or {}
        self.ai_adapter = GeminiAdapter()
        self.action_executor = AIActionExecutor(db, user)
    
    def _get_user_context(self) -> Dict:
        """Build user context from database"""
        profile = self.db.query(Profile).filter(Profile.user_id == self.user.id).first()
        
        if not profile:
            return {}
        
        return {
            "degree": profile.degree,
            "gpa": profile.gpa,
            "field_of_study": profile.field_of_study,
            "preferred_countries": profile.preferred_countries or [],
            "programs_of_interest": profile.programs_of_interest or [],
            "career_goals": profile.career_goals,
            "tuition_budget": profile.tuition_budget,
            "exam_scores": profile.exam_scores or {},
            "work_experience": profile.work_experience,
            "extracurriculars": profile.extracurriculars
        }
    
    def _get_shortlisted_universities(self) -> List[Dict]:
        """Get user's shortlisted universities"""
        shortlists = self.db.query(Shortlist).filter(
            Shortlist.user_id == self.user.id
        ).all()
        
        return [
            {
                "id": s.university.id,
                "name": s.university.name,
                "risk_level": s.risk_level.value
            }
            for s in shortlists
        ]
    
    def process_message(
        self,
        user_message: str,
        conversation_history: Optional[List[Dict]] = None
    ) -> Dict[str, Any]:
        """
        Main entry point for AI interactions.
        Returns: {
            "ai_response": str,
            "actions_taken": List[Dict],
            "reasoning": str,
            "function_calls_made": int
        }
        """
        
        # Build context from provided context or fetch from DB
        if self.context and 'profile' in self.context:
            profile_context = self.context['profile']
        else:
            profile_context = self._get_user_context()
        
        shortlisted = self._get_shortlisted_universities()
        
        # Build rich context string for AI
        context_str = self.ai_adapter.build_context(
            user_profile=profile_context,
            current_stage=self.context.get('current_stage', self.user.current_stage.value),
            shortlisted_universities=shortlisted
        )
        
        # Get AI decision with function calling
        ai_decision = self.ai_adapter.get_ai_decision(
            user_message=user_message,
            context=context_str,
            conversation_history=conversation_history
        )
        
        # Execute function calls
        actions_taken = []
        for fc in ai_decision.get("function_calls", []):
            function_name = fc["name"]
            arguments = fc["arguments"]
            
            try:
                # Execute corresponding action
                if function_name == "shortlist_university":
                    result = self.action_executor.shortlist_university(**arguments)
                    actions_taken.append({
                        "action": "Shortlisted University",
                        "details": f"{arguments.get('university_name', 'University')} as {arguments.get('risk_level', 'target')}"
                    })
                
                elif function_name == "create_todo":
                    result = self.action_executor.create_todo(**arguments)
                    actions_taken.append({
                        "action": "Created Task",
                        "details": arguments.get('title', 'New task')
                    })
                
                elif function_name == "lock_university":
                    result = self.action_executor.lock_university(**arguments)
                    actions_taken.append({
                        "action": "Locked University",
                        "details": arguments.get('university_name', 'University')
                    })
                
                elif function_name == "provide_insight":
                    result = self.action_executor.provide_insight(**arguments)
                    actions_taken.append({
                        "action": "Profile Insight",
                        "details": arguments.get('insight_type', 'General insight')
                    })
            except Exception as e:
                print(f"Error executing {function_name}: {e}")
                actions_taken.append({
                    "action": f"Error in {function_name}",
                    "details": str(e)
                })
        
        return {
            "ai_response": ai_decision["text_response"],
            "actions_taken": actions_taken,
            "reasoning": ai_decision["reasoning"],
            "function_calls_made": len(ai_decision.get("function_calls", []))
        }
    
    def analyze_profile(self) -> str:
        """Analyze user's profile and provide insights"""
        profile_context = self._get_user_context()
        
        prompt = f"""
Analyze this student's profile for study abroad applications:

{profile_context}

Provide:
1. Key strengths
2. Potential gaps
3. Recommended next steps

Be specific and actionable.
"""
        
        return self.ai_adapter.simple_generation(prompt)
    
    def recommend_universities(self, limit: int = 10) -> List[Dict]:
        """Get university recommendations based on profile"""
        profile = self.db.query(Profile).filter(Profile.user_id == self.user.id).first()
        
        if not profile:
            return []
        
        # Query universities matching profile criteria
        query = self.db.query(University)
        
        # Filter by preferred countries
        if profile.preferred_countries:
            query = query.filter(University.country.in_(profile.preferred_countries))
        
        # Filter by budget
        if profile.tuition_budget:
            query = query.filter(University.tuition_fee <= profile.tuition_budget)
        
        universities = query.limit(limit * 2).all()  # Get more for filtering
        
        # Score and rank
        recommendations = []
        for uni in universities:
            # Calculate fit score
            score = self._calculate_fit_score(uni, profile)
            recommendations.append({
                "university": uni.to_dict(),
                "fit_score": score,
                "risk_level": self._classify_risk(uni, profile)
            })
        
        # Sort by fit score
        recommendations.sort(key=lambda x: x["fit_score"], reverse=True)
        
        return recommendations[:limit]
    
    def _calculate_fit_score(self, uni: University, profile: Profile) -> float:
        """Calculate how well a university fits the profile (0-100)"""
        score = 50.0  # Base score
        
        # GPA match
        if profile.gpa and uni.average_gpa:
            gpa_diff = abs(profile.gpa - uni.average_gpa)
            score += max(0, 20 - (gpa_diff * 10))
        
        # Budget match
        if profile.tuition_budget and uni.tuition_fee:
            if uni.tuition_fee <= profile.tuition_budget:
                score += 20
            else:
                over_budget = (uni.tuition_fee - profile.tuition_budget) / profile.tuition_budget
                score -= min(20, over_budget * 30)
        
        # Country preference
        if profile.preferred_countries and uni.country in profile.preferred_countries:
            score += 10
        
        return max(0, min(100, score))
    
    def _classify_risk(self, uni: University, profile: Profile) -> str:
        """Classify university as dream/target/safe"""
        if not profile.gpa or not uni.average_gpa:
            return "target"
        
        if profile.gpa < uni.average_gpa - 0.3:
            return "dream"
        elif profile.gpa > uni.average_gpa + 0.3:
            return "safe"
        else:
            return "target"
