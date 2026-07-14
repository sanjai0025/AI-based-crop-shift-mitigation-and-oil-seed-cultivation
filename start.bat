@echo off
echo ============================================
echo   CropShift AI Platform - Startup Script
echo ============================================
echo.

echo NOTE: Make sure MySQL Workbench is running and cropshift_db exists.
echo.
echo [1/3] Starting Python AI Service...
start "AI Service" cmd /k "cd ai-service && pip install -r requirements.txt -q && python app.py"
timeout /t 3 /nobreak > nul

echo [2/3] Starting Spring Boot Backend...
start "Backend" cmd /k "cd backend && mvn spring-boot:run"
timeout /t 5 /nobreak > nul

echo [3/3] Starting React Frontend...
start "Frontend" cmd /k "cd frontend && npm start"

echo.
echo ============================================
echo   All services starting...
echo   Frontend:  http://localhost:3000
echo   Backend:   http://localhost:8080
echo   AI Service: http://localhost:5000
echo ============================================
echo.
echo Demo Login: demo@cropshift.com / farmer123
pause
