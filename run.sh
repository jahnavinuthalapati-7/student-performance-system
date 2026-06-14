#!/bin/bash

# Student Performance Prediction System - Mac/Linux Startup Script

echo ""
echo "========================================================================"
echo "  STUDENT PERFORMANCE PREDICTION SYSTEM"
echo "  Initializing and starting the application..."
echo "========================================================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null
then
    echo "ERROR: Python3 is not installed"
    echo "Please install Python 3.7 or higher"
    echo ""
    exit 1
fi

echo "Python version:"
python3 --version
echo ""

echo "Step 1: Installing dependencies..."
echo ""
pip3 install -r requirements.txt

if [ $? -ne 0 ]; then
    echo ""
    echo "ERROR: Failed to install dependencies"
    echo ""
    exit 1
fi

echo ""
echo "Step 2: Starting Student Performance Prediction System..."
echo ""

python3 main.py
