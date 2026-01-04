# Twilio Webhook Configuration Guide

## ⚠️ IMPORTANT: Correct Webhook URL

Your Twilio webhook URL **MUST** end with `/webhook`

### ✅ CORRECT Format:
```
https://your-ngrok-url.ngrok-free.app/webhook
```

### ❌ WRONG Format:
```
https://your-ngrok-url.ngrok-free.app/
https://your-ngrok-url.ngrok-free.app
```

## Step-by-Step Configuration

1. **Get your ngrok URL**
   - Start ngrok: `ngrok http 5000`
   - Copy the HTTPS URL (e.g., `https://xxxx-xx-xx-xx-xx.ngrok-free.app`)

2. **Go to Twilio Console**
   - Visit: https://console.twilio.com/
   - Navigate to: **Messaging** → **Try it out** → **Send a WhatsApp message**
   - OR: **Messaging** → **Settings** → **WhatsApp Sandbox**

3. **Set the Webhook URL**
   - In "When a message comes in" field, enter:
     ```
     https://your-ngrok-url.ngrok-free.app/webhook
     ```
   - **IMPORTANT**: Make sure `/webhook` is at the end!
   - Set HTTP method to: **POST**
   - Click **Save**

4. **Test**
   - Send a WhatsApp message to your Twilio number
   - Check your Flask app logs for incoming requests
   - You should see POST requests to `/webhook` (not `/`)

## Troubleshooting

### Error: 405 Method Not Allowed
- **Cause**: Webhook URL is pointing to `/` instead of `/webhook`
- **Fix**: Update webhook URL to include `/webhook` at the end

### Error: 404 Not Found
- **Cause**: Webhook URL is incorrect or ngrok tunnel is down
- **Fix**: Verify ngrok is running and URL is correct

### No response from bot
- Check Flask app logs for errors
- Verify ngrok tunnel is active
- Check Twilio webhook logs in console

