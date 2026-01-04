@echo off
echo Stopping all ngrok processes...
taskkill /F /IM ngrok.exe 2>nul
if %errorlevel% equ 0 (
    echo Ngrok processes stopped successfully.
) else (
    echo No ngrok processes found or already stopped.
)
pause

