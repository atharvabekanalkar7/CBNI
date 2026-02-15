@echo off
REM Batch script to run both backend and frontend on Windows
REM Usage: run_dev.bat

echo ========================================
echo Starting CBNI Development Environment
echo ========================================
echo.

REM Check if frontend dependencies are installed
if not exist "frontend-react\node_modules" (
    echo [WARNING] Frontend dependencies not installed.
    echo Installing frontend dependencies...
    cd frontend-react
    call npm install
    cd ..
    echo.
)

echo Starting Backend Server (Port 8000)...
echo Starting Frontend Dev Server (Port 3000)...
echo.
echo Backend API: http://localhost:8000
echo Frontend App: http://localhost:3000
echo.
echo Press Ctrl+C to stop both servers
echo.

REM Start backend in a new window
start "CBNI Backend" cmd /k "python server/app.py --local-only --port 8000"

REM Wait a moment
timeout /t 2 /nobreak >nul

REM Start frontend in current window
cd frontend-react
call npm run dev

