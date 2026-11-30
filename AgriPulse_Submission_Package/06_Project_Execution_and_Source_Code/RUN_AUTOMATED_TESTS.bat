@echo off
echo ===================================================
echo Running AgriPulse 2.0 Automated Verification Tests...
echo ===================================================
pytest backend/tests/ -v
pause
