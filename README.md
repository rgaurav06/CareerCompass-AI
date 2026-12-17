# CareerCompass AI

CareerCompass AI is an intelligent resume analysis and career recommendation
system designed to help users understand their career opportunities based on
their resume, skills, career readiness, and current job-market information.

## Features

- User Registration and Login
- JWT Authentication
- Resume Upload
- Resume Text Extraction
- Skill Extraction
- ATS Analysis
- Career Prediction
- Skill Gap Analysis
- Career Readiness Assessment
- Personalized Learning Roadmap
- Job Recommendations
- Job Description Analysis
- Resume Improvement Suggestions
- Career-Specific Resume Rewriting
- PDF/DOCX Resume Generation
- Live Job Market Analysis

## Technology Stack

### Frontend
- React.js
- JavaScript
- Axios
- React Router
- CSS/Tailwind CSS

### Backend
- Python
- FastAPI
- SQLAlchemy
- Pydantic
- JWT Authentication
- Passlib/Bcrypt

### Database
- SQLAlchemy-based database layer

### External API
- Adzuna Job Search API

## Project Structure

```text
CareerCompass-AI/
│
├── backend/
│   └── app/
│
├── frontend/
│   └── src/
│
├── .gitignore
└── README.md
```

## Local setup on Windows

Use Python 3.13 and Node 22.20. Extract the ZIP and open two PowerShell terminals at the project root. In the first run

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe smoke.py
.\.venv\Scripts\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

In the second run

```powershell
cd frontend
npm.cmd ci
npm.cmd run dev
```

Open http://localhost:5173 and register. API documentation is at http://127.0.0.1:8000/docs.
Use a text PDF or DOCX up to 5 MiB. Local SQLite data lives in backend/career.db.
With no SECRET_KEY, restarting the API signs users out. Copy backend/.env.example to backend/.env for persistent settings. Generate a private key with python -c "import secrets; print(secrets.token_urlsafe(48))".
Keep keys on the backend. Configure Adzuna for live jobs and YouTube Data API for video lookups. Restart after configuration.

## Deployment checklist

Run from backend with requirements installed. Set APP_ENV=production, a private random SECRET_KEY of at least 32 characters, DATABASE_URL (postgresql+psycopg2://user:password@host/database with TLS configured), and CORS_ORIGINS (comma-separated exact HTTPS frontend origins without trailing slashes). Use a new database with table creation privileges. Startup creates missing tables and does not migrate existing schemas. Back up before changes.
Mount private persistent storage at backend/uploads. Run python -m uvicorn app.main:app --host 0.0.0.0 --port 8000 behind HTTPS. Check GET / and restrict request sizes at the proxy.
In frontend set VITE_API_URL to the public HTTPS API origin before npm ci and npm run build. Serve dist with an index.html fallback for React Router. Check registration, upload, history and downloads after deployment.

## Audit of caddbed

The original project had no environment templates or deployment pipeline. Its two backend test scripts checked environment presence and manually called a live provider. Run smoke.py independently with assertions enabled for isolated verification. It creates temporary users and a DOCX and checks authentication, parsing, skills, ATS, prediction, gaps, roadmap, recommendations, dashboard, history, PDF report and cross-account report denial. It checks responses, not recommendation quality.
Verified locally with pip check, smoke.py, npm run lint and npm run build. Vite warns about a roughly 700 kB main bundle. Starlette warns about future TestClient changes.
Still unverified are PostgreSQL, live providers, browser interactions, PDF input, profile edits, job description matching, rewritten exports and hosting. Before public use review upload content validation, rate limiting, retention of personal data and database migrations. The archive excludes an unrelated PDF in the logo directory.
