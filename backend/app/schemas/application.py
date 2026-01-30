from pydantic import BaseModel, Field
from typing import Optional, Dict
from datetime import datetime
from enum import Enum


class ApplicationStatus(str, Enum):
    """Application status enum"""
    DRAFT = "draft"
    PENDING = "pending"
    UNDER_REVIEW = "under_review"
    APPROVED = "approved"
    REJECTED = "rejected"


class ApplicationCreate(BaseModel):
    """Schema for creating a new application"""
    university_id: int
    intended_major: Optional[str] = None
    start_term: Optional[str] = None
    funding_required: bool = False
    additional_info: Optional[str] = None


class ApplicationUpdate(BaseModel):
    """Schema for updating an application (user can only update DRAFT applications)"""
    intended_major: Optional[str] = None
    start_term: Optional[str] = None
    funding_required: Optional[bool] = None
    additional_info: Optional[str] = None
    documents: Optional[Dict[str, str]] = None  # {"transcript": "url", "sop": "url"}


class ApplicationSubmit(BaseModel):
    """Schema for submitting an application (DRAFT -> PENDING)"""
    pass  # No additional fields needed, just changes status


class AdminReviewApprove(BaseModel):
    """Schema for admin approving an application"""
    admin_notes: Optional[str] = None


class AdminReviewReject(BaseModel):
    """Schema for admin rejecting an application"""
    rejection_reason: str = Field(..., min_length=10, description="Reason for rejection (required)")
    admin_notes: Optional[str] = None


class ApplicationResponse(BaseModel):
    """Schema for application response"""
    id: int
    user_id: int
    university_id: int
    status: ApplicationStatus
    intended_major: Optional[str]
    start_term: Optional[str]
    funding_required: bool
    additional_info: Optional[str]
    documents: Optional[Dict[str, str]]
    admin_notes: Optional[str]
    rejection_reason: Optional[str]
    reviewed_by: Optional[int]
    reviewed_at: Optional[datetime]
    submitted_at: Optional[datetime]
    created_at: datetime
    updated_at: Optional[datetime]
    
    # Nested data
    university_name: Optional[str] = None
    user_email: Optional[str] = None
    
    class Config:
        from_attributes = True


class ApplicationListResponse(BaseModel):
    """Schema for listing applications with university details"""
    id: int
    status: ApplicationStatus
    intended_major: Optional[str]
    start_term: Optional[str]
    submitted_at: Optional[datetime]
    reviewed_at: Optional[datetime]
    
    # University details
    university: Dict = Field(..., description="University details")
    
    class Config:
        from_attributes = True


class AdminApplicationListResponse(BaseModel):
    """Schema for admin viewing all applications"""
    id: int
    user_id: int
    user_email: str
    user_name: Optional[str]
    university_id: int
    university_name: str
    intended_major: Optional[str]
    start_term: Optional[str]
    status: ApplicationStatus
    submitted_at: Optional[datetime]
    reviewed_at: Optional[datetime]
    
    class Config:
        from_attributes = True
