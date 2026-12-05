README.md
# StudyPulse — Study & Goal Consistency Analytics Tracker

A full-stack beginner-friendly web application to log daily study sessions, track total study hours and session counts, monitor weekly targets, filter by subject, and review recent logs with persistent SQLite storage.

## Tech Stack
- **Backend:** Python, FastAPI, Uvicorn, SQLAlchemy
- **Database:** SQLite (`studypulse.db`)
- **Frontend:** HTML5, CSS3, Vanilla JavaScript

## Project Structure
STUDY PULSE/
├── BACKEND/
│   ├── main.py
│   └── studypulse.db
├── FRONTEND/
│   └── index.html
├── .gitignore
└── README.md

## How to Run Locally

1. **Start the Backend Server**
   cd BACKEND
   py -m uvicorn main:app --host 127.0.0.1 --port 8001

2. **Open the Frontend**
   - Open FRONTEND/index.html in your browser (or via Live Server).
   - Add, filter, and delete study logs directly from the dashboard.