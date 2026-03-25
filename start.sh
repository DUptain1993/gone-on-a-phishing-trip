#!/bin/bash
# SocialFish Startup Script

echo "=========================================="
echo "   SocialFish v3.1 - Startup Script"
echo "=========================================="
echo ""

# Check for .env file
if [ ! -f ".env" ]; then
    echo "⚠️  Warning: .env file not found!"
    echo "   Creating from .env.example..."
    cp .env.example .env
    echo "✅ Created .env file"
    echo "⚠️  IMPORTANT: Edit .env and set:"
    echo "   - ADMIN_USERNAME"
    echo "   - ADMIN_PASSWORD"
    echo "   - SECRET_KEY"
    echo ""
    read -p "Press Enter to continue..."
fi

# Check Python version
PYTHON_VERSION=$(python3 --version 2>&1 | grep -oP '\d+\.\d+')
echo "🐍 Python version: $PYTHON_VERSION"

if (( $(echo "$PYTHON_VERSION < 3.8" | bc -l) )); then
    echo "❌ Error: Python 3.8+ required"
    exit 1
fi

# Check if running in production or development
if grep -q "FLASK_ENV=production" .env; then
    echo "🚀 Starting in PRODUCTION mode with Gunicorn..."
    echo ""
    
    # Check if gunicorn is installed
    if ! command -v gunicorn &> /dev/null; then
        echo "⚠️  Gunicorn not found. Installing..."
        pip3 install gunicorn --user
    fi
    
    echo "Starting server..."
    gunicorn -c gunicorn.conf.py SocialFish:app
else
    echo "🔧 Starting in DEVELOPMENT mode..."
    echo "⚠️  WARNING: Do NOT use in production!"
    echo ""
    python3 SocialFish.py
fi
