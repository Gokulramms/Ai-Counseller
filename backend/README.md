# AI Counsellor - Backend Setup

## Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Configure Environment
Edit `.env` file and add your Gemini API key:
```
GEMINI_API_KEY=your-gemini-api-key-here
```

### 3. Seed Database
```bash
python seed_db.py
```

### 4. Run Server
```bash
uvicorn app.main:app --reload
```

Server will run on `http://localhost:8000`

## API Documentation

Visit `http://localhost:8000/docs` for interactive API documentation.

## Database

The application uses PostgreSQL. Make sure PostgreSQL is installed and the DATABASE_URL in `.env` is correct.

## Features

- JWT Authentication
- Stage-based access control
- Gemini AI integration
- 12 pre-seeded universities
- Complete CRUD operations for all entities
