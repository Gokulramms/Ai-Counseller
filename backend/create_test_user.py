# Create test user script
from app.core.database import SessionLocal
from app.models.user import User
from app.utils.auth import get_password_hash

def create_test_user():
    db = SessionLocal()
    
    # Check if user already exists
    existing = db.query(User).filter(User.email == "gokulramms@gmail.com").first()
    if existing:
        print("✅ Test user already exists!")
        print(f"Email: gokulramms@gmail.com")
        print(f"Email Verified: {existing.email_verified}")
        db.close()
        return
    
    # Create test user
    test_user = User(
        email="gokulramms@gmail.com",
        hashed_password=get_password_hash("Gokul@1712"),
        email_verified=True  # Pre-verified for testing
    )
    
    db.add(test_user)
    db.commit()
    
    print("✅ Test user created successfully!")
    print("Email: gokulramms@gmail.com")
    print("Password: Gokul@1712")
    print("Email Verified: True")
    
    db.close()

if __name__ == "__main__":
    create_test_user()
