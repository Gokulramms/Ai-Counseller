"""
AI Action Executor - Executes validated AI actions and logs to AIActionLog
"""
from sqlalchemy.orm import Session
from typing import Dict, Any, Optional
from datetime import datetime, timedelta

from app.models.user import User
from app.models.university import University
from app.models.shortlist import Shortlist, RiskLevel, LockedUniversity
from app.models.todo import Todo, TodoCategory, TodoPriority
from app.models.ai_action_log import AIActionLog, AIActionType
from app.services.stage_transition_service import StageTransitionService
from app.models.stage_transition import TriggerType


class AIActionExecutor:
    """
    Executes AI actions and logs everything to AIActionLog.
    NEVER modify database without log entry.
    """
    
    def __init__(self, db: Session, user: User, model_name: str = "gemini-2.0-flash"):
        self.db = db
        self.user = user
        self.model_name = model_name
    
    def _log_action(
        self,
        action_type: AIActionType,
        action_data: Dict,
        reasoning: str,
        confidence: Optional[int] = None,
        success: bool = True,
        error_message: Optional[str] = None
    ) -> AIActionLog:
        """Create AIActionLog entry"""
        log = AIActionLog(
            user_id=self.user.id,
            action_type=action_type,
            action_data=action_data,
            reasoning=reasoning,
            confidence_score=confidence,
            model_used=self.model_name,
            success=success,
            error_message=error_message
        )
        self.db.add(log)
        self.db.commit()
        self.db.refresh(log)
        return log
    
    def shortlist_university(
        self,
        university_id: int,
        risk_level: str,
        explanation: str,
        confidence: float
    ) -> Dict[str, Any]:
        """Shortlist a university"""
        try:
            # Validate university exists
            university = self.db.query(University).filter(University.id == university_id).first()
            if not university:
                return {"success": False, "error": "University not found"}
            
            # Check if already shortlisted
            existing = self.db.query(Shortlist).filter(
                Shortlist.user_id == self.user.id,
                Shortlist.university_id == university_id
            ).first()
            
            if existing:
                return {"success": False, "error": "Already shortlisted"}
            
            # Create shortlist
            shortlist = Shortlist(
                user_id=self.user.id,
                university_id=university_id,
                risk_level=RiskLevel(risk_level)
            )
            self.db.add(shortlist)
            
            # Log action
            self._log_action(
                action_type=AIActionType.SHORTLIST_UNIVERSITY,
                action_data={
                    "university_id": university_id,
                    "university_name": university.name,
                    "risk_level": risk_level
                },
                reasoning=explanation,
                confidence=int(confidence * 100)
            )
            
            self.db.commit()
            
            return {
                "success": True,
                "message": f"Shortlisted {university.name} as {risk_level.upper()}"
            }
        
        except Exception as e:
            self.db.rollback()
            self._log_action(
                action_type=AIActionType.SHORTLIST_UNIVERSITY,
                action_data={"university_id": university_id},
                reasoning=explanation,
                success=False,
                error_message=str(e)
            )
            return {"success": False, "error": str(e)}
    
    def create_todo(
        self,
        title: str,
        description: str,
        category: str = "other",
        priority: str = "medium",
        university_id: Optional[int] = None,
        deadline_days: Optional[int] = None
    ) -> Dict[str, Any]:
        """Create a todo task"""
        try:
            deadline = None
            if deadline_days:
                deadline = (datetime.utcnow() + timedelta(days=deadline_days)).date()
            
            todo = Todo(
                user_id=self.user.id,
                university_id=university_id,
                title=title,
                description=description,
                category=TodoCategory(category),
                priority=TodoPriority(priority),
                deadline=deadline,
                ai_generated=True
            )
            self.db.add(todo)
            
            # Log action
            log = self._log_action(
                action_type=AIActionType.CREATE_TASK,
                action_data={
                    "title": title,
                    "category": category,
                    "priority": priority,
                    "university_id": university_id
                },
                reasoning=f"AI created task: {description}"
            )
            
            # Link todo to action log
            self.db.flush()
            todo.source_action_log_id = log.id
            
            self.db.commit()
            
            return {"success": True, "message": f"Created task: {title}", "todo_id": todo.id}
        
        except Exception as e:
            self.db.rollback()
            self._log_action(
                action_type=AIActionType.CREATE_TASK,
                action_data={"title": title},
                reasoning=description,
                success=False,
                error_message=str(e)
            )
            return {"success": False, "error": str(e)}
    
    def lock_university(
        self,
        university_id: int,
        explanation: str
    ) -> Dict[str, Any]:
        """Lock a university (final commitment)"""
        try:
            university = self.db.query(University).filter(Universe.id == university_id).first()
            if not university:
                return {"success": False, "error": "University not found"}
            
            # Check if already locked
            existing = self.db.query(LockedUniversity).filter(
                LockedUniversity.user_id == self.user.id,
                LockedUniversity.university_id == university_id
            ).first()
            
            if existing:
                return {"success": False, "error": "Already locked"}
            
            # Create lock
            lock = LockedUniversity(
                user_id=self.user.id,
                university_id=university_id
            )
            self.db.add(lock)
            
            # Log action
            self._log_action(
                action_type=AIActionType.LOCK_UNIVERSITY,
                action_data={
                    "university_id": university_id,
                    "university_name": university.name
                },
                reasoning=explanation
            )
            
            self.db.commit()
            
            return {"success": True, "message": f"Locked {university.name}"}
        
        except Exception as e:
            self.db.rollback()
            self._log_action(
                action_type=AIActionType.LOCK_UNIVERSITY,
                action_data={"university_id": university_id},
                reasoning=explanation,
                success=False,
                error_message=str(e)
            )
            return {"success": False, "error": str(e)}
    
    def provide_insight(
        self,
        insight_type: str,
        message: str,
        related_universities: Optional[list] = None
    ) -> Dict[str, Any]:
        """Log an AI insight (no DB mutation)"""
        self._log_action(
            action_type=AIActionType.PROVIDE_INSIGHT,
            action_data={
                "insight_type": insight_type,
                "related_universities": related_universities or []
            },
            reasoning=message
        )
        return {"success": True, "message": message}
