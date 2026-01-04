@echo off
echo ========================================
echo Starting ngrok Tunnel
echo ========================================
echo.
echo Creating tunnel to localhost:5000...
echo.
echo IMPORTANT: 
echo 1. Copy the HTTPS URL shown below (starts with https://)
echo 2. Use this URL in your Twilio webhook configuration
echo 3. Format: https://your-url.ngrok-free.app/webhook
echo.
echo Keep this window open!
echo.
ngrok http 5000
pause

