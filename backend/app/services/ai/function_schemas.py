"""
AI Function Calling Schemas
Define all actions the AI can perform with strict schemas
"""
from typing import Literal, Optional, List
from pydantic import BaseModel, Field


class ExplainProfileAction(BaseModel):
    """AI explains user's profile strengths and gaps"""
    action: Literal["explain_profile"] = "explain_profile"
    focus_areas: Optional[List[str]] = Field(None, description="Specific areas to focus explanation on")


class RecommendUniversitiesAction(BaseModel):
    """AI recommends universities based on profile"""
    action: Literal["recommend_universities"] = "recommend_universities"
    country_filter: Optional[str] = Field(None, description="Filter by specific country")
    limit: int = Field(10, description="Number of universities to recommend")


class ShortlistUniversityAction(BaseModel):
    """AI shortlists a university for the user"""
    action: Literal["shortlist_university"] = "shortlist_university"
    university_id: int = Field(..., description="ID of the university to shortlist")
    risk_level: Literal["dream", "target", "safe"] = Field(..., description="Risk classification")
    explanation: str = Field(..., description="Why this university is recommended")
    confidence: float = Field(..., ge=0, le=1, description="Confidence score 0-1")


class RemoveShortlistAction(BaseModel):
    """AI removes a university from shortlist"""
    action: Literal["remove_shortlist"] = "remove_shortlist"
    university_id: int = Field(..., description="ID of the university to remove")
    reason: str = Field(..., description="Why removing this university")


class LockUniversityAction(BaseModel):
    """AI locks a university (final commitment)"""
    action: Literal["lock_university"] = "lock_university"
    university_id: int = Field(..., description="ID of the university to lock")
    explanation: str = Field(..., description="Why user should commit to this university")


class UnlockUniversityAction(BaseModel):
    """AI unlocks a previously locked university"""
    action: Literal["unlock_university"] = "unlock_university"
    university_id: int = Field(..., description="ID of the university to unlock")
    reason: str = Field(..., description="Why unlocking")


class CreateTodoAction(BaseModel):
    """AI creates a task for the user"""
    action: Literal["create_todo"] = "create_todo"
    university_id: Optional[int] = Field(None, description="Associated university ID")
    title: str = Field(..., description="Task title")
    description: str = Field(..., description="Detailed task description")
    category: Literal["document", "exam", "form", "deadline", "other"] = Field("other")
    priority: Literal["low", "medium", "high", "critical"] = Field("medium")
    deadline_days: Optional[int] = Field(None, description="Days from now for deadline")


class UpdateTodoAction(BaseModel):
    """AI updates an existing task"""
    action: Literal["update_todo"] = "update_todo"
    todo_id: int = Field(..., description="ID of the todo to update")
    completed: Optional[bool] = Field(None, description="Mark as completed/incomplete")
    priority: Optional[Literal["low", "medium", "high", "critical"]] = Field(None)


class AdvanceStageAction(BaseModel):
    """AI advances user to next stage"""
    action: Literal["advance_stage"] = "advance_stage"
    reason: str = Field(..., description="Why user is ready to advance")


class ProvideInsightAction(BaseModel):
    """AI provides insight without taking action"""
    action: Literal["provide_insight"] = "provide_insight"
    insight_type: Literal["strength", "gap", "recommendation", "warning"] = Field(...)
    message: str = Field(..., description="The insight message")
    related_universities: Optional[List[int]] = Field(None, description="Related university IDs")


# Union of all actions
AIAction = (
    ExplainProfileAction |
    RecommendUniversitiesAction |
    ShortlistUniversityAction |
    RemoveShortlistAction |
    LockUniversityAction |
    UnlockUniversityAction |
    CreateTodoAction |
    UpdateTodoAction |
    AdvanceStageAction |
    ProvideInsightAction
)


# Gemini function declarations (for function calling API)
GEMINI_FUNCTIONS = [
    {
        "name": "shortlist_university",
        "description": "Add a university to the user's shortlist with risk classification",
        "parameters": {
            "type": "object",
            "properties": {
                "university_id": {"type": "integer", "description": "ID of the university"},
                "risk_level": {"type": "string", "enum": ["dream", "target", "safe"]},
                "explanation": {"type": "string", "description": "Why this is a good fit"},
                "confidence": {"type": "number", "minimum": 0, "maximum": 1}
            },
            "required": ["university_id", "risk_level", "explanation", "confidence"]
        }
    },
    {
        "name": "create_todo",
        "description": "Create a task for the user to complete",
        "parameters": {
            "type": "object",
            "properties": {
                "university_id": {"type": "integer"},
                "title": {"type": "string"},
                "description": {"type": "string"},
                "category": {"type": "string", "enum": ["document", "exam", "form", "deadline", "other"]},
                "priority": {"type": "string", "enum": ["low", "medium", "high", "critical"]},
                "deadline_days": {"type": "integer"}
            },
            "required": ["title", "description"]
        }
    },
    {
        "name": "provide_insight",
        "description": "Provide analysis or recommendation to the user",
        "parameters": {
            "type": "object",
            "properties": {
                "insight_type": {"type": "string", "enum": ["strength", "gap", "recommendation", "warning"]},
                "message": {"type": "string"},
                "related_universities": {"type": "array", "items": {"type": "integer"}}
            },
            "required": ["insight_type", "message"]
        }
    },
    {
        "name": "lock_university",
        "description": "Lock a university as final choice for application",
        "parameters": {
            "type": "object",
            "properties": {
                "university_id": {"type": "integer"},
                "explanation": {"type": "string"}
            },
            "required": ["university_id", "explanation"]
        }
    }
]
