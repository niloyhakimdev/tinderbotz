@echo off
title SocialBotz - Connected Chrome Launcher
echo ===================================================================
echo     🚀 Starting Connected Chrome with SocialBotz Dashboard
echo ===================================================================
echo.
echo [1] Launching Chrome on Port 9222 (Direct Attachment Mode)...
start "" chrome.exe --remote-debugging-port=9222 --user-data-dir="%LOCALAPPDATA%\Google\Chrome\User Data" "http://127.0.0.1:5000" "https://x.com" "https://www.instagram.com" "https://www.reddit.com"

timeout /t 2 >nul
echo [2] Starting SocialBotz Python Server...
python app.py
pause
