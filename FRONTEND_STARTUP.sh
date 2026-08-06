#!/bin/bash

echo "======================================================================"
echo "  🚀 STARTING INSURANCE FRAUD DETECTION FRONTEND"
echo "======================================================================"
echo ""

# Get directory
FRONTEND_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/frontend" && pwd)"
PROJECT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

echo "📁 Frontend directory: $FRONTEND_DIR"
echo ""

# Change to frontend
cd "$FRONTEND_DIR"

echo "✅ Installing dependencies (if needed)..."
npm install --silent

echo ""
echo "======================================================================"
echo "  🎯 STARTING REACT DEVELOPMENT SERVER"
echo "======================================================================"
echo ""
echo "Frontend will run on: http://localhost:3000"
echo "Press Ctrl+C to stop"
echo ""

# Start the frontend
npm start
