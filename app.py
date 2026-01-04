from flask import Flask, request
from twilio.twiml.messaging_response import MessagingResponse
from config import Config
from medcare import MedCare80B

app = Flask(__name__)

# Initialize MedCare-80B system with error handling
try:
    medcare = MedCare80B()
    print("MedCare-80B system initialized successfully")
except Exception as e:
    print(f"Warning: MedCare-80B initialization error: {e}")
    import traceback
    traceback.print_exc()
    medcare = None  # Will be handled in webhook

# Validate configuration (non-blocking)
try:
    Config.validate()
except ValueError as e:
    print(f"Configuration Warning: {e}")
    print("System will continue with default/empty values")

@app.route('/', methods=['GET'])
def home():
    """Health check endpoint"""
    import json
    try:
        if Config.SYSTEM_MESSAGES:
            system_messages = json.loads(Config.SYSTEM_MESSAGES)
            return system_messages.get('health_check', system_messages.get('error_message', 'MedCare-80B System Running'))
        else:
            return 'MedCare-80B System Running'
    except (TypeError, json.JSONDecodeError):
        return 'MedCare-80B System Running'

@app.route('/webhook', methods=['POST'])
def webhook():
    """Handle incoming WhatsApp and SMS messages via Twilio webhook"""
    try:
        incoming_message = request.form.get('Body', '').strip()
        sender_phone = request.form.get('From', '')

        # Detect message channel
        if sender_phone.startswith('whatsapp:'):
            channel = 'WhatsApp'
            user_phone = sender_phone.replace('whatsapp:', '')
        else:
            channel = 'SMS'
            user_phone = sender_phone

        # Process the incoming message

        if not incoming_message:
            # Provide helpful message for empty messages
            if channel == 'WhatsApp':
                empty_response = "Hello! I'm here to help with your health concerns. Please send me your medical question or describe your symptoms, and I'll provide guidance."
            else:
                empty_response = "Hello! MedCare-80B health assistant here. Please send your medical question or describe symptoms for guidance."
            return str(create_response(empty_response))
        
        # Process through MedCare-80B system
        if medcare is None:
            # Provide medical guidance even if system not fully initialized
            if channel == 'WhatsApp':
                guidance = "I understand you have a health concern. Please describe your symptoms in detail, and I'll try to help. For urgent medical issues, please contact emergency services or see a doctor immediately."
            else:
                guidance = "MedCare-80B: I understand your health concern. Please describe symptoms in detail for guidance. Call emergency services for urgent issues."
            return str(create_response(guidance))

        try:
            # Process message through MedCare-80B system
            medcare_result = medcare.process_message(incoming_message, channel=channel)

            # Get response text
            response_text = medcare_result.get('response', '')

            # Ensure we have a response
            if not response_text or len(response_text.strip()) < 10:
                if channel == 'WhatsApp':
                    response_text = "I understand you have a health concern. Please describe your symptoms in more detail. For urgent medical issues, please contact emergency services immediately."
                else:
                    response_text = "MedCare-80B: Please describe your symptoms in detail for medical guidance. Call emergency services for urgent issues."

            # Create Twilio response
            response = create_response(response_text)
            return str(response)

        except Exception as inner_e:
            # Provide medical guidance instead of error
            if channel == 'WhatsApp':
                guidance = f"I understand you have a health concern about: {incoming_message[:50]}. Please describe your symptoms in more detail. For urgent medical issues, please contact emergency services or see a doctor immediately."
            else:
                guidance = f"MedCare-80B: Health concern noted. Please describe symptoms in detail. Call emergency services for urgent issues."
            return str(create_response(guidance))
        
    except Exception as e:
        # Always provide basic medical guidance instead of error message
        basic_response = "I understand you have a health concern. Please describe your symptoms in detail, and I'll try to help. For urgent medical issues, please contact emergency services or see a doctor immediately."
        try:
            response = create_response(basic_response)
            return str(response)
        except Exception as e2:
            # Ultimate fallback - simple text
            resp = MessagingResponse()
            resp.message(basic_response)
            return str(resp)

def create_response(message_text):
    """Create a Twilio MessagingResponse"""
    # WhatsApp/Twilio has message size limit (~1600 chars recommended)
    # Truncate if too long to ensure delivery
    MAX_LENGTH = 1500
    if len(message_text) > MAX_LENGTH:
        # Find a good breaking point
        truncated = message_text[:MAX_LENGTH]
        # Try to break at last complete sentence or newline
        last_newline = truncated.rfind('\n\n')
        if last_newline > MAX_LENGTH - 300:
            truncated = truncated[:last_newline]
        message_text = truncated + "\n\n(For more details, please ask follow-up questions)"
    
    resp = MessagingResponse()
    resp.message(message_text)
    return resp

def _get_system_message(key):
    """Get system message from configuration"""
    import json
    try:
        if Config.SYSTEM_MESSAGES:
            system_messages = json.loads(Config.SYSTEM_MESSAGES)
            return system_messages.get(key, system_messages.get('error_message', 'Error'))
        else:
            return 'Error'
    except (TypeError, json.JSONDecodeError):
        return 'Error'

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=Config.PORT, debug=Config.DEBUG)
