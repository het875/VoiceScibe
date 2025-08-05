#!/bin/bash

# VoiceScribe Launcher for Linux/macOS

echo "=========================================="
echo "  VoiceScribe - Voice-to-Text Book Writer"
echo "=========================================="
echo

# Change to script directory
cd "$(dirname "$0")"

# Check Python installation
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python 3 is not installed"
    echo "Please install Python 3.8 or higher"
    exit 1
fi

# Check Python version
python_version=$(python3 -c "import sys; print(f'{sys.version_info.major}.{sys.version_info.minor}')")
required_version="3.8"

if [ "$(printf '%s\n' "$required_version" "$python_version" | sort -V | head -n1)" != "$required_version" ]; then
    echo "ERROR: Python $required_version or higher is required"
    echo "Current version: $python_version"
    exit 1
fi

# Check if main.py exists
if [ ! -f "main.py" ]; then
    echo "ERROR: main.py not found"
    echo "Please ensure you are in the VoiceScribe directory"
    exit 1
fi

echo "Starting VoiceScribe..."
echo

# Run VoiceScribe
python3 main.py

echo
echo "VoiceScribe has been closed"
