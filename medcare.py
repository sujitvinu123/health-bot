import json
import re
from typing import Dict, List, Tuple
from config import Config
from medical_knowledge import AdvancedMedicalKnowledgeSystem
from translation_service import AdvancedTranslationService
from simple_response_generator import SimpleResponseGenerator

class MedCare80B:
    """
    MedCare-80B: Custom healthcare foundation system
    Provides safe, accurate, compassionate healthcare guidance
    """
    
    def __init__(self):
        self.system_role = Config.SYSTEM_ROLE
        self.emergency_threshold = Config.RISK_EMERGENCY_THRESHOLD
        self.consultation_threshold = Config.RISK_CONSULTATION_THRESHOLD
        
        # Load intent risk mapping from config with error handling
        try:
            self.intent_risk_map = json.loads(Config.INTENT_RISK_MAP) if Config.INTENT_RISK_MAP else {}
        except (TypeError, json.JSONDecodeError):
            self.intent_risk_map = {}
        
        # Initialize advanced medical knowledge system
        self.knowledge_system = AdvancedMedicalKnowledgeSystem()
        
        # Initialize translation service for live translation
        self.translator = AdvancedTranslationService()
        
        # Initialize simple response generator for uneducated users
        self.simple_generator = SimpleResponseGenerator()
        
    def process_message(self, user_message: str, language: str = None, channel: str = 'WhatsApp') -> Dict:
        """
        Process user message through MedCare-80B decision loop
        Returns structured response with risk score, action class, and response
        Supports both WhatsApp and SMS channels
        """
        try:
            if not language:
                # Use advanced translation service for accurate language detection
                language = self.translator.detect_language(user_message)

            medical_intent = self._analyze_medical_intent(user_message)
            risk_score = self._calculate_risk_score(user_message, medical_intent)
            action_class = self._determine_action_class(risk_score, medical_intent)
            confidence = self._calculate_confidence(user_message, medical_intent)

            # Advanced medical analysis using knowledge system
            medical_analysis = self.knowledge_system.analyze_query(user_message, medical_intent, risk_score, language)

            # Generate SIMPLE response for uneducated users in their language
            # Uses plain language and live translation
            response_text = self.simple_generator.generate_simple_response(
                medical_analysis, user_message, risk_score, language, channel
            )

            # Ensure we have a meaningful response
            if not response_text or len(response_text.strip()) < 20:
                response_text = self._get_fallback_response(user_message, language, risk_score, channel)

            follow_ups = medical_analysis.get('recommendations', {}).get('follow_up', [])

            return {
                'medical_intent': medical_intent,
                'risk_score': risk_score,
                'action_class': action_class,
                'confidence': confidence,
                'response': response_text,
                'follow_up_actions': follow_ups,
                'language': language,
                'channel': channel,
                'safety_compliant': True
            }

        except Exception as e:
            print(f"[{channel}] Error in MedCare80B processing: {e}")
            import traceback
            traceback.print_exc()

            # Provide basic medical guidance even on error
            response_text = self._get_fallback_response(user_message, language or 'english', 0.2, channel)

            return {
                'medical_intent': 'general_concern',
                'risk_score': 0.2,
                'action_class': 'consultation',
                'confidence': 0.3,
                'response': response_text,
                'follow_up_actions': [],
                'language': language or 'english',
                'channel': channel,
                'safety_compliant': True,
                'error_occurred': True
            }

    def _get_fallback_response(self, user_message: str, language: str, risk_score: float, channel: str) -> str:
        """Generate a fallback response that acknowledges the user's language and provides basic guidance"""
        try:
            # Basic guidance in English first
            base_response = f"I understand you have a health concern. Please describe your symptoms in detail, and I'll provide medical guidance. For urgent issues, contact emergency services immediately."

            # Try to translate if language is not English
            if language and language != 'english':
                try:
                    translated = self.translator.translate(base_response, language, 'english')
                    if translated and translated != base_response:
                        return translated
                except Exception as e:
                    print(f"[{channel}] Translation failed in fallback: {e}")

            return base_response

        except Exception as e:
            print(f"[{channel}] Fallback response generation failed: {e}")
            return "Please describe your symptoms in detail for medical guidance. Contact emergency services for urgent issues."
    
    def _detect_language(self, text: str) -> str:
        """Detect language from text"""
        try:
            language_patterns = json.loads(Config.LANGUAGE_PATTERNS) if Config.LANGUAGE_PATTERNS else {}
        except (TypeError, json.JSONDecodeError):
            language_patterns = {}
        
        for lang, pattern in language_patterns.items():
            if lang != 'default' and re.search(pattern, text):
                return lang
        
        return language_patterns.get('default', 'english')
    
    def _analyze_medical_intent(self, message: str) -> Dict:
        """Analyze medical intent from user message"""
        message_lower = message.lower()
        
        # Load keywords with error handling
        try:
            emergency_keywords = json.loads(Config.EMERGENCY_KEYWORDS) if Config.EMERGENCY_KEYWORDS else []
        except (TypeError, json.JSONDecodeError):
            emergency_keywords = []
        
        try:
            consultation_keywords = json.loads(Config.CONSULTATION_KEYWORDS) if Config.CONSULTATION_KEYWORDS else []
        except (TypeError, json.JSONDecodeError):
            consultation_keywords = []
        
        try:
            home_care_keywords = json.loads(Config.HOME_CARE_KEYWORDS) if Config.HOME_CARE_KEYWORDS else []
        except (TypeError, json.JSONDecodeError):
            home_care_keywords = []
        
        try:
            preventive_keywords = json.loads(Config.PREVENTIVE_KEYWORDS) if Config.PREVENTIVE_KEYWORDS else []
        except (TypeError, json.JSONDecodeError):
            preventive_keywords = []
        
        try:
            mental_health_keywords = json.loads(Config.MENTAL_HEALTH_KEYWORDS) if Config.MENTAL_HEALTH_KEYWORDS else []
        except (TypeError, json.JSONDecodeError):
            mental_health_keywords = []
        
        intent_scores = {
            'emergency': self._count_keywords(message_lower, emergency_keywords),
            'consultation': self._count_keywords(message_lower, consultation_keywords),
            'home_care': self._count_keywords(message_lower, home_care_keywords),
            'preventive': self._count_keywords(message_lower, preventive_keywords),
            'mental_health': self._count_keywords(message_lower, mental_health_keywords),
            'general_doubt': 0
        }
        
        primary_intent = max(intent_scores, key=intent_scores.get)
        
        if intent_scores[primary_intent] == 0:
            primary_intent = 'general_doubt'
        
        try:
            confidence_calc = json.loads(Config.CONFIDENCE_CALCULATION) if Config.CONFIDENCE_CALCULATION else {}
        except (TypeError, json.JSONDecodeError):
            confidence_calc = {}
        
        confidence_divisor = confidence_calc.get('divisor', 5.0)
        default_confidence = confidence_calc.get('default', 0.3)
        
        if intent_scores[primary_intent] > 0:
            calculated_confidence = min(intent_scores[primary_intent] / confidence_divisor, 1.0)
        else:
            calculated_confidence = default_confidence
        
        return {
            'primary': primary_intent,
            'scores': intent_scores,
            'confidence': calculated_confidence
        }
    
    def _count_keywords(self, text: str, keywords: List[str]) -> int:
        """Count occurrences of keywords in text"""
        count = 0
        for keyword in keywords:
            if keyword.lower() in text:
                count += 1
        return count
    
    def _calculate_risk_score(self, message: str, medical_intent: Dict) -> float:
        """Calculate medical risk score (0.0 - 1.0)"""
        primary_intent = medical_intent['primary']
        risk = self.intent_risk_map.get(primary_intent, self.intent_risk_map.get('default', 0.3))
        
        message_lower = message.lower()
        
        try:
            high_risk_indicators = json.loads(Config.HIGH_RISK_INDICATORS) if Config.HIGH_RISK_INDICATORS else []
        except (TypeError, json.JSONDecodeError):
            high_risk_indicators = []
        
        try:
            high_risk_increment = float(Config.HIGH_RISK_INCREMENT) if Config.HIGH_RISK_INCREMENT else 0.2
        except (ValueError, TypeError):
            high_risk_increment = 0.2
        
        for indicator in high_risk_indicators:
            if indicator.lower() in message_lower:
                risk = min(risk + high_risk_increment, 1.0)
        
        try:
            emergency_indicators = json.loads(Config.EMERGENCY_INDICATORS) if Config.EMERGENCY_INDICATORS else []
        except (TypeError, json.JSONDecodeError):
            emergency_indicators = []
        
        try:
            emergency_risk = float(Config.EMERGENCY_RISK_VALUE) if Config.EMERGENCY_RISK_VALUE else 0.95
        except (ValueError, TypeError):
            emergency_risk = 0.95
        
        for indicator in emergency_indicators:
            if indicator.lower() in message_lower:
                risk = emergency_risk
                break
        
        return min(max(risk, 0.0), 1.0)
    
    def _determine_action_class(self, risk_score: float, medical_intent: Dict) -> str:
        """Determine action class based on risk score"""
        try:
            action_class_mapping = json.loads(Config.ACTION_CLASS_MAPPING) if Config.ACTION_CLASS_MAPPING else {}
        except (TypeError, json.JSONDecodeError):
            action_class_mapping = {}
        
        if risk_score >= self.emergency_threshold:
            return action_class_mapping.get('emergency', 'Emergency Protocol')
        elif risk_score >= self.consultation_threshold:
            return action_class_mapping.get('consultation', 'Doctor Consultation')
        elif medical_intent['primary'] == 'mental_health':
            return action_class_mapping.get('mental_health', 'Mental Health Support')
        elif medical_intent['primary'] == 'preventive':
            return action_class_mapping.get('preventive', 'Preventive Care')
        elif medical_intent['primary'] == 'home_care':
            return action_class_mapping.get('home_care', 'Home Care Guidance')
        else:
            return action_class_mapping.get('general', 'General Guidance')
    
    def _calculate_confidence(self, message: str, medical_intent: Dict) -> float:
        """Calculate confidence level in response"""
        confidence = medical_intent.get('confidence', 0.3)
        
        try:
            confidence_calc = json.loads(Config.CONFIDENCE_CALCULATION) if Config.CONFIDENCE_CALCULATION else {}
        except (TypeError, json.JSONDecodeError):
            confidence_calc = {}
        
        min_words_for_bonus = confidence_calc.get('min_words_for_bonus', 5)
        bonus_increment = confidence_calc.get('bonus_increment', 0.1)
        
        if len(message.split()) >= min_words_for_bonus:
            confidence = min(confidence + bonus_increment, 1.0)
        
        return min(max(confidence, 0.0), 1.0)
    
    def _add_safety_disclaimers(self, response_text: str, risk_score: float) -> str:
        """Add appropriate safety disclaimers based on risk assessment"""
        try:
            system_messages = json.loads(Config.SYSTEM_MESSAGES) if Config.SYSTEM_MESSAGES else {}
        except (TypeError, json.JSONDecodeError):
            system_messages = {}
        
        response_parts = [response_text]
        response_parts.append("")
        response_parts.append("=" * 50)
        
        if risk_score >= self.emergency_threshold:
            emergency_msg = system_messages.get('emergency_protocol')
            if emergency_msg:
                response_parts.append(emergency_msg)
        elif risk_score >= self.consultation_threshold:
            consultation_msg = system_messages.get('consultation_recommended')
            if consultation_msg:
                response_parts.append(consultation_msg)
        
        disclaimer = system_messages.get('disclaimer')
        if disclaimer:
            response_parts.append(disclaimer)
        
        return '\n'.join(response_parts)
