from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings
from app.core.database import engine, Base
from app.routers import auth, onboarding, counsellor, universities, lock, todos, applications, google_oauth, stages, profile, migrate

# Create database tables
Base.metadata.create_all(bind=engine)

# Initialize FastAPI app
app = FastAPI(
    title="AI Counsellor API",
    description="AI-powered study abroad counselling platform",
    version="2.0.0"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth.router, prefix="/api/auth", tags=["Authentication"])
app.include_router(google_oauth.router, prefix="/api/auth/google", tags=["Google OAuth"])
app.include_router(onboarding.router, prefix="/api/onboarding", tags=["Onboarding"])
app.include_router(stages.router, prefix="/api/stages", tags=["Stage Management"])
app.include_router(profile.router, prefix="/api/profile", tags=["Profile"])
app.include_router(counsellor.router, prefix="/api/counsellor", tags=["AI Counsellor"])
app.include_router(universities.router, prefix="/api/universities", tags=["Universities"])
app.include_router(lock.router, prefix="/api/lock", tags=["University Locking"])
app.include_router(todos.router, prefix="/api/todos", tags=["Todos"])
app.include_router(applications.router, prefix="/api/applications", tags=["Applications"])
app.include_router(migrate.router, prefix="/api/migrate", tags=["Migration"])


@app.get("/")
async def root():
    return {"message": "AI Counsellor API is running", "version": "2.0.0"}


@app.get("/health")
async def health_check():
    return {"status": "healthy"}
