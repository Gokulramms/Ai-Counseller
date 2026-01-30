# 🎓 AI Counsellor - Your Intelligent Study Abroad Guide

> An AI-powered platform that guides students through their study abroad journey with personalized recommendations, smart university matching, and automated application tracking.

![Version](https://img.shields.io/badge/version-1.0.0-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)
![Status](https://img.shields.io/badge/status-hackathon--ready-success.svg)

---

## 🌟 Features

### 🤖 Intelligent AI Counsellor
- **Context-Aware**: Understands your GPA, field of study, budget, and goals
- **Action-Oriented**: Doesn't just talk - actually shortlists universities and creates tasks
- **Personalized Guidance**: Tailored recommendations based on your profile
- **Function Calling**: AI can execute actions like shortlisting, creating tasks, and analyzing profiles

### 🎨 Modern UI/UX
- **Dark Theme**: Beautiful, eye-friendly dark interface
- **Animated Backgrounds**: Floating gradient orbs and smooth transitions
- **Password Features**: Show/hide toggle with strength indicator
- **Responsive Design**: Works on all devices

### 🎯 Core Functionality
- **Stage-Based Flow**: Guided journey from onboarding to application
- **University Discovery**: Browse 500+ universities worldwide
- **Smart Matching**: Dream/Target/Safe classification
- **Application Tracking**: Monitor your application status
- **Admin Portal**: Manage applications and send notifications

---

## 🚀 Quick Start

### Prerequisites
- Python 3.9+
- Node.js 18+
- PostgreSQL (or use Neon DB)

### Backend Setup

```bash
# Navigate to backend
cd backend

# Create virtual environment
python -m venv .venv

# Activate virtual environment
# Windows:
.venv\Scripts\activate
# Mac/Linux:
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Set up environment variables
cp .env.example .env
# Edit .env with your credentials

# Run migrations
alembic upgrade head

# Start server
uvicorn app.main:app --reload --port 8000
```

### Frontend Setup

```bash
# Navigate to frontend
cd frontend

# Install dependencies
npm install

# Set up environment variables
cp .env.example .env.local
# Edit .env.local with your API URL

# Start development server
npm run dev
```

### Access the Application
- **Frontend**: http://localhost:3001
- **Backend API**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs

---

## 📁 Project Structure

```
Ai-Counsellor/
├── backend/                    # FastAPI Backend
│   ├── app/
│   │   ├── core/              # Core configurations
│   │   │   ├── config.py      # Settings and environment
│   │   │   ├── database.py    # Database connection
│   │   │   └── security.py    # JWT and password hashing
│   │   ├── models/            # SQLAlchemy models
│   │   │   ├── user.py        # User model
│   │   │   ├── profile.py     # Profile model
│   │   │   ├── university.py  # University model
│   │   │   ├── application.py # Application model
│   │   │   └── shortlist.py   # Shortlist model
│   │   ├── routers/           # API endpoints
│   │   │   ├── auth.py        # Authentication
│   │   │   ├── counsellor.py  # AI Counsellor
│   │   │   ├── universities.py # University CRUD
│   │   │   ├── applications.py # Application management
│   │   │   └── onboarding.py  # User onboarding
│   │   ├── schemas/           # Pydantic schemas
│   │   ├── services/          # Business logic
│   │   │   └── ai/            # AI services
│   │   │       ├── aiagent.py        # Main AI agent
│   │   │       ├── gemini_adapter.py # Gemini integration
│   │   │       └── action_executor.py # Action handlers
│   │   └── utils/             # Utilities
│   ├── .env                   # Environment variables (not in git)
│   ├── .gitignore            # Git ignore rules
│   └── requirements.txt       # Python dependencies
│
├── frontend/                  # Next.js Frontend
│   ├── app/                   # App router pages
│   │   ├── page.tsx          # Landing page
│   │   ├── auth/             # Authentication pages
│   │   │   ├── login/        # Login page
│   │   │   └── signup/       # Signup page
│   │   ├── dashboard/        # User dashboard
│   │   │   ├── page.tsx      # Dashboard home
│   │   │   ├── counsellor/   # AI Counsellor chat
│   │   │   ├── universities/ # University browser
│   │   │   └── applications/ # Application tracker
│   │   ├── admin/            # Admin portal
│   │   │   ├── login/        # Admin login
│   │   │   └── page.tsx      # Admin dashboard
│   │   └── onboarding/       # User onboarding
│   ├── components/           # Reusable components
│   │   └── ui/              # UI components
│   │       ├── PasswordInput.tsx  # Password with show/hide
│   │       ├── GlassCard.tsx      # Glassmorphism card
│   │       ├── AnimatedButton.tsx # Animated button
│   │       └── StatusBadge.tsx    # Status indicator
│   ├── lib/                  # Libraries and utilities
│   │   ├── api.ts           # Axios instance
│   │   └── constants.ts     # App constants
│   ├── styles/              # Global styles
│   │   └── globals.css      # Global CSS with dark theme
│   ├── .env.local           # Environment variables (not in git)
│   ├── .gitignore          # Git ignore rules
│   └── package.json        # Node dependencies
│
├── .gitignore              # Root git ignore
└── README.md              # This file
```

---

## 🔑 Key Files Explained

### Backend

#### Core Files
- **`app/main.py`**: FastAPI application entry point, CORS setup, router registration
- **`app/core/config.py`**: Environment variables and settings management
- **`app/core/database.py`**: PostgreSQL connection and session management
- **`app/core/security.py`**: JWT token creation, password hashing

#### AI Intelligence
- **`app/services/ai/aiagent.py`**: Main AI agent orchestrating Gemini and actions
- **`app/services/ai/gemini_adapter.py`**: Gemini API integration with function calling
- **`app/services/ai/action_executor.py`**: Executes AI actions (shortlist, tasks, etc.)
- **`app/services/ai/function_schemas.py`**: Function definitions for Gemini

#### API Endpoints
- **`app/routers/auth.py`**: Login, signup, admin login
- **`app/routers/counsellor.py`**: AI chat, profile analysis
- **`app/routers/universities.py`**: University CRUD operations
- **`app/routers/applications.py`**: Application management (user + admin)
- **`app/routers/onboarding.py`**: User profile setup

### Frontend

#### Pages
- **`app/page.tsx`**: Landing page with animations and features
- **`app/auth/login/page.tsx`**: Login with show/hide password
- **`app/auth/signup/page.tsx`**: Signup with password strength
- **`app/dashboard/page.tsx`**: User dashboard with stats
- **`app/dashboard/counsellor/page.tsx`**: AI chat interface
- **`app/dashboard/universities/page.tsx`**: University browser
- **`app/admin/page.tsx`**: Admin portal for managing applications

#### Components
- **`components/ui/PasswordInput.tsx`**: Reusable password field with toggle
- **`components/ui/GlassCard.tsx`**: Glassmorphism card component
- **`components/ui/AnimatedButton.tsx`**: Button with ripple effect
- **`components/ui/StatusBadge.tsx`**: Application status indicator

#### Utilities
- **`lib/api.ts`**: Axios instance with auth interceptors
- **`lib/constants.ts`**: App-wide constants and enums
- **`styles/globals.css`**: Dark theme CSS variables and utilities

---

## 🎨 Design System

### Color Palette
```css
--bg-primary: #0a0e27;      /* Dark navy */
--bg-secondary: #141b3d;    /* Lighter navy */
--bg-card: #1a2347;         /* Card background */

--accent-cyan: #06b6d4;     /* Primary accent */
--accent-purple: #a855f7;   /* Secondary accent */
--accent-pink: #ec4899;     /* Tertiary accent */

--success: #10b981;         /* Success green */
--warning: #f59e0b;         /* Warning orange */
--error: #ef4444;           /* Error red */
```

### Typography
- **Font**: System fonts for performance
- **Headings**: Bold, gradient text
- **Body**: Clean, readable white/gray

---

## 🔐 Environment Variables

### Backend (`.env`)
```env
DATABASE_URL=postgresql://user:pass@host/db
JWT_SECRET=your-secret-key
GEMINI_API_KEY=your-gemini-api-key
SMTP_HOST=smtp.gmail.com
SMTP_USER=your-email@gmail.com
SMTP_PASSWORD=your-app-password
```

### Frontend (`.env.local`)
```env
NEXT_PUBLIC_API_URL=http://localhost:8000
```

---

## 👥 User Credentials

### Test User
- **Email**: gokulyaso007@gmail.com
- **Password**: Gokul@1712

### Admin
- **Email**: admin@admin.in
- **Password**: Admin

---

## 🧪 Testing

### Test User Flow
1. Visit http://localhost:3001
2. Sign up or login
3. Complete onboarding
4. Chat with AI Counsellor
5. Browse universities
6. Apply to universities

### Test Admin Flow
1. Visit http://localhost:3001/admin/login
2. Login with admin credentials
3. View all applications
4. Approve/reject applications

---

## 🚀 Deployment

### Backend (Railway/Render)
```bash
# Build command
pip install -r requirements.txt

# Start command
uvicorn app.main:app --host 0.0.0.0 --port $PORT
```

### Frontend (Vercel)
```bash
# Build command
npm run build

# Output directory
.next
```

---

## 📊 API Documentation

Once the backend is running, visit:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

---

## 🎯 Key Features Implemented

### ✅ Intelligent AI
- Context-aware responses
- Function calling (shortlist, create tasks)
- Profile analysis
- University recommendations

### ✅ Modern UI
- Dark theme throughout
- Animated backgrounds
- Show/hide password
- Password strength indicator
- Responsive design

### ✅ Complete Flow
- Landing page
- Authentication
- Onboarding
- Dashboard
- AI Counsellor
- University browser
- Application tracking
- Admin portal

---

## 🐛 Known Issues

1. **Admin Login**: Requires PostgreSQL running (use Neon DB or local PostgreSQL)
2. **Function Calling**: May need Gemini API quota

---

## 📝 License

MIT License - feel free to use this project for learning and development.

---

## 🙏 Acknowledgments

- **Gemini AI**: For intelligent counselling
- **FastAPI**: For fast, modern backend
- **Next.js**: For powerful frontend framework
- **Tailwind CSS**: For utility-first styling

---

## 📧 Contact

For questions or support, reach out to the development team.

---

**Built with ❤️ for the Hackathon**
