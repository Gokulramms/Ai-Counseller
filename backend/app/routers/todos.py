from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.models.user import User
from app.models.todo import Todo
from app.utils.auth import get_current_user

router = APIRouter()


@router.get("/todos")
def get_todos(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get user's application todos"""
    todos = db.query(Todo).filter(Todo.user_id == current_user.id).all()
    
    return todos


@router.patch("/todos/{todo_id}/toggle")
def toggle_todo(
    todo_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Toggle todo completion status"""
    todo = db.query(Todo).filter(
        Todo.id == todo_id,
        Todo.user_id == current_user.id
    ).first()
    
    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    
    todo.completed = not todo.completed
    db.commit()
    
    return {"message": "Todo updated", "completed": todo.completed}
