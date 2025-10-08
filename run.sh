#!/bin/bash

# CV AI Analyzer - Quick Start Script

echo "🚀 Starting CV AI Analyzer..."
echo ""

# Check if .env file exists
if [ ! -f ".env" ]; then
    echo "⚠️  Warning: .env file not found!"
    echo "Creating .env from env.example..."
    cp env.example .env
    echo "✅ .env file created. Please edit it with your API keys before running the app."
    echo ""
    echo "Run: nano .env"
    echo "Then run this script again."
    exit 1
fi

# Check if virtual environment exists
if [ ! -d ".venv" ]; then
    echo "📦 Creating virtual environment..."
    uv venv
    echo ""
fi

# Activate virtual environment and install dependencies
echo "📦 Installing dependencies..."
source .venv/bin/activate
uv pip install -e .
echo ""

# Run the application
echo "▶️  Starting Streamlit application..."
echo "The app will open in your browser at http://localhost:8501"
echo ""
uv run streamlit run app.py
