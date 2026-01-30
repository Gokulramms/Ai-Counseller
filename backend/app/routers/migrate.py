"""
Migration endpoint - temporary router to run database migrations.
Access via: POST http://localhost:8000/api/migrate/run
"""
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import text
from app.core.database import get_db
from passlib.context import CryptContext

router = APIRouter()
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

@router.post("/run")
def run_migration(db: Session = Depends(get_db)):
    """Run database migration to add new columns and tables"""
    try:
        results = []
        
        # 0. Fix UserStage enum type (add new values if missing)
        results.append("Updating UserStage enum type...")
        db.execute(text("""
            DO $$
            BEGIN
                -- Add new enum values if they don't exist
                IF NOT EXISTS (SELECT 1 FROM pg_enum WHERE enumlabel = 'onboarding_required') THEN
                    ALTER TYPE userstage ADD VALUE 'onboarding_required';
                END IF;
                IF NOT EXISTS (SELECT 1 FROM pg_enum WHERE enumlabel = 'dashboard_active') THEN
                    ALTER TYPE userstage ADD VALUE 'dashboard_active';
                END IF;
                IF NOT EXISTS (SELECT 1 FROM pg_enum WHERE enumlabel = 'discovery_enabled') THEN
                    ALTER TYPE userstage ADD VALUE 'discovery_enabled';
                END IF;
                IF NOT EXISTS (SELECT 1 FROM pg_enum WHERE enumlabel = 'shortlist_in_progress') THEN
                    ALTER TYPE userstage ADD VALUE 'shortlist_in_progress';
                END IF;
                IF NOT EXISTS (SELECT 1 FROM pg_enum WHERE enumlabel = 'university_locked') THEN
                    ALTER TYPE userstage ADD VALUE 'university_locked';
                END IF;
                IF NOT EXISTS (SELECT 1 FROM pg_enum WHERE enumlabel = 'application_prep') THEN
                    ALTER TYPE userstage ADD VALUE 'application_prep';
                END IF;
            END $$;
        """))
        db.commit()
        results.append("✓ UserStage enum updated")
        
        # 0b. Fix PremiumTier enum type (add new values if missing)
        results.append("Updating PremiumTier enum type...")
        db.execute(text("""
            DO $$
            BEGIN
                IF NOT EXISTS (SELECT 1 FROM pg_enum WHERE enumlabel = 'free') THEN
                    ALTER TYPE premiumtier ADD VALUE 'free';
                END IF;
                IF NOT EXISTS (SELECT 1 FROM pg_enum WHERE enumlabel = 'pro') THEN
                    ALTER TYPE premiumtier ADD VALUE 'pro';
                END IF;
                IF NOT EXISTS (SELECT 1 FROM pg_enum WHERE enumlabel = 'enterprise') THEN
                    ALTER TYPE premiumtier ADD VALUE 'enterprise';
                END IF;
            END $$;
        """))
        db.commit()
        results.append("✓ PremiumTier enum updated")
        
        # 1. Add is_admin column
        results.append("Adding is_admin column...")
        db.execute(text("""
            DO $$
            BEGIN
                IF NOT EXISTS (
                    SELECT 1 FROM information_schema.columns 
                    WHERE table_name='users' AND column_name='is_admin'
                ) THEN
                    ALTER TABLE users ADD COLUMN is_admin BOOLEAN DEFAULT FALSE NOT NULL;
                    CREATE INDEX ix_users_is_admin ON users(is_admin);
                END IF;
            END $$;
        """))
        db.commit()
        results.append("✓ is_admin column added")
        
        # 2. Create applications table
        results.append("Creating applications table...")
        db.execute(text("""
            CREATE TABLE IF NOT EXISTS applications (
                id SERIAL PRIMARY KEY,
                user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
                university_id INTEGER NOT NULL REFERENCES universities(id) ON DELETE CASCADE,
                status VARCHAR(50) NOT NULL DEFAULT 'draft',
                intended_major VARCHAR(255),
                start_term VARCHAR(50),
                funding_required BOOLEAN DEFAULT FALSE,
                additional_info TEXT,
                documents JSONB,
                admin_notes TEXT,
                rejection_reason TEXT,
                reviewed_by INTEGER REFERENCES users(id),
                reviewed_at TIMESTAMP WITH TIME ZONE,
                submitted_at TIMESTAMP WITH TIME ZONE,
                created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
                updated_at TIMESTAMP WITH TIME ZONE
            );
        """))
        db.commit()
        results.append("✓ applications table created")
        
        # 3. Create indexes
        results.append("Creating indexes...")
        db.execute(text("CREATE INDEX IF NOT EXISTS ix_applications_user_id ON applications(user_id);"))
        db.execute(text("CREATE INDEX IF NOT EXISTS ix_applications_university_id ON applications(university_id);"))
        db.execute(text("CREATE INDEX IF NOT EXISTS ix_applications_status ON applications(status);"))
        db.commit()
        results.append("✓ Indexes created")
        
        # 4. Create admin user
        results.append("Setting up admin user...")
        result = db.execute(text("SELECT id FROM users WHERE email = 'admin@admin.in'"))
        admin = result.fetchone()
        
        if not admin:
            hashed_pw = pwd_context.hash("Admin")
            db.execute(text("""
                INSERT INTO users (email, hashed_password, email_verified, is_admin, current_stage, premium_tier, created_at)
                VALUES ('admin@admin.in', :password, TRUE, TRUE, 'onboarding_required', 'free', NOW())
            """), {"password": hashed_pw})
            results.append("✓ Admin user created (admin@admin.in / Admin)")
        else:
            db.execute(text("UPDATE users SET is_admin = TRUE WHERE email = 'admin@admin.in'"))
            results.append("✓ Admin user updated")
        
        db.commit()
        results.append("✅ Migration completed!")
        
        return {
            "success": True,
            "message": "Migration completed successfully",
            "details": results,
            "credentials": {
                "admin": "admin@admin.in / Admin",
                "user": "gokulyaso007@gmail.com / Gokul@1712"
            }
        }
        
    except Exception as e:
        db.rollback()
        import traceback
        return {
            "success": False,
            "error": str(e),
            "traceback": traceback.format_exc(),
            "message": "Migration failed"
        }


@router.get("/check-admin")
def check_admin_user(db: Session = Depends(get_db)):
    """Debug endpoint to check if admin user exists and is configured correctly"""
    try:
        from app.models.user import User
        admin = db.query(User).filter(User.email == 'admin@admin.in').first()
        
        if not admin:
            return {
                "exists": False,
                "message": "Admin user not found in database"
            }
        
        return {
            "exists": True,
            "email": admin.email,
            "is_admin": admin.is_admin,
            "email_verified": admin.email_verified,
            "current_stage": admin.current_stage.value if admin.current_stage else None,
            "has_password": bool(admin.hashed_password),
            "message": "Admin user found and configured"
        }
    except Exception as e:
        import traceback
        return {
            "error": str(e),
            "traceback": traceback.format_exc()
        }
