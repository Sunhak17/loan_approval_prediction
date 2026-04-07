@echo off
REM Quick Start Script for Loan Approval Website
REM This script starts both backend and frontend servers

echo.
echo ========================================
echo  Loan Approval Website - Quick Start
echo ========================================
echo.

REM Check if Python is installed
python --version > nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Python not found. Please install Python 3.8+
    pause
    exit /b 1
)

REM Check if Node is installed
node --version > nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Node.js not found. Please install Node.js 14+
    pause
    exit /b 1
)

echo ✓ Python and Node.js found
echo.

REM Start Backend
echo Starting Backend (Flask)...
start "Loan API Backend" cmd /k "cd backend && python api.py"
echo ✓ Backend started on http://localhost:5000
echo.

REM Wait a moment for backend to start
timeout /t 3 /nobreak

REM Start Frontend
echo Starting Frontend (React)...
start "Loan Frontend" cmd /k "cd frontend && npm start"
echo ✓ Frontend starting on http://localhost:3000
echo.

echo ========================================
echo  Servers are starting...
echo  Backend:  http://localhost:5000
echo  Frontend: http://localhost:3000
echo ========================================
echo.
echo Press Ctrl+C in each window to stop the servers
pause
