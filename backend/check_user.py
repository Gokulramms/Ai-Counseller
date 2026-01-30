import sys
sys.path.insert(0, '.')

from app.core.database import SessionLocal
from app.models.user import User
from app.utils.auth import verify_password

def check_user():
    db = SessionLocal()
    
    try:
        user = db.query(User).filter(User.email == "gokulramms@gmail.com").first()
        
        if user:
            print("✅ User found in database!")
            print(f"Email: {user.email}")
            print(f"Email Verified: {user.email_verified}")
            print(f"Has Password Hash: {bool(user.hashed_password)}")
            print(f"Password Hash (first 50 chars): {user.hashed_password[:50] if user.hashed_password else 'None'}")
            
            # Test password verification
            test_password = "Gokul@1712"
            password_match = verify_password(test_password, user.hashed_password)
            print(f"\nPassword 'Gokul@1712' matches: {password_match}")
            
        else:
            print("❌ User NOT found in database!")
            print("Email: gokulramms@gmail.com")
            
    finally:
        db.close()

if __name__ == "__main__":
    check_user()
