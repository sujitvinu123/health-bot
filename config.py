import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    """Configuration class for MedCare-80B WhatsApp Medical Bot - No hardcoded defaults"""
    
    # Twilio settings (required)
    TWILIO_ACCOUNT_SID = os.getenv('TWILIO_ACCOUNT_SID')
    TWILIO_AUTH_TOKEN = os.getenv('TWILIO_AUTH_TOKEN')
    TWILIO_PHONE_NUMBER = os.getenv('TWILIO_PHONE_NUMBER')  # For SMS functionality
    
    # MedCare-80B System Configuration (required)
    SYSTEM_ROLE = os.getenv('SYSTEM_ROLE')
    RISK_EMERGENCY_THRESHOLD = float(os.getenv('RISK_EMERGENCY_THRESHOLD'))
    RISK_CONSULTATION_THRESHOLD = float(os.getenv('RISK_CONSULTATION_THRESHOLD'))
    
    # Medical Keywords and Indicators (required - JSON strings)
    EMERGENCY_KEYWORDS = os.getenv('EMERGENCY_KEYWORDS')
    CONSULTATION_KEYWORDS = os.getenv('CONSULTATION_KEYWORDS')
    HOME_CARE_KEYWORDS = os.getenv('HOME_CARE_KEYWORDS')
    PREVENTIVE_KEYWORDS = os.getenv('PREVENTIVE_KEYWORDS')
    MENTAL_HEALTH_KEYWORDS = os.getenv('MENTAL_HEALTH_KEYWORDS')
    HIGH_RISK_INDICATORS = os.getenv('HIGH_RISK_INDICATORS')
    EMERGENCY_INDICATORS = os.getenv('EMERGENCY_INDICATORS')
    
    # Risk Calculation Configuration (required - JSON strings)
    INTENT_RISK_MAP = os.getenv('INTENT_RISK_MAP')
    HIGH_RISK_INCREMENT = os.getenv('HIGH_RISK_INCREMENT')
    EMERGENCY_RISK_VALUE = os.getenv('EMERGENCY_RISK_VALUE')
    
    # Advanced Medical Knowledge System Configuration (required - JSON strings)
    MEDICAL_KNOWLEDGE_BASE = os.getenv('MEDICAL_KNOWLEDGE_BASE')
    CLINICAL_PROTOCOLS = os.getenv('CLINICAL_PROTOCOLS')
    SYMPTOM_PATTERNS = os.getenv('SYMPTOM_PATTERNS')
    RISK_ASSESSMENT_RULES = os.getenv('RISK_ASSESSMENT_RULES')
    TREATMENT_GUIDELINES = os.getenv('TREATMENT_GUIDELINES')
    URGENCY_LEVELS = os.getenv('URGENCY_LEVELS')
    MULTILINGUAL_CONTENT = os.getenv('MULTILINGUAL_CONTENT')
    
    # System Messages (required - JSON string)
    SYSTEM_MESSAGES = os.getenv('SYSTEM_MESSAGES')
    
    # Action Class Mapping (required - JSON string)
    ACTION_CLASS_MAPPING = os.getenv('ACTION_CLASS_MAPPING')
    
    # Language Detection (required - JSON string)
    LANGUAGE_PATTERNS = os.getenv('LANGUAGE_PATTERNS')
    
    # Confidence Calculation (required - JSON string)
    CONFIDENCE_CALCULATION = os.getenv('CONFIDENCE_CALCULATION')
    
    # Translation Service (required)
    TRANSLATION_ENABLED = os.getenv('TRANSLATION_ENABLED', 'true')
    
    # Server settings (required)
    _PORT = os.getenv('PORT')
    _DEBUG = os.getenv('DEBUG')
    
    try:
        PORT = int(_PORT) if _PORT else 5000
    except (ValueError, TypeError):
        PORT = 5000
    
    DEBUG = (_DEBUG and _DEBUG.lower() == 'true') if _DEBUG else False
    
    @staticmethod
    def validate():
        """Validate that all required configuration is present - no defaults allowed"""
        required_vars = [
            'TWILIO_ACCOUNT_SID',
            'TWILIO_AUTH_TOKEN',
            'TWILIO_PHONE_NUMBER',
            'SYSTEM_ROLE',
            'RISK_EMERGENCY_THRESHOLD',
            'RISK_CONSULTATION_THRESHOLD',
            'EMERGENCY_KEYWORDS',
            'CONSULTATION_KEYWORDS',
            'HOME_CARE_KEYWORDS',
            'PREVENTIVE_KEYWORDS',
            'MENTAL_HEALTH_KEYWORDS',
            'HIGH_RISK_INDICATORS',
            'EMERGENCY_INDICATORS',
            'INTENT_RISK_MAP',
            'HIGH_RISK_INCREMENT',
            'EMERGENCY_RISK_VALUE',
            'MEDICAL_KNOWLEDGE_BASE',
            'CLINICAL_PROTOCOLS',
            'SYMPTOM_PATTERNS',
            'RISK_ASSESSMENT_RULES',
            'TREATMENT_GUIDELINES',
            'URGENCY_LEVELS',
            'MULTILINGUAL_CONTENT',
            'SYSTEM_MESSAGES',
            'ACTION_CLASS_MAPPING',
            'LANGUAGE_PATTERNS',
            'CONFIDENCE_CALCULATION',
            'PORT',
            'DEBUG'
        ]
        
        missing = []
        for var in required_vars:
            value = os.getenv(var)
            if value is None or value.strip() == '':
                missing.append(var)
        
        if missing:
            raise ValueError(
                f"Missing required environment variables (no defaults allowed): {', '.join(missing)}\n"
                f"Please set all required variables in your .env file."
            )
        
        # Validate numeric values
        try:
            float(os.getenv('RISK_EMERGENCY_THRESHOLD'))
            float(os.getenv('RISK_CONSULTATION_THRESHOLD'))
            float(os.getenv('HIGH_RISK_INCREMENT'))
            float(os.getenv('EMERGENCY_RISK_VALUE'))
            int(os.getenv('PORT'))
        except (ValueError, TypeError) as e:
            raise ValueError(f"Invalid numeric configuration value: {str(e)}")
        
        # Validate risk thresholds are in valid range
        emergency_thresh = float(os.getenv('RISK_EMERGENCY_THRESHOLD'))
        consultation_thresh = float(os.getenv('RISK_CONSULTATION_THRESHOLD'))
        if not (0.0 <= emergency_thresh <= 1.0) or not (0.0 <= consultation_thresh <= 1.0):
            raise ValueError("Risk thresholds must be between 0.0 and 1.0")
        if consultation_thresh >= emergency_thresh:
            raise ValueError("RISK_CONSULTATION_THRESHOLD must be less than RISK_EMERGENCY_THRESHOLD")
        
        # Validate JSON strings
        import json
        json_vars = [
            'EMERGENCY_KEYWORDS',
            'CONSULTATION_KEYWORDS',
            'HOME_CARE_KEYWORDS',
            'PREVENTIVE_KEYWORDS',
            'MENTAL_HEALTH_KEYWORDS',
            'HIGH_RISK_INDICATORS',
            'EMERGENCY_INDICATORS',
            'INTENT_RISK_MAP',
            'MEDICAL_KNOWLEDGE_BASE',
            'CLINICAL_PROTOCOLS',
            'SYMPTOM_PATTERNS',
            'RISK_ASSESSMENT_RULES',
            'TREATMENT_GUIDELINES',
            'URGENCY_LEVELS',
            'MULTILINGUAL_CONTENT',
            'SYSTEM_MESSAGES',
            'ACTION_CLASS_MAPPING',
            'LANGUAGE_PATTERNS',
            'CONFIDENCE_CALCULATION'
        ]
        for var in json_vars:
            try:
                json.loads(os.getenv(var))
            except json.JSONDecodeError as e:
                raise ValueError(f"Invalid JSON in {var}: {str(e)}")
        
        return True
