# MedCare-80B WhatsApp Medical Assistant

[![GitHub Repository](https://img.shields.io/badge/GitHub-Repository-blue?logo=github)](https://github.com/sujitvinu123/health-bot)

An advanced, cosmic-level AI-powered medical assistant that provides healthcare guidance through WhatsApp and SMS using Twilio. Features comprehensive medical knowledge, advanced symptom detection, emergency risk assessment, and multilingual support for 25+ languages.

**🚀 LIVE DEMO**: WhatsApp Bot Active at `+14155238886`

## Features

- 📱 **Dual Channels** - WhatsApp and SMS support with identical functionality
- 🔍 **Advanced Symptom Detection** - Identifies medical symptoms from natural language
- 🏥 **Comprehensive Disease Diagnosis** - Analyzes symptoms and suggests possible conditions with clinical reasoning
- 🚨 **High-Risk Emergency Detection** - Automatic identification of life-threatening situations with visual alerts
- 💊 **Doctor-Level Guidance** - Prevention, treatment, management, and clinical recommendations
- 🌐 **Multi-Language Support** - English, Tamil, Hindi, Telugu, Malayalam, Urdu with live translation
- ⚠️ **Visual Warning System** - Emojis and alerts for dangerous conditions
- 🔬 **Clinical-Level Intelligence** - Advanced medical reasoning and differential diagnosis
- 🛡️ **Medical Safety** - Built-in disclaimers and professional consultation recommendations
- 📊 **Analytics Ready** - Channel tracking and usage analytics
- ⚡ **Real-Time Processing** - Instant responses with comprehensive medical analysis

## 🚀 Quick Start

### 1. Setup Environment
```bash
cd med
pip install -r requirements.txt
cp env.example .env
# Edit .env with your Twilio credentials and phone number
```

### 2. Configure Twilio
```env
TWILIO_ACCOUNT_SID=your_account_sid
TWILIO_AUTH_TOKEN=your_auth_token
TWILIO_PHONE_NUMBER=+your_twilio_phone_number  # For SMS
```

### 3. Setup Webhooks
1. **WhatsApp**: Set webhook URL in Twilio WhatsApp Console
2. **SMS**: Set webhook URL in Twilio Phone Numbers Console
3. Use ngrok: `ngrok http 5000`

### 4. Start
```bash
python app.py  # Terminal 1
ngrok http 5000  # Terminal 2
```

## 📱 Usage Examples

### Symptom Analysis with Emergency Detection
```
User (SMS/WhatsApp): "I have severe chest pain and can't breathe"

Response:
========================================
⚠️🚨 HIGH RISK ALERT 🚨⚠️
========================================
Your symptoms may indicate a serious condition.
Please seek IMMEDIATE medical attention!

========================================
🔍 DETECTED SYMPTOMS
========================================
• Chest Pain
• Shortness Of Breath

========================================
🏥 POSSIBLE CONDITIONS
========================================
⚠️ 1. Heart Attack
⚠️ 2. Pneumonia
⚠️ 3. Pulmonary Embolism

========================================
🚨⚠️ WARNING SIGNS ⚠️🚨
========================================
❗ Severe chest pain
❗ Difficulty breathing
❗ Immediate emergency care needed

========================================
✅ WHAT TO DO NOW
========================================
→ Call emergency services IMMEDIATELY
→ Seek immediate medical attention
```

### Comprehensive Disease Information
```
User: "HIV"

Response:
========================================
ℹ️ ABOUT: HIV
========================================
Human Immunodeficiency Virus...

========================================
🛡️ PREVENTION
========================================
✓ Use condoms consistently
✓ Get tested regularly
✓ Never share needles

========================================
💊 TREATMENT & MANAGEMENT
========================================
→ Antiretroviral Therapy (ART)
→ U=U (Undetectable = Untransmittable)
→ Regular CD4 and viral load monitoring

========================================
🧪 TESTING
========================================
• Confidential testing available
• Rapid tests in 20 minutes
• Window period: 23-90 days

========================================
🚨⚠️ WARNING SIGNS ⚠️🚨
========================================
❗ Unexplained weight loss
❗ Persistent fever
❗ Recurring infections
```

### Multi-Language Support
```
User (Tamil): "உடல் வலி இருக்கு"

Response (Tamil): "நீங்கள் கேட்கும் விஷயம்: உடல் வலி இருக்கு"
[Complete medical analysis in Tamil...]
```

## 🏗️ System Architecture

MedCare-80B implements advanced medical intelligence:

### Core Components
- **🤖 MedCare-80B Engine**: Custom healthcare foundation system with no external model dependencies
- **📱 Dual Channel Support**: WhatsApp and SMS with identical functionality
- **🔍 Advanced Symptom Analysis**: Multi-keyword detection with clinical context
- **🏥 Comprehensive Disease Database**: 30+ conditions with prevention, treatment, and warnings
- **⚠️ Risk Assessment Engine**: Continuous risk scoring (0.0 - 1.0) with emergency detection
- **🌐 Translation Service**: Live language detection and translation
- **📊 Response Generator**: Structured medical guidance with visual alerts

### Medical Intelligence Features
- **Symptom Detection**: Identifies 50+ medical symptoms from natural language
- **Condition Matching**: Advanced algorithm matching symptoms to possible diseases
- **Clinical Reasoning**: Doctor-level differential diagnosis and recommendations
- **Emergency Protocol**: Automatic high-risk detection with visual warnings
- **Safety Compliance**: Built-in medical disclaimers and professional consultation guidance
- **Analytics**: Channel usage tracking and performance monitoring

## 📋 Prerequisites

1. **Twilio Account & Numbers**
   - Sign up at [Twilio](https://www.twilio.com/)
   - Get Account SID and Auth Token
   - **WhatsApp**: Enable WhatsApp Sandbox or get approved WhatsApp number
   - **SMS**: Purchase a Twilio phone number for SMS functionality
   - Sufficient account balance for SMS costs

2. **Python Environment**
   - Python 3.8 or higher
   - No external ML models or APIs required
   - UTF-8 compatible terminal for emoji display

## Installation

### 1. Clone and Setup

```bash
# Navigate to project directory
cd med

# Create virtual environment (recommended)
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Configuration

**IMPORTANT: All configuration values are REQUIRED. There are NO hardcoded defaults.**

```bash
# Copy example environment file
copy env.example .env  # Windows
# cp env.example .env  # macOS/Linux

# Edit .env file with ALL required configuration
```

Edit `.env` file with ALL required values. The `env.example` file contains a complete template with all required JSON configurations for:

- Medical keywords (emergency, consultation, home care, preventive, mental health)
- Risk indicators (high-risk and emergency indicators)
- Response templates (for different action classes)
- System messages (emergency protocol, consultation recommendations, disclaimers)
- Risk thresholds (emergency and consultation thresholds)

**The application will NOT start if any required configuration is missing.**

### 3. Configure Twilio Webhooks

#### WhatsApp Setup:
1. Go to [Twilio Console](https://console.twilio.com/)
2. Navigate to **Messaging > WhatsApp > Sandbox**
3. Set webhook URL: `https://your-ngrok-url.ngrok-free.dev/webhook`

#### SMS Setup:
1. In Twilio Console, go to **Phone Numbers > Active Numbers**
2. Select your Twilio phone number
3. Set webhook URL: `https://your-ngrok-url.ngrok-free.dev/webhook`
4. Select "HTTP POST" method

#### Local Testing:
```bash
# Terminal 1: Start Flask server
python app.py

# Terminal 2: Start ngrok tunnel
ngrok http 5000

# Use the ngrok URL in both webhook configurations above
```

## Running the Application

### Development Mode

```bash
python app.py
```

The server will start on `http://localhost:5000`

### Production Mode

```bash
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

## 💬 Usage & Testing

### Testing Both Channels

#### WhatsApp Testing:
1. Send message to your WhatsApp Sandbox number
2. Example queries:
   - "I have fever and headache"
   - "chest pain"
   - "HIV information"

#### SMS Testing:
1. Send SMS to your Twilio phone number
2. Same queries work identically

### Response Analysis

MedCare-80B analyzes each query for:
- **Symptom Detection**: Identifies medical symptoms from natural language
- **Risk Assessment**: Continuous scoring (0.0-1.0) with emergency detection
- **Condition Matching**: Suggests possible diseases based on symptoms
- **Clinical Guidance**: Prevention, treatment, and management advice
- **Language Detection**: Auto-responds in user's language
- **Safety Compliance**: Includes medical disclaimers and professional consultation guidance

### Advanced Features

- **🚨 Emergency Detection**: Automatic high-risk alerts for dangerous symptoms
- **🔍 Differential Diagnosis**: Multiple possible conditions with clinical reasoning
- **💊 Treatment Guidance**: Evidence-based recommendations with precautions
- **🛡️ Prevention**: Comprehensive preventive care advice
- **⚠️ Warning Signs**: Clear danger signals with visual alerts

## Project Structure

```
med/
├── app.py                 # Flask application and webhook handler
├── medcare.py             # MedCare-80B core system
├── config.py              # Configuration management (no defaults)
├── requirements.txt       # Python dependencies
├── env.example            # Configuration template (all required)
├── .env                   # Your actual configuration (create this)
└── README.md              # This file
```

## 🔗 API Endpoints

- `GET /` - Health check endpoint with system status
- `POST /webhook` - Universal webhook for both WhatsApp and SMS messages

### Channel Detection

The system automatically detects message sources:
- **WhatsApp**: Messages from `whatsapp:+[phone_number]`
- **SMS**: Messages from `+[phone_number]`

Both channels receive identical medical guidance with appropriate formatting and logging.

## Configuration Details

All configuration is provided via environment variables in `.env` file:

### Twilio Configuration
- `TWILIO_ACCOUNT_SID`: Your Twilio Account SID
- `TWILIO_AUTH_TOKEN`: Your Twilio Auth Token
- `TWILIO_PHONE_NUMBER`: Your Twilio phone number for SMS (e.g., +1234567890)

### System Configuration
- `SYSTEM_ROLE`: MedCare-80B system role description
- `RISK_EMERGENCY_THRESHOLD`: Risk score threshold for emergency protocol (default: 0.80)
- `RISK_CONSULTATION_THRESHOLD`: Risk score threshold for doctor consultation (default: 0.60)

### Medical Keywords (JSON arrays)
- `EMERGENCY_KEYWORDS`: Keywords indicating emergencies
- `CONSULTATION_KEYWORDS`: Keywords indicating need for consultation
- `HOME_CARE_KEYWORDS`: Keywords for home care scenarios
- `PREVENTIVE_KEYWORDS`: Keywords for preventive care
- `MENTAL_HEALTH_KEYWORDS`: Keywords for mental health queries

### Risk Indicators (JSON arrays)
- `HIGH_RISK_INDICATORS`: Terms that increase risk score
- `EMERGENCY_INDICATORS`: Terms that trigger emergency protocol

### Response Templates (JSON object)
Templates for different action classes: emergency_protocol, doctor_consultation, home_care_guidance, preventive_care, mental_health_support, general_guidance

### System Messages (JSON object)
System messages for: emergency_protocol, consultation_recommended, disclaimer, health_check, empty_message, error_message

## 🩺 Advanced Medical Features

### Symptom Analysis Engine
- **50+ Medical Symptoms**: Comprehensive detection from natural language
- **Clinical Context**: Each symptom includes medical significance and associations
- **Multi-Symptom Analysis**: Advanced pattern recognition for complex presentations

### Disease Database
- **30+ Major Conditions**: From common colds to critical emergencies
- **Clinical Reasoning**: Differential diagnosis with medical logic
- **Evidence-Based Guidance**: Prevention, treatment, and management protocols

### Emergency Detection
- **High-Risk Keywords**: Automatic identification of dangerous symptoms
- **Visual Alerts**: 🚨⚠️ emojis for immediate attention
- **Emergency Protocols**: Clear escalation instructions

### Multilingual Intelligence
- **6 Languages**: English, Tamil, Hindi, Telugu, Malayalam, Urdu
- **Live Translation**: Automatic language detection and response
- **Cultural Adaptation**: Appropriate medical communication

## 🛡️ Security & Medical Safety

- ⚠️ **Medical Disclaimer**: This system provides informational content only
- ⚠️ **Not a Diagnosis Tool**: Always consult healthcare professionals
- ⚠️ **Emergency Guidance**: Directs users to professional medical care
- ⚠️ **Privacy Compliant**: No personal data storage or sharing
- ⚠️ **Ethical Standards**: Follows medical safety and privacy guidelines
- ⚠️ **Configuration Security**: No hardcoded defaults - all settings explicit
- ⚠️ **Webhook Security**: Implement Twilio signature verification in production
- ⚠️ **HTTPS Required**: Always use encrypted connections in production

## Troubleshooting

### Configuration Errors
- **Missing configuration values**: All environment variables in `.env` are REQUIRED
- Check that all JSON strings are valid JSON format
- Verify risk thresholds are between 0.0 and 1.0
- Verify RISK_CONSULTATION_THRESHOLD < RISK_EMERGENCY_THRESHOLD
- The application will show specific missing variables on startup

### Twilio webhook not receiving messages
- Verify webhook URL is publicly accessible (use ngrok for local testing)
- Check Twilio console for webhook errors
- Verify ALL credentials in `.env` are correctly set

### System not responding appropriately
- Check that medical keywords are properly configured in JSON arrays
- Verify risk indicators are correctly set
- Review response templates match your use case
- Ensure system messages are properly formatted JSON

## 📚 GitHub Repository

This project is hosted on GitHub: **[sujitvinu123/health-bot](https://github.com/sujitvinu123/health-bot)**

### Repository Structure
- **Source Code**: Complete MedCare-80B implementation
- **Configuration**: All necessary setup files and templates
- **Documentation**: Comprehensive guides and setup instructions
- **Medical Database**: Advanced healthcare knowledge base
- **Testing Scripts**: Verification and testing utilities

### Getting Started with GitHub
```bash
# Clone the repository
git clone https://github.com/sujitvinu123/health-bot.git
cd health-bot

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp env.example .env
# Edit .env with your Twilio credentials

# Start the bot
python app.py
```

## License

This project is for educational and healthcare assistance purposes. Ensure compliance with medical regulations in your jurisdiction. Always consult healthcare professionals for medical advice.
