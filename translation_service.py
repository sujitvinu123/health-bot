"""
Advanced Live Translation Service
Government-grade translation system for medical responses
Supports real-time translation to multiple languages
"""
import json
import re
from typing import Dict, Optional
from config import Config

try:
    from deep_translator import GoogleTranslator
    TRANSLATION_AVAILABLE = True
except ImportError:
    TRANSLATION_AVAILABLE = False
    print("Warning: deep-translator not installed. Install with: pip install deep-translator")

class AdvancedTranslationService:
    """
    Advanced translation service with language detection and real-time translation
    Designed for government-level medical communication
    """
    
    # Extended Language code mapping (25+ languages)
    LANGUAGE_CODES = {
        # Indian Languages
        'english': 'en',
        'tamil': 'ta',
        'hindi': 'hi',
        'telugu': 'te',
        'malayalam': 'ml',
        'kannada': 'kn',
        'bengali': 'bn',
        'gujarati': 'gu',
        'marathi': 'mr',
        'punjabi': 'pa',
        'odia': 'or',
        'assamese': 'as',
        'urdu': 'ur',
        'sanskrit': 'sa',
        'konkani': 'kok',
        'nepali': 'ne',
        'sindhi': 'sd',
        'kashmiri': 'ks',

        # International Languages
        'spanish': 'es',
        'french': 'fr',
        'german': 'de',
        'italian': 'it',
        'portuguese': 'pt',
        'russian': 'ru',
        'arabic': 'ar',
        'chinese': 'zh-CN',
        'japanese': 'ja',
        'korean': 'ko',

        # Special mixes
        'tanglish': 'ta',  # Tamil + English mix
        'hinglish': 'hi',  # Hindi + English mix
        'manglish': 'ml',  # Malayalam + English mix
    }
    
    def __init__(self):
        self.translator = GoogleTranslator() if TRANSLATION_AVAILABLE else None
        translation_enabled = getattr(Config, 'TRANSLATION_ENABLED', 'true')
        self.enabled = TRANSLATION_AVAILABLE and translation_enabled.lower() == 'true'
        
    def detect_language(self, text: str) -> str:
        """Detect language of input text using multiple methods"""
        try:
            # First try the advanced pattern detection
            detected = self._detect_language_fallback(text)
            if detected and detected != 'english':
                return detected

            # Fallback: Try Google Translate detection if available
            if self.enabled and hasattr(self.translator, 'detect'):
                try:
                    google_result = self.translator.detect(text)
                    if google_result and hasattr(google_result, 'lang'):
                        detected_lang = google_result.lang
                        # Map Google language codes to our supported languages
                        lang_mapping = {
                            'ta': 'tamil', 'hi': 'hindi', 'te': 'telugu', 'ml': 'malayalam',
                            'kn': 'kannada', 'bn': 'bengali', 'gu': 'gujarati', 'mr': 'marathi',
                            'pa': 'punjabi', 'or': 'odia', 'ur': 'urdu', 'sa': 'sanskrit',
                            'as': 'assamese', 'ne': 'nepali', 'es': 'spanish', 'fr': 'french',
                            'de': 'german', 'it': 'italian', 'pt': 'portuguese', 'ru': 'russian',
                            'ar': 'arabic', 'zh': 'chinese', 'ja': 'japanese', 'ko': 'korean'
                        }
                        if detected_lang in lang_mapping:
                            return lang_mapping[detected_lang]
                except Exception as e:
                    print(f"Google detection failed: {e}")

            # Final fallback to pattern detection
            return self._detect_language_fallback(text)

        except Exception as e:
            print(f"Language detection error: {e}")
            return 'english'
    
    def _detect_language_fallback(self, text: str) -> str:
        """Robust language detection with multiple fallback methods"""
        if not text or not text.strip():
            return 'english'

        text_lower = text.lower().strip()

        # Method 1: Check for specific character patterns (most reliable)
        # Tamil (unique Tamil characters)
        if any(ord(c) in range(2944, 3072) for c in text):
            # Check for Tanglish (Tamil + English)
            english_indicators = ['i', 'have', 'pain', 'headache', 'fever', 'body', 'stomach', 'da', 'la', 'the', 'is', 'am']
            if any(word in text_lower.split() for word in english_indicators):
                return 'tanglish'
            return 'tamil'

        # Malayalam (unique Malayalam characters)
        if any(ord(c) in range(3328, 3456) for c in text):
            # Check for Manglish
            english_indicators = ['i', 'have', 'pain', 'headache', 'fever', 'body', 'the', 'is', 'am']
            if any(word in text_lower.split() for word in english_indicators):
                return 'manglish'
            return 'malayalam'

        # Kannada (unique Kannada characters)
        if any(ord(c) in range(3200, 3328) for c in text):
            return 'kannada'

        # Telugu (unique Telugu characters)
        if any(ord(c) in range(3072, 3200) for c in text):
            return 'telugu'

        # Gujarati (unique Gujarati characters)
        if any(ord(c) in range(2688, 2816) for c in text):
            return 'gujarati'

        # Punjabi (Gurmukhi)
        if any(ord(c) in range(2560, 2688) for c in text):
            return 'punjabi'

        # Bengali (unique Bengali characters)
        if any(ord(c) in range(2432, 2560) for c in text):
            return 'bengali'

        # Odia
        if any(ord(c) in range(2816, 2944) for c in text):
            return 'odia'

        # Hindi/Devanagari (most common)
        if any(ord(c) in range(2304, 2432) for c in text):
            # Check for Hinglish (Hindi + English)
            english_indicators = ['i', 'have', 'pain', 'headache', 'fever', 'body', 'stomach', 'hai', 'hai', 'the', 'is', 'am', 'main']
            if any(word in text_lower.split() for word in english_indicators):
                return 'hinglish'
            return 'hindi'

        # Arabic/Urdu
        if any(ord(c) in range(1536, 1792) for c in text):
            return 'urdu'

        # Method 2: Word-based detection for non-Unicode scripts
        # Spanish
        spanish_words = ['tengo', 'dolor', 'cabeza', 'cuerpo', 'fiebre', 'estoy', 'me duele', 'por favor', 'gracias']
        if any(word in text_lower for word in spanish_words):
            return 'spanish'

        # French
        french_words = ['j\'ai', 'mal', 'tête', 'corps', 'fièvre', 'suis', 'me fait', 's\'il vous plaît', 'merci']
        if any(word in text_lower for word in french_words):
            return 'french'

        # German
        german_words = ['ich habe', 'schmerzen', 'kopf', 'körper', 'fieber', 'bin', 'tut weh', 'bitte', 'danke']
        if any(word in text_lower for word in german_words):
            return 'german'

        # Italian
        italian_words = ['ho', 'dolore', 'testa', 'corpo', 'febbre', 'sono', 'mi fa', 'per favore', 'grazie']
        if any(word in text_lower for word in italian_words):
            return 'italian'

        # Portuguese
        portuguese_words = ['tenho', 'dor', 'cabeça', 'corpo', 'febre', 'estou', 'dói', 'por favor', 'obrigado']
        if any(word in text_lower for word in portuguese_words):
            return 'portuguese'

        # Russian (Cyrillic)
        if any(ord(c) in range(1040, 1104) for c in text):
            return 'russian'

        # Chinese
        if any(ord(c) in range(19968, 40960) for c in text):
            return 'chinese'

        # Japanese
        if any(ord(c) in range(12352, 12544) or ord(c) in range(12448, 12544) for c in text):
            return 'japanese'

        # Korean
        if any(ord(c) in range(44032, 55216) for c in text):
            return 'korean'

        # Method 3: Fallback to English
        return 'english'

        # Word-based detection for languages without unique scripts
        # Spanish words
        if re.search(r'\b(hola|gracias|por favor|como estas?|donde|que|como|si|no|muy|bien|muy bien)\b', text_lower):
            return 'spanish'
        # French words
        elif re.search(r'\b(bonjour|merci|s\'il vous plait|comment|ou|que|comme|oui|non|tres|bien)\b', text_lower):
            return 'french'
        # German words
        elif re.search(r'\b(hallo|danke|bitte|wie|wo|was|warum|ja|nein|sehr|gut)\b', text_lower):
            return 'german'
        # Italian words
        elif re.search(r'\b(ciao|grazie|per favore|come|dove|che|cosa|si|no|molto|bene)\b', text_lower):
            return 'italian'
        # Portuguese words
        elif re.search(r'\b(ola|obrigado|por favor|como|onde|que|o que|sim|nao|muito|bem)\b', text_lower):
            return 'portuguese'
        # Russian words
        elif re.search(r'\b(привет|спасибо|пожалуйста|как|где|что|да|нет|очень|хорошо)\b', text_lower):
            return 'russian'

        # Default to English for unrecognized languages
        return 'english'
    
    def translate(self, text: str, target_language: str, source_language: str = 'auto') -> str:
        """
        Translate text to target language
        Args:
            text: Text to translate
            target_language: Target language name (e.g., 'tamil', 'hindi')
            source_language: Source language ('auto' for auto-detect)
        Returns:
            Translated text
        """
        if not self.enabled or not self.translator:
            return text
        
        if target_language == 'english' or target_language not in self.LANGUAGE_CODES:
            return text
        
        try:
            target_code = self.LANGUAGE_CODES.get(target_language, 'en')
            source_code = 'auto' if source_language == 'auto' else self.LANGUAGE_CODES.get(source_language, 'en')
            
            translated = GoogleTranslator(source=source_code, target=target_code).translate(text)
            return translated if translated else text
        except Exception as e:
            print(f"Translation error: {e}")
            return text
    
    def translate_batch(self, texts: list, target_language: str, source_language: str = 'auto') -> list:
        """Translate multiple texts efficiently"""
        if not self.enabled:
            return texts
        
        return [self.translate(text, target_language, source_language) for text in texts]
    
    def simplify_medical_text(self, text: str, language: str = 'english') -> str:
        """
        Simplify medical text for uneducated users
        Converts complex medical terms to simple language
        """
        # Medical term simplifications (can be expanded)
        simplifications = {
            'clinical': 'medical',
            'diagnosis': 'finding out what is wrong',
            'symptom': 'sign or problem',
            'pathophysiology': 'what causes the problem',
            'epidemiology': 'how common it is',
            'treatment': 'what to do',
            'medication': 'medicine',
            'prescription': 'doctor\'s medicine order',
            'contraindication': 'when not to use',
            'side effect': 'unwanted effect',
            'adverse reaction': 'bad reaction',
            'dosage': 'how much to take',
            'dose': 'amount',
            'therapy': 'treatment',
            'syndrome': 'group of problems',
            'disorder': 'problem',
            'condition': 'health problem',
            'disease': 'sickness',
            'infection': 'germ sickness',
            'inflammation': 'swelling',
            'chronic': 'long-lasting',
            'acute': 'sudden',
            'evaluation': 'check-up',
            'assessment': 'checking',
            'examination': 'check-up',
            'diagnostic': 'to find out',
            'therapeutic': 'to treat',
            'prognosis': 'what will happen',
            'prevalence': 'how common',
            'incidence': 'how often it happens'
        }
        
        simplified = text
        for complex_term, simple_term in simplifications.items():
            simplified = simplified.replace(complex_term, simple_term)
            simplified = simplified.replace(complex_term.capitalize(), simple_term.capitalize())
            simplified = simplified.replace(complex_term.upper(), simple_term.upper())
        
        return simplified
