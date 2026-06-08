#!/bin/bash
# Quick setup and run script for AI Quota Bar

set -e

cd "$(dirname "$0")"

# Create venv if needed
if [ ! -d ".venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv .venv
fi

# Activate and install
source .venv/bin/activate
pip install -q rumps

echo ""
echo "🤖 Starting AI Quota Bar..."
echo "   Look for the icon in your menu bar!"
echo ""
python app.py
