#!/bin/bash

echo "🔍 Checking Python version..."

# Try python3.11, fallback to python3
if command -v python3.11 &> /dev/null
then
    PYTHON=python3.11
elif command -v python3.10 &> /dev/null
then
    PYTHON=python3.10
else
    PYTHON=python3
fi

echo "Using Python: $PYTHON"

# Check version
$PYTHON - <<EOF
import sys
if sys.version_info < (3,10):
    print("❌ Python 3.10+ required. Current:", sys.version)
    exit(1)
print("✅ Python version OK:", sys.version)
EOF

# Remove old venv
echo "🧹 Cleaning old environment..."
rm -rf venv

# Create venv
echo "📦 Creating virtual environment..."
$PYTHON -m venv venv

# Activate
echo "⚡ Activating environment..."
source venv/bin/activate

# Upgrade pip
pip install --upgrade pip

# Install dependencies
echo "📥 Installing dependencies..."
pip install -r requirements.txt

# Verify installs
echo "🔍 Verifying installation..."
pip show uvicorn > /dev/null || { echo "❌ uvicorn missing"; exit 1; }
pip show llama-index > /dev/null || { echo "❌ llama-index missing"; exit 1; }

echo "✅ Setup complete!"

# Run server
echo "🚀 Starting server..."
python -m uvicorn app.main:app --reload
