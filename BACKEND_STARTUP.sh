#!/bin/bash

echo "======================================================================"
echo "  🚀 STARTING INSURANCE FRAUD DETECTION BACKEND API"
echo "======================================================================"
echo ""

# Get directory
PROJECT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

echo "📁 Project directory: $PROJECT_DIR"
echo ""

# Change to project
cd "$PROJECT_DIR"

# Activate virtual environment
echo "✅ Activating virtual environment..."
source venv/bin/activate

echo ""
echo "======================================================================"
echo "  🎯 STARTING FASTAPI SERVER"
echo "======================================================================"
echo ""
echo "Backend will run on: http://localhost:8000"
echo "API Docs: http://localhost:8000/docs"
echo "Press Ctrl+C to stop"
echo ""

# Start the backend
python scripts/start_api.py
