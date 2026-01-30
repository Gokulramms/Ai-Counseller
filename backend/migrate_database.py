"""
Database migration script to add new columns and tables for admin portal.
Run this to update the database schema without losing existing data.
"""
import os
from dotenv import load_dotenv
import psycopg2

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

# Parse PostgreSQL URL
# Format: postgresql://user:password@host/database
url_parts = DATABASE_URL.replace("postgresql://", "").split("@")
user_pass = url_parts[0].split(":")
host_db = url_parts[1].split("/")

conn_params = {
    "user": user_pass[0],
    "password": user_pass[1],
    "host": host_db[0],
    "database": host_db[1],
    "sslmode": "require"
}

def run_migration():
    """Run database migrations"""
    conn = psycopg2.connect(**conn_params)
    cur = conn.cursor()
    
    try:
        print("Starting database migration...")
        
        # 1. Add is_admin column to users table if it doesn't exist
        print("1. Adding is_admin column to users table...")
        cur.execute("""
            DO $$
            BEGIN
                IF NOT EXISTS (
                    SELECT 1 FROM information_schema.columns 
                    WHERE table_name='users' AND column_name='is_admin'
                ) THEN
                    ALTER TABLE users ADD COLUMN is_admin BOOLEAN DEFAULT FALSE NOT NULL;
                    CREATE INDEX IF NOT EXISTS ix_users_is_admin ON users(is_admin);
                    RAISE NOTICE 'Added is_admin column';
                ELSE
                    RAISE NOTICE 'is_admin column already exists';
                END IF;
            END $$;
        """)
        
        # 2. Create applications table if it doesn't exist
        print("2. Creating applications table...")
        cur.execute("""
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
        """)
        
        # 3. Create indexes for applications table
        print("3. Creating indexes...")
        cur.execute("""
            CREATE INDEX IF NOT EXISTS ix_applications_user_id ON applications(user_id);
            CREATE INDEX IF NOT EXISTS ix_applications_university_id ON applications(university_id);
            CREATE INDEX IF NOT EXISTS ix_applications_status ON applications(status);
        """)
        
        # 4. Create admin user if it doesn't exist
        print("4. Creating admin user...")
        cur.execute("SELECT * FROM users WHERE email = 'admin@admin.in'")
        admin = cur.fetchone()
        
        if not admin:
            # Hash password for "Admin"
            from passlib.context import CryptContext
            pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
            hashed_pw = pwd_context.hash("Admin")
            
            cur.execute("""
                INSERT INTO users (email, hashed_password, email_verified, is_admin, current_stage, premium_tier, created_at)
                VALUES ('admin@admin.in', %s, TRUE, TRUE, 'onboarding_required', 'free', NOW())
            """, (hashed_pw,))
            print("✓ Admin user created (admin@admin.in / Admin)")
        else:
            # Update existing admin user to have is_admin=true
            cur.execute("UPDATE users SET is_admin = TRUE WHERE email = 'admin@admin.in'")
            print("✓ Admin user already exists, updated is_admin flag")
        
        conn.commit()
        print("\n✅ Migration completed successfully!")
        print("\nYou can now:")
        print("  - Login as admin: admin@admin.in / Admin")
        print("  - Login as user: gokulyaso007@gmail.com / Gokul@1712")
        
    except Exception as e:
        conn.rollback()
        print(f"\n❌ Migration failed: {e}")
        raise
    finally:
        cur.close()
        conn.close()

if __name__ == "__main__":
    run_migration()
