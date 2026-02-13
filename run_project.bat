@echo off
echo Starting Multi-Modal Fake Content Detection System...

:: Start Backend in a new window
start "Backend Server" cmd /k "cd backend && python -m pip install -r requirements.txt && python main.py"

:: Start Frontend in a new window
start "Frontend App" cmd /k "cd frontend && npm install && npm run dev"

echo.
echo Servers are starting in separate windows...
echo Backend will be at http://localhost:8000
echo Frontend will be at http://localhost:5173
echo.
pause
