@echo off
REM CV AI Analyzer - Quick Start Script for Windows

echo 🚀 Starting CV AI Analyzer...
echo.

REM Check if .env file exists
if not exist ".env" (
    echo ⚠️  Warning: .env file not found!
    echo Creating .env from env.example...
    copy env.example .env
    echo ✅ .env file created. Please edit it with your API keys before running the app.
    echo.
    echo Run: notepad .env
    echo Then run this script again.
    exit /b 1
)

REM Check if virtual environment exists
if not exist ".venv" (
    echo 📦 Creating virtual environment...
    uv venv
    echo.
)

REM Activate virtual environment and install dependencies
echo 📦 Installing dependencies...
call .venv\Scripts\activate
uv pip install -e .
echo.

REM Run the application
echo ▶️  Starting Streamlit application...
echo The app will open in your browser at http://localhost:8501
echo.
uv run streamlit run app.py
