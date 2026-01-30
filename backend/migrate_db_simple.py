"""
Simple database migration using SQLAlchemy text() for raw SQL.
This avoids psycopg2 import issues.
"""
import os
import sys
sys.path.insert(0, os.path.dirname(__file__))

from sqlalchemy import create_engine, text
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")
engine = create_engine(DATABASE_URL)

def run_migration():
    """Run database migrations using raw SQL"""
    with engine.connect() as conn:
        try:
            print("Starting database migration...")
            
            # 1. Add is_admin column to users table
            print("1. Adding is_admin column...")
            conn.execute(text("""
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
            conn.commit()
            print("✓ is_admin column added")
            
            # 2. Create applications table
            print("2. Creating applications table...")
            conn.execute(text("""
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
            conn.commit()
            print("✓ applications table created")
            
            # 3. Create indexes
            print("3. Creating indexes...")
            conn.execute(text("CREATE INDEX IF NOT EXISTS ix_applications_user_id ON applications(user_id);"))
            conn.execute(text("CREATE INDEX IF NOT EXISTS ix_applications_university_id ON applications(university_id);"))
            conn.execute(text("CREATE INDEX IF NOT EXISTS ix_applications_status ON applications(status);"))
            conn.commit()
            print("✓ Indexes created")
            
            # 4. Create/update admin user
            print("4. Setting up admin user...")
            result = conn.execute(text("SELECT id FROM users WHERE email = 'admin@admin.in'"))
            admin = result.fetchone()
            
            if not admin:
                # Create admin user with hashed password
                # Password hash for "Admin" using bcrypt
                hashed_pw = "$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewY5GyYqGo8S9K3u"  # "Admin"
                conn.execute(text("""
                    INSERT INTO users (email, hashed_password, email_verified, is_admin, current_stage, premium_tier, created_at)
                    VALUES ('admin@admin.in', :password, TRUE, TRUE, 'onboarding_required', 'free', NOW())
                """), {"password": hashed_pw})
                print("✓ Admin user created")
            else:
                # Update existing user to be admin
                conn.execute(text("UPDATE users SET is_admin = TRUE WHERE email = 'admin@admin.in'"))
                print("✓ Admin user updated")
            
            conn.commit()
            
            print("\n✅ Migration completed successfully!")
            print("\nCredentials:")
            print("  Admin: admin@admin.in / Admin")
            print("  User: gokulyaso007@gmail.com / Gokul@1712")
            
        except Exception as e:
            conn.rollback()
            print(f"\n❌ Migration failed: {e}")
            import traceback
            traceback.print_exc()
            raise

if __name__ == "__main__":
    run_migration()
