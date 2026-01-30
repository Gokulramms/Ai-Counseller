from sqlalchemy import Column, Integer, String, ForeignKey, DateTime, Boolean, Text, Date, Enum as SQLEnum
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import enum
from app.core.database import Base


class TodoCategory(str, enum.Enum):
    DOCUMENT = "document"
    EXAM = "exam"
    FORM = "form"
    DEADLINE = "deadline"
    OTHER = "other"


class TodoPriority(str, enum.Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


class Todo(Base):
    __tablename__ = "todos"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    university_id = Column(Integer, ForeignKey("universities.id"), nullable=True)
    
    title = Column(String, nullable=False)
    description = Column(Text)
    category = Column(SQLEnum(TodoCategory), default=TodoCategory.OTHER, nullable=False)
    priority = Column(SQLEnum(TodoPriority), default=TodoPriority.MEDIUM, nullable=False, index=True)  # NEW
    deadline = Column(Date, nullable=True)
    completed = Column(Boolean, default=False, nullable=False)
    
    # AI tracking (NEW)
    ai_generated = Column(Boolean, default=False, nullable=False, index=True)
    source_action_log_id = Column(Integer, ForeignKey("ai_action_logs.id"), nullable=True)  # Link to AI action
    
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships
    user = relationship("User", back_populates="todos")
    university = relationship("University", back_populates="todos")
