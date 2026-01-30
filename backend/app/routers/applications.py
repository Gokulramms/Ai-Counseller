from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session, joinedload
from sqlalchemy import or_
from app.core.database import get_db
from app.models.user import User
from app.models.application import Application, ApplicationStatus
from app.models.university import University
from app.schemas.application import (
    ApplicationCreate,
    ApplicationUpdate,
    ApplicationResponse,
    ApplicationListResponse,
    AdminReviewApprove,
    AdminReviewReject
)
from app.utils.auth import get_current_user
from datetime import datetime
from typing import List, Optional

router = APIRouter()


# ============= HELPER FUNCTIONS =============

def require_admin(current_user: User = Depends(get_current_user)):
    """Dependency to require admin role"""
    if not current_user.is_admin:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Admin access required"
        )
    return current_user


# ============= USER ENDPOINTS =============

@router.post("/create", response_model=ApplicationResponse, status_code=status.HTTP_201_CREATED)
def create_application(
    application_data: ApplicationCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Create a new application (starts as DRAFT)"""
    # Check if university exists
    university = db.query(University).filter(University.id == application_data.university_id).first()
    if not university:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="University not found"
        )
    
    # Check if user already has an application for this university
    existing = db.query(Application).filter(
        Application.user_id == current_user.id,
        Application.university_id == application_data.university_id
    ).first()
    
    if existing:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="You already have an application for this university"
        )
    
    # Create application
    new_application = Application(
        user_id=current_user.id,
        **application_data.model_dump()
    )
    
    db.add(new_application)
    db.commit()
    db.refresh(new_application)
    
    return new_application


@router.get("/my-applications", response_model=List[ApplicationListResponse])
def get_my_applications(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get all applications for the current user"""
    applications = db.query(Application).options(
        joinedload(Application.university)
    ).filter(
        Application.user_id == current_user.id
    ).order_by(Application.created_at.desc()).all()
    
    # Format response with university details
    result = []
    for app in applications:
        result.append({
            "id": app.id,
            "status": app.status,
            "intended_major": app.intended_major,
            "start_term": app.start_term,
            "submitted_at": app.submitted_at,
            "reviewed_at": app.reviewed_at,
            "university": {
                "id": app.university.id,
                "name": app.university.name,
                "country": app.university.country,
                "city": app.university.city,
                "logo_url": app.university.logo_url,
                "image_url": app.university.image_url
            }
        })
    
    return result


@router.get("/{application_id}", response_model=ApplicationResponse)
def get_application(
    application_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get application details"""
    application = db.query(Application).filter(
        Application.id == application_id,
        Application.user_id == current_user.id
    ).first()
    
    if not application:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Application not found"
        )
    
    return application


@router.put("/{application_id}", response_model=ApplicationResponse)
def update_application(
    application_id: int,
    update_data: ApplicationUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Update application (only DRAFT applications can be updated)"""
    application = db.query(Application).filter(
        Application.id == application_id,
        Application.user_id == current_user.id
    ).first()
    
    if not application:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Application not found"
        )
    
    if application.status != ApplicationStatus.DRAFT:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Only DRAFT applications can be updated"
        )
    
    # Update fields
    update_dict = update_data.model_dump(exclude_unset=True)
    for key, value in update_dict.items():
        setattr(application, key, value)
    
    db.commit()
    db.refresh(application)
    
    return application


@router.post("/{application_id}/submit", response_model=ApplicationResponse)
def submit_application(
    application_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Submit application (DRAFT -> PENDING)"""
    application = db.query(Application).filter(
        Application.id == application_id,
        Application.user_id == current_user.id
    ).first()
    
    if not application:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Application not found"
        )
    
    if application.status != ApplicationStatus.DRAFT:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Only DRAFT applications can be submitted"
        )
    
    # Update status and timestamp
    application.status = ApplicationStatus.PENDING
    application.submitted_at = datetime.utcnow()
    
    db.commit()
    db.refresh(application)
    
    return application


# ============= ADMIN ENDPOINTS =============

@router.get("/admin/all")
def get_all_applications_admin(
    status_filter: Optional[str] = Query(None),
    search: Optional[str] = Query(None),
    admin: User = Depends(require_admin),
    db: Session = Depends(get_db)
):
    """Get all applications (admin only)"""
    query = db.query(Application).options(
        joinedload(Application.user),
        joinedload(Application.university)
    )
    
    # Apply filters
    if status_filter:
        query = query.filter(Application.status == status_filter)
    
    if search:
        query = query.join(User).join(University).filter(
            or_(
                User.email.ilike(f"%{search}%"),
                University.name.ilike(f"%{search}%")
            )
        )
    
    applications = query.order_by(Application.submitted_at.desc()).all()
    
    # Format response
    result = []
    for app in applications:
        result.append({
            "id": app.id,
            "user_id": app.user_id,
            "user_email": app.user.email,
            "university_id": app.university_id,
            "university_name": app.university.name,
            "intended_major": app.intended_major,
            "start_term": app.start_term,
            "status": app.status.value,
            "submitted_at": app.submitted_at.isoformat() if app.submitted_at else None,
            "reviewed_at": app.reviewed_at.isoformat() if app.reviewed_at else None
        })
    
    return result


@router.post("/admin/{application_id}/approve", response_model=ApplicationResponse)
def approve_application(
    application_id: int,
    review_data: AdminReviewApprove,
    admin: User = Depends(require_admin),
    db: Session = Depends(get_db)
):
    """Approve application (admin only)"""
    application = db.query(Application).options(
        joinedload(Application.user),
        joinedload(Application.university)
    ).filter(Application.id == application_id).first()
    
    if not application:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Application not found"
        )
    
    # Update application
    application.status = ApplicationStatus.APPROVED
    application.admin_notes = review_data.admin_notes
    application.reviewed_by = admin.id
    application.reviewed_at = datetime.utcnow()
    application.rejection_reason = None
    
    db.commit()
    db.refresh(application)
    
    # TODO: Send approval email
    
    return application


@router.post("/admin/{application_id}/reject", response_model=ApplicationResponse)
def reject_application(
    application_id: int,
    review_data: AdminReviewReject,
    admin: User = Depends(require_admin),
    db: Session = Depends(get_db)
):
    """Reject application (admin only)"""
    application = db.query(Application).options(
        joinedload(Application.user),
        joinedload(Application.university)
    ).filter(Application.id == application_id).first()
    
    if not application:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Application not found"
        )
    
    # Update application
    application.status = ApplicationStatus.REJECTED
    application.rejection_reason = review_data.rejection_reason
    application.admin_notes = review_data.admin_notes
    application.reviewed_by = admin.id
    application.reviewed_at = datetime.utcnow()
    
    db.commit()
    db.refresh(application)
    
    # TODO: Send rejection email
    
    return application
