# Google OAuth router
from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.core.config import settings
from app.models.user import User
from app.utils.auth import create_access_token, get_password_hash
from pydantic import BaseModel
import httpx
import secrets

router = APIRouter()


class GoogleAuthCode(BaseModel):
    code: str


@router.get("/login")
async def google_login():
    """Initiate Google OAuth flow"""
    if not settings.GOOGLE_CLIENT_ID:
        raise HTTPException(status_code=500, detail="Google OAuth not configured")
    
    # Google OAuth URL
    google_auth_url = (
        f"https://accounts.google.com/o/oauth2/v2/auth?"
        f"client_id={settings.GOOGLE_CLIENT_ID}&"
        f"redirect_uri={settings.GOOGLE_REDIRECT_URI}&"
        f"response_type=code&"
        f"scope=openid email profile&"
        f"access_type=offline"
    )
    
    return {"url": google_auth_url}


@router.post("/callback")
async def google_callback(auth_data: GoogleAuthCode, db: Session = Depends(get_db)):
    """Handle Google OAuth callback"""
    if not settings.GOOGLE_CLIENT_ID or not settings.GOOGLE_CLIENT_SECRET:
        raise HTTPException(status_code=500, detail="Google OAuth not configured")
    
    # Exchange code for tokens
    async with httpx.AsyncClient() as client:
        token_response = await client.post(
            "https://oauth2.googleapis.com/token",
            data={
                "code": auth_data.code,
                "client_id": settings.GOOGLE_CLIENT_ID,
                "client_secret": settings.GOOGLE_CLIENT_SECRET,
                "redirect_uri": settings.GOOGLE_REDIRECT_URI,
                "grant_type": "authorization_code",
            },
        )
        
        if token_response.status_code != 200:
            raise HTTPException(status_code=400, detail="Failed to get access token")
        
        tokens = token_response.json()
        access_token = tokens.get("access_token")
        
        # Get user info
        user_info_response = await client.get(
            "https://www.googleapis.com/oauth2/v2/userinfo",
            headers={"Authorization": f"Bearer {access_token}"},
        )
        
        if user_info_response.status_code != 200:
            raise HTTPException(status_code=400, detail="Failed to get user info")
        
        user_info = user_info_response.json()
    
    # Check if user exists
    user = db.query(User).filter(User.email == user_info["email"]).first()
    
    if not user:
        # Create new user
        user = User(
            email=user_info["email"],
            hashed_password=get_password_hash(secrets.token_urlsafe(32)),  # Random password
            email_verified=True,  # Google already verified
            google_id=user_info["id"]
        )
        db.add(user)
        db.commit()
        db.refresh(user)
    else:
        # Update google_id if not set
        if not user.google_id:
            user.google_id = user_info["id"]
            user.email_verified = True
            db.commit()
    
    # Create JWT token
    jwt_token = create_access_token(data={"sub": user.email})
    
    return {
        "access_token": jwt_token,
        "token_type": "bearer",
        "user": {
            "email": user.email,
            "email_verified": user.email_verified
        }
    }
