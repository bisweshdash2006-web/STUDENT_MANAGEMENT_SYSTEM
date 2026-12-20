#!/usr/bin/env bash
# Builds a standalone executable for Linux/macOS
cd "$(dirname "$0")"
pip install pyinstaller
pyinstaller --onefile --name StudentManagementSystem main.py
echo "Done! Your app is in the dist/ folder."
