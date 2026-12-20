@echo off
REM Builds a standalone Windows .exe with the project icon
pip install pyinstaller
pyinstaller --onefile --name StudentManagementSystem --icon assets\icon.ico main.py
echo.
echo Done! Your exe is in the "dist" folder.
pause
