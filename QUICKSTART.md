# AI Counsellor - Quick Start

## 🚀 60-Second Setup

### 1. Backend Setup
```bash
cd backend
python -m venv venv
.\venv\Scripts\activate  # Windows
pip install -r requirements.txt

# Create .env (copy from .env.example)
# CRITICAL: Add your GEMINI_API_KEY and DATABASE_URL

uvicorn app.main:app --reload --port 8000
```

### 2. Frontend Setup
```bash
cd frontend
npm install
echo "NEXT_PUBLIC_API_URL=http://localhost:8000" > .env.local
npm run dev
```

### 3. Access
- **App**: http://localhost:3000
- **API Docs**: http://localhost:8000/docs

---

## 🎯 Test Flow

1. **Signup** → Create account
2. **Onboarding** → Fill profile (triggers DASHBOARD_ACTIVE stage)
3. **Dashboard** → See profile strength, stage timeline
4. **AI Counsellor** → Chat: "Recommend universities"
   - AI executes `shortlist_university()` function
   - Check `/counsellor/action-history` for logs
5. **Universities** → Browse & shortlist
6. **Stage Test** → Try skipping stages → Redirects to `/blocked`

---

## 📋 Required Environment Variables

**backend/.env:**
```
DATABASE_URL=postgresql://user:pass@localhost/db
GEMINI_API_KEY=your_key_here
JWT_SECRET=random_secret_string
CORS_ORIGINS=["http://localhost:3000"]
```

**frontend/.env.local:**
```
NEXT_PUBLIC_API_URL=http://localhost:8000
```

---

## 🔑 Get Gemini API Key

1. Visit: https://makersuite.google.com/app/apikey
2. Click "Create API Key"
3. Copy to `backend/.env`

---

## 🐛 Common Issues

- **CORS Error**: Check `CORS_ORIGINS` in backend/.env
- **DB Error**: Ensure PostgreSQL running, DATABASE_URL correct
- **401 Unauthorized**: Login again, check JWT token in DevTools

---

**Full Guide**: See [SETUP_GUIDE.md](./SETUP_GUIDE.md)
