@echo off
echo Starting Resume-JD Analyzer Backend Server...
echo.
cd /d "%~dp0backend"
echo Current directory: %CD%
echo.
echo Starting server on http://127.0.0.1:8003
echo Press Ctrl+C to stop the server
echo.
python working_main.py
pause
