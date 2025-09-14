#!/bin/bash
# DWipe GUI Launcher Script
# This script launches the DWipe GUI interface

cd "$(dirname "$0")"

echo "Starting DWipe GUI..."
echo "Note: This application requires administrative privileges for disk operations."

# Check if Python 3 is available
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 is not installed or not in PATH"
    exit 1
fi

# Launch the GUI
python3 dwipe_gui.py

echo "DWipe GUI closed."
