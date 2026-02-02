@echo off
echo Starting Resume-JD Analyzer Frontend...
echo.
cd /d "%~dp0frontend"
echo Current directory: %CD%
echo.
echo Starting frontend server on http://127.0.0.1:5500
echo Press Ctrl+C to stop the server
echo.
python -m http.server 5500
pause
