@echo off
echo ===================================================
echo Starting AgriPulse 2.0 Backend (FastAPI Engine)...
echo ===================================================
cd backend
python -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
pause
