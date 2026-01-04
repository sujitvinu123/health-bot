# Starting MedCare-80B Bot with ngrok

## Quick Start Instructions

### Step 1: Start the Flask Application

Open a terminal/command prompt and navigate to the project directory:

```bash
cd "C:\Users\Sujitvinu R R\OneDrive\Desktop\med"
```

Start the Flask application:

```bash
python app.py
```

You should see output like:
```
 * Running on http://0.0.0.0:5000
```

**Keep this terminal window open!**

### Step 2: Start ngrok (in a NEW terminal window)

Open a **new** terminal/command prompt window and run:

```bash
ngrok http 5000
```

You should see ngrok output showing:
- A forwarding URL like: `https://xxxx-xx-xx-xx-xx.ngrok-free.app -> http://localhost:5000`
- A web interface at: `http://127.0.0.1:4040`

**Copy the HTTPS URL** (it will look like: `https://xxxx-xx-xx-xx-xx.ngrok-free.app`)

**Keep this terminal window open too!**

### Step 3: Configure Twilio Webhook

1. Go to [Twilio Console](https://console.twilio.com/)
2. Navigate to **Messaging** → **Try it out** → **Send a WhatsApp message**
3. Or go to **Messaging** → **Settings** → **WhatsApp Sandbox**
4. In the webhook configuration, set:
   - **When a message comes in**: `https://your-ngrok-url.ngrok-free.app/webhook`
   - Method: `POST`
5. Save the configuration

### Step 4: Test Your Bot

1. Send a WhatsApp message to your Twilio WhatsApp number
2. The bot should respond with MedCare-80B medical assistance

## Important Notes

- **Keep both terminal windows open** (Flask app and ngrok)
- The ngrok URL changes each time you restart ngrok (unless you have a paid ngrok account)
- If you restart ngrok, you need to update the Twilio webhook URL
- For production, use a permanent domain instead of ngrok

## Troubleshooting

- **Flask app won't start**: Check that port 5000 is not in use
- **ngrok won't start**: Make sure ngrok is installed and authenticated
- **Webhook not receiving messages**: Verify the webhook URL in Twilio console matches your ngrok URL
- **Bot not responding**: Check both terminal windows for error messages

