from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import List, Optional, Dict
from app.core.database import get_db
from app.models.user import User, UserStage
from app.models.profile import Profile
from app.utils.auth import get_current_user
from app.utils.stage_guards import require_stage
from app.services.ai.aiagent import AICounsellorAgent

router = APIRouter()


class ChatMessage(BaseModel):
    message: str
    conversation_history: Optional[List[Dict]] = None


class ChatResponse(BaseModel):
    ai_response: str
    actions_taken: List[Dict]
    reasoning: str
    function_calls_made: int


@router.post("/chat", response_model=ChatResponse, dependencies=[Depends(require_stage(UserStage.DASHBOARD_ACTIVE))])
def chat_with_counsellor(
    chat_data: ChatMessage,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Intelligent AI counsellor with context awareness and action capabilities.
    AI understands user profile, current stage, and can take actions.
    """
    
    try:
        # Get user profile for context
        profile = db.query(Profile).filter(Profile.user_id == current_user.id).first()
        
        # Build rich context for AI
        context = {
            "user_name": current_user.email.split('@')[0],
            "current_stage": current_user.current_stage.value,
            "profile": {
                "education_level": profile.education_level if profile else "Not set",
                "target_degree": profile.target_degree if profile else "Not set",
                "field_of_study": profile.field_of_study if profile else "Not set",
                "target_countries": profile.target_countries if profile else [],
                "budget_range": profile.budget_range if profile else "Not set",
                "gpa": profile.gpa if profile else None,
                "ielts_score": profile.ielts_score if profile else None,
                "gre_score": profile.gre_score if profile else None
            },
            "conversation_history": chat_data.conversation_history or []
        }
        
        # Initialize AI agent with context
        agent = AICounsellorAgent(db=db, user=current_user, context=context)
        
        # Process message with function calling enabled
        result = agent.process_message(
            user_message=chat_data.message,
            conversation_history=chat_data.conversation_history
        )
        
        return ChatResponse(**result)
    except Exception as e:
        # Log the error
        print(f"AI Counsellor Error: {str(e)}")
        import traceback
        traceback.print_exc()
        
        # Return contextual fallback based on user stage
        stage = current_user.current_stage.value
        
        if stage == "onboarding_required":
            fallback_msg = "Welcome! Let's start by completing your profile. I need to understand your academic background, goals, and preferences to provide personalized guidance."
        elif stage == "dashboard_active":
            fallback_msg = "I'm here to help you find the perfect universities! I can:\n\n• Analyze your profile strengths\n• Recommend universities (Dream/Target/Safe)\n• Shortlist universities for you\n• Answer questions about applications\n\nWhat would you like to explore first?"
        else:
            fallback_msg = "I'm your AI counsellor! I can help you with university recommendations, application guidance, and answering your questions. What would you like to know?"
        
        return ChatResponse(
            ai_response=fallback_msg,
            actions_taken=[],
            reasoning=f"Fallback response for stage: {stage}",
            function_calls_made=0
        )


@router.get("/analyze-profile", dependencies=[Depends(require_stage(UserStage.DASHBOARD_ACTIVE))])
def analyze_profile(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get AI analysis of user's profile"""
    
    # Check profile exists
    profile = db.query(Profile).filter(Profile.user_id == current_user.id).first()
    if not profile:
        raise HTTPException(status_code=404, detail="Profile not found. Complete onboarding first.")
    
    agent = AICounsellorAgent(db=db, user=current_user)
    analysis = agent.analyze_profile()
    
    return {"analysis": analysis}


@router.get("/recommendations", dependencies=[Depends(require_stage(UserStage.DISCOVERY_ENABLED))])
def get_university_recommendations(
    limit: int = 10,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Get AI-powered university recommendations.
    Returns universities ranked by fit score with risk classification.
    """
    
    agent = AICounsellorAgent(db=db, user=current_user)
    recommendations = agent.recommend_universities(limit=limit)
    
    return {"recommendations": recommendations}


@router.get("/action-history")
def get_ai_action_history(
    limit: int = 20,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get history of all AI actions for transparency"""
    from app.models.ai_action_log import AIActionLog
    
    actions = db.query(AIActionLog).filter(
        AIActionLog.user_id == current_user.id
    ).order_by(AIActionLog.created_at.desc()).limit(limit).all()
    
    return {
        "actions": [action.to_dict() for action in actions]
    }
