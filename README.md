# AI Counsellor - Study Abroad Guidance Platform

## Overview

AI Counsellor is a stage-based platform that guides students through their study abroad journey using AI-powered recommendations and structured progression.

## Features

- 🤖 **AI-Powered Counselling**: Gemini-based AI that understands your profile and provides personalized guidance
- 📊 **Stage-Based Flow**: Structured progression from onboarding to application
- 🎯 **Smart Recommendations**: Dream/Target/Safe university categorization
- 🔒 **Commitment Tracking**: University locking mechanism for focused applications
- ✅ **AI-Generated Tasks**: Automated todo generation for each locked university

## Tech Stack

**Frontend:**
- Next.js 14 (React)
- TypeScript
- Tailwind CSS

**Backend:**
- FastAPI (Python)
- PostgreSQL
- Google Gemini AI

## Project Structure

```
AI-Counsellor/
├── frontend/     # Next.js application
├── backend/      # FastAPI server
├── docs/         # Documentation
└── README.md
```

## Getting Started

### Backend Setup

```bash
cd backend
pip install -r requirements.txt
python seed_db.py
uvicorn app.main:app --reload
```

### Frontend Setup

```bash
cd frontend
npm install
npm run dev
```

## Stage Flow

1. **Onboarding** - Complete your profile
2. **Counselling** - Get AI insights and recommendations
3. **Discovery** - Browse and shortlist universities
4. **Locking** - Commit to universities
5. **Application** - Follow AI-generated todo lists

## Key Differentiators

- **Action-Oriented AI**: AI can shortlist, lock universities, and create tasks - not just answer questions
- **Strict Stage Progression**: Prevents confusion by enforcing logical flow
- **Risk Assessment**: Realistic categorization of university chances
- **Commitment Discipline**: Locking mechanism ensures focused applications

## License

MIT

## Hackathon Submission

This project was built for [Hackathon Name] with a focus on AI-powered decision guidance and user experience.
