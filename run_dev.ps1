# PowerShell script to run both backend and frontend simultaneously
# Usage: .\run_dev.ps1

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Starting CBNI Development Environment" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Check if Python is available
try {
    $pythonVersion = python --version 2>&1
    Write-Host "[OK] Python found: $pythonVersion" -ForegroundColor Green
} catch {
    Write-Host "[ERROR] Python not found. Please install Python first." -ForegroundColor Red
    exit 1
}

# Check if Node.js is available
try {
    $nodeVersion = node --version 2>&1
    Write-Host "[OK] Node.js found: $nodeVersion" -ForegroundColor Green
} catch {
    Write-Host "[ERROR] Node.js not found. Please install Node.js first." -ForegroundColor Red
    exit 1
}

# Check if frontend dependencies are installed
if (-not (Test-Path "frontend-react\node_modules")) {
    Write-Host "[WARNING] Frontend dependencies not installed." -ForegroundColor Yellow
    Write-Host "Installing frontend dependencies..." -ForegroundColor Yellow
    Set-Location frontend-react
    npm install
    Set-Location ..
}

Write-Host ""
Write-Host "Starting Backend Server (Port 8000)..." -ForegroundColor Yellow
Write-Host "Starting Frontend Dev Server (Port 3000)..." -ForegroundColor Yellow
Write-Host ""
Write-Host "Backend API: http://localhost:8000" -ForegroundColor Cyan
Write-Host "Frontend App: http://localhost:3000" -ForegroundColor Cyan
Write-Host ""
Write-Host "Press Ctrl+C to stop both servers" -ForegroundColor Yellow
Write-Host ""

# Start backend in a new PowerShell window
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd '$PWD'; python server/app.py --local-only --port 8000"

# Wait a moment for backend to start
Start-Sleep -Seconds 2

# Start frontend in current window
Set-Location frontend-react
npm run dev

