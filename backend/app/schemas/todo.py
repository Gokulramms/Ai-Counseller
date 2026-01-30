from pydantic import BaseModel
from typing import Optional
from datetime import date, datetime


class TodoCreate(BaseModel):
    title: str
    description: Optional[str] = None
    category: str  # "document", "exam", "form", "deadline", "other"
    deadline: Optional[date] = None
    university_id: Optional[int] = None


class TodoUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    category: Optional[str] = None
    deadline: Optional[date] = None
    completed: Optional[bool] = None


class TodoResponse(BaseModel):
    id: int
    user_id: int
    university_id: Optional[int]
    title: str
    description: Optional[str]
    category: str
    deadline: Optional[date]
    completed: bool
    created_at: datetime
    
    class Config:
        from_attributes = True
