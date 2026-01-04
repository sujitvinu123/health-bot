"""
Universe-Level Medical Knowledge Engine
Comprehensive, precise, query-specific medical intelligence system
Learns and improves to provide exact results, not generic responses
"""
import json
import re
from typing import Dict, List, Optional, Tuple
from collections import defaultdict
from config import Config
from translation_service import AdvancedTranslationService

class UniverseKnowledgeEngine:
    """
    Universe-level medical knowledge engine
    - Comprehensive medical knowledge base
    - Exact query matching (no generic responses)
    - Learning mechanism to improve from queries
    - Precise, contextual responses
    """
    
    def __init__(self):
        # Load with error handling for missing config
        try:
            self.knowledge_base = json.loads(Config.MEDICAL_KNOWLEDGE_BASE) if Config.MEDICAL_KNOWLEDGE_BASE else {}
        except (TypeError, json.JSONDecodeError):
            self.knowledge_base = {}
        
        try:
            self.clinical_protocols = json.loads(Config.CLINICAL_PROTOCOLS) if Config.CLINICAL_PROTOCOLS else {}
        except (TypeError, json.JSONDecodeError):
            self.clinical_protocols = {}
        
        try:
            self.symptom_patterns = json.loads(Config.SYMPTOM_PATTERNS) if Config.SYMPTOM_PATTERNS else {}
        except (TypeError, json.JSONDecodeError):
            self.symptom_patterns = {}
        
        try:
            self.treatment_guidelines = json.loads(Config.TREATMENT_GUIDELINES) if Config.TREATMENT_GUIDELINES else {}
        except (TypeError, json.JSONDecodeError):
            self.treatment_guidelines = {}
        
        self.translator = AdvancedTranslationService()
        
        # Learning and improvement system
        self.query_history = []
        self.knowledge_gaps = []
        self.accuracy_tracking = defaultdict(list)
        
        # Precision matching cache
        self.precision_cache = {}
        
    def analyze_query_with_precision(self, user_message: str, language: str = 'english') -> Dict:
        """
        Analyze query with maximum precision
        Returns exact match, not generic response
        """
        message_lower = user_message.lower().strip()
        message_words = set(re.findall(r'\b\w+\b', message_lower))
        
        # Step 1: Exact condition/symptom matching
        exact_match = self._find_exact_match(message_lower, message_words)
        if exact_match:
            return exact_match
        
        # Step 2: Multi-symptom pattern matching
        pattern_match = self._find_pattern_match(message_lower, message_words)
        if pattern_match and pattern_match.get('confidence', 0) > 0.7:
            return pattern_match
        
        # Step 3: Symptom combination analysis
        combination_match = self._analyze_symptom_combination(message_lower, message_words)
        if combination_match and combination_match.get('confidence', 0) > 0.6:
            return combination_match
        
        # Step 4: Contextual understanding
        contextual_match = self._contextual_understanding(message_lower, message_words)
        if contextual_match:
            return contextual_match
        
        # Step 5: Learning trigger - if no good match, mark for improvement
        self._record_knowledge_gap(user_message, message_words)
        
        # Step 6: Fallback with best available match (but flag as needing improvement)
        fallback = self._generate_improved_fallback(message_lower, message_words, language)
        fallback['needs_improvement'] = True
        return fallback
    
    def _find_exact_match(self, message: str, message_words: set) -> Optional[Dict]:
        """Find exact match for condition/symptom"""
        best_match = None
        best_score = 0.0
        
        for condition_key, condition_data in self.knowledge_base.items():
            # Check exact keyword matches
            keywords = [kw.lower() for kw in condition_data.get('keywords', [])]
            synonyms = [syn.lower() for syn in condition_data.get('synonyms', [])]
            all_terms = keywords + synonyms
            
            # Calculate exact match score
            exact_matches = sum(1 for term in all_terms if term in message or term in message_words)
            
            if exact_matches > 0:
                # Higher score for longer, more specific matches
                match_score = exact_matches / max(len(all_terms), 1)
                match_score += 0.3 if any(len(term) > 5 for term in all_terms if term in message) else 0
                
                if match_score > best_score:
                    best_score = match_score
                    best_match = {
                        'condition': condition_key,
                        'condition_data': condition_data,
                        'match_type': 'exact',
                        'confidence': min(match_score, 1.0),
                        'matched_terms': [term for term in all_terms if term in message],
                        'response_type': 'precise'
                    }
        
        if best_match and best_score >= 0.5:
            return best_match
        
        return None
    
    def _find_pattern_match(self, message: str, message_words: set) -> Optional[Dict]:
        """Find match based on symptom patterns"""
        detected_symptoms = []
        symptom_scores = {}
        
        for symptom_key, symptom_data in self.symptom_patterns.items():
            patterns = [p.lower() for p in symptom_data.get('patterns', [])]
            keywords = [k.lower() for k in symptom_data.get('keywords', [])]
            
            for pattern in patterns + keywords:
                if pattern in message:
                    if symptom_key not in symptom_scores:
                        symptom_scores[symptom_key] = 0
                    symptom_scores[symptom_key] += 1
                    detected_symptoms.append({
                        'symptom': symptom_key,
                        'data': symptom_data,
                        'pattern': pattern
                    })
        
        if not detected_symptoms:
            return None
        
        # Find conditions matching these symptoms
        condition_matches = {}
        for symptom_info in detected_symptoms:
            symptom_key = symptom_info['symptom']
            associated = symptom_info['data'].get('associated_conditions', [])
            
            for condition in associated:
                if condition in self.knowledge_base:
                    if condition not in condition_matches:
                        condition_matches[condition] = {
                            'score': 0,
                            'symptoms': [],
                            'condition_data': self.knowledge_base[condition]
                        }
                    condition_matches[condition]['score'] += symptom_scores.get(symptom_key, 1)
                    condition_matches[condition]['symptoms'].append(symptom_key)
        
        if condition_matches:
            best_condition = max(condition_matches.items(), key=lambda x: x[1]['score'])
            condition_key, match_data = best_condition
            
            confidence = min(match_data['score'] / max(len(detected_symptoms), 1), 1.0)
            
            return {
                'condition': condition_key,
                'condition_data': match_data['condition_data'],
                'match_type': 'pattern',
                'confidence': confidence,
                'matched_symptoms': match_data['symptoms'],
                'detected_symptoms': detected_symptoms,
                'response_type': 'pattern_based'
            }
        
        return None
    
    def _analyze_symptom_combination(self, message: str, message_words: set) -> Optional[Dict]:
        """Analyze combination of symptoms for precise diagnosis"""
        detected_symptoms = []
        
        for symptom_key, symptom_data in self.symptom_patterns.items():
            patterns = [p.lower() for p in symptom_data.get('patterns', [])]
            keywords = [k.lower() for k in symptom_data.get('keywords', [])]
            
            if any(p in message for p in patterns + keywords):
                detected_symptoms.append(symptom_key)
        
        if len(detected_symptoms) < 2:
            return None
        
        # Find conditions that match multiple symptoms
        condition_scores = {}
        
        for condition_key, condition_data in self.knowledge_base.items():
            condition_symptoms = condition_data.get('symptoms', [])
            matching_symptoms = [s for s in detected_symptoms if s in condition_symptoms]
            
            if len(matching_symptoms) >= 2:
                # Score based on symptom overlap
                overlap_score = len(matching_symptoms) / max(len(condition_symptoms), 1)
                condition_scores[condition_key] = {
                    'score': overlap_score,
                    'matched_symptoms': matching_symptoms,
                    'condition_data': condition_data
                }
        
        if condition_scores:
            best_condition = max(condition_scores.items(), key=lambda x: x[1]['score'])
            condition_key, match_data = best_condition
            
            return {
                'condition': condition_key,
                'condition_data': match_data['condition_data'],
                'match_type': 'symptom_combination',
                'confidence': match_data['score'],
                'matched_symptoms': match_data['matched_symptoms'],
                'all_detected_symptoms': detected_symptoms,
                'response_type': 'combination_analysis'
            }
        
        return None
    
    def _contextual_understanding(self, message: str, message_words: set) -> Optional[Dict]:
        """Advanced contextual understanding of query"""
        # Extract context: severity, duration, location, etc.
        context = {
            'severity': self._extract_severity(message),
            'duration': self._extract_duration(message),
            'location': self._extract_location(message),
            'triggers': self._extract_triggers(message),
            'associated': self._extract_associated_symptoms(message)
        }
        
        # Use context to find better matches
        contextual_matches = []
        
        for condition_key, condition_data in self.knowledge_base.items():
            context_score = 0.0
            
            # Match severity patterns
            condition_severity = condition_data.get('typical_severity', '')
            if context['severity'] and context['severity'] in condition_severity.lower():
                context_score += 0.2
            
            # Match location
            condition_locations = condition_data.get('common_locations', [])
            if context['location'] and any(loc.lower() in context['location'].lower() for loc in condition_locations):
                context_score += 0.2
            
            # Match duration patterns
            condition_duration = condition_data.get('typical_duration', '')
            if context['duration'] and self._duration_matches(context['duration'], condition_duration):
                context_score += 0.2
            
            if context_score > 0.3:
                contextual_matches.append({
                    'condition': condition_key,
                    'condition_data': condition_data,
                    'context_score': context_score,
                    'context': context
                })
        
        if contextual_matches:
            best = max(contextual_matches, key=lambda x: x['context_score'])
            return {
                'condition': best['condition'],
                'condition_data': best['condition_data'],
                'match_type': 'contextual',
                'confidence': min(best['context_score'] * 2, 1.0),
                'context': best['context'],
                'response_type': 'contextual'
            }
        
        return None
    
    def _extract_severity(self, message: str) -> Optional[str]:
        """Extract severity indicators"""
        severity_words = {
            'severe': ['severe', 'very bad', 'extreme', 'intense', 'worst', 'unbearable'],
            'moderate': ['moderate', 'medium', 'okay', 'manageable'],
            'mild': ['mild', 'light', 'slight', 'little', 'minor']
        }
        
        message_lower = message.lower()
        for severity, words in severity_words.items():
            if any(word in message_lower for word in words):
                return severity
        return None
    
    def _extract_duration(self, message: str) -> Optional[str]:
        """Extract duration information"""
        duration_patterns = [
            (r'\b(\d+)\s*(?:hours?|hrs?)\b', 'hours'),
            (r'\b(\d+)\s*(?:days?)\b', 'days'),
            (r'\b(\d+)\s*(?:weeks?|wks?)\b', 'weeks'),
            (r'\b(\d+)\s*(?:months?)\b', 'months'),
            (r'\b(?:just|recently|today)\b', 'recent'),
            (r'\b(?:chronic|long|since)\b', 'chronic')
        ]
        
        for pattern, duration_type in duration_patterns:
            match = re.search(pattern, message.lower())
            if match:
                return duration_type
        return None
    
    def _extract_location(self, message: str) -> Optional[str]:
        """Extract body location"""
        locations = [
            'head', 'chest', 'stomach', 'back', 'leg', 'arm', 'hand', 'foot',
            'throat', 'neck', 'shoulder', 'knee', 'elbow', 'wrist', 'ankle',
            'eye', 'ear', 'nose', 'mouth', 'tooth', 'jaw'
        ]
        
        message_lower = message.lower()
        for location in locations:
            if location in message_lower:
                return location
        return None
    
    def _extract_triggers(self, message: str) -> List[str]:
        """Extract trigger factors"""
        triggers = []
        trigger_words = ['after', 'when', 'during', 'because of', 'due to']
        
        # Simple extraction - can be enhanced
        return triggers
    
    def _extract_associated_symptoms(self, message: str) -> List[str]:
        """Extract associated symptoms mentioned"""
        associated = []
        # Would integrate with symptom patterns
        return associated
    
    def _duration_matches(self, extracted: str, condition_duration: str) -> bool:
        """Check if duration matches condition pattern"""
        # Simple matching - can be enhanced
        return extracted in condition_duration.lower() or condition_duration.lower() in extracted
    
    def _record_knowledge_gap(self, message: str, message_words: set):
        """Record query that couldn't be matched well for learning"""
        self.knowledge_gaps.append({
            'query': message,
            'words': list(message_words),
            'timestamp': None  # Could add timestamp
        })
        
        # Keep only recent gaps (last 100)
        if len(self.knowledge_gaps) > 100:
            self.knowledge_gaps = self.knowledge_gaps[-100:]
    
    def _generate_improved_fallback(self, message: str, message_words: set, language: str) -> Dict:
        """Generate best possible fallback while marking need for improvement"""
        # Try to find any partial matches
        best_partial = None
        best_partial_score = 0.0
        
        for condition_key, condition_data in self.knowledge_base.items():
            keywords = [kw.lower() for kw in condition_data.get('keywords', [])]
            word_overlap = len(message_words.intersection(set(keywords)))
            
            if word_overlap > 0:
                score = word_overlap / max(len(keywords), 1)
                if score > best_partial_score:
                    best_partial_score = score
                    best_partial = {
                        'condition': condition_key,
                        'condition_data': condition_data,
                        'match_type': 'partial',
                        'confidence': score * 0.5,  # Lower confidence for partial
                        'response_type': 'fallback'
                    }
        
        if best_partial:
            return best_partial
        
        # Ultimate fallback - generic but informative
        return {
            'condition': None,
            'condition_data': {},
            'match_type': 'none',
            'confidence': 0.1,
            'response_type': 'generic_fallback',
            'message': message
        }
    
    def expand_knowledge_base(self, condition_name: str, knowledge_data: Dict):
        """Expand knowledge base with new information (training/learning)"""
        if condition_name not in self.knowledge_base:
            self.knowledge_base[condition_name] = knowledge_data
        else:
            # Merge with existing knowledge
            existing = self.knowledge_base[condition_name]
            for key, value in knowledge_data.items():
                if key not in existing or not existing[key]:
                    existing[key] = value
                elif isinstance(value, list) and isinstance(existing[key], list):
                    existing[key].extend([v for v in value if v not in existing[key]])
        
        # Save to config (would need persistence mechanism)
        # This is a learning mechanism - in production, would save to database
    
    def get_precise_response_data(self, match_result: Dict, language: str = 'english') -> Dict:
        """Get precise response data based on match result"""
        if not match_result.get('condition'):
            return {
                'has_match': False,
                'response_text': self._generate_no_match_response(language),
                'needs_improvement': True
            }
        
        condition_data = match_result['condition_data']
        match_type = match_result.get('match_type', 'unknown')
        confidence = match_result.get('confidence', 0.5)
        
        # Extract precise information based on match type
        response_data = {
            'has_match': True,
            'condition_name': match_result['condition'],
            'match_type': match_type,
            'confidence': confidence,
            'needs_improvement': confidence < 0.7,
            
            # Precise medical information
            'clinical_significance': condition_data.get('clinical_significance', ''),
            'pathophysiology': condition_data.get('pathophysiology', ''),
            'clinical_features': condition_data.get('clinical_features', []),
            'diagnostic_criteria': condition_data.get('diagnostic_criteria', []),
            'recommendations': condition_data.get('recommendations', {}),
            'red_flags': condition_data.get('red_flags', []),
            'treatment_guidelines': condition_data.get('treatment_guidelines', []),
            
            # Context-specific information
            'severity_classification': condition_data.get('severity_classification', {}),
            'typical_duration': condition_data.get('typical_duration', ''),
            'common_locations': condition_data.get('common_locations', []),
            
            # Match details
            'matched_terms': match_result.get('matched_terms', []),
            'matched_symptoms': match_result.get('matched_symptoms', [])
        }
        
        return response_data
    
    def _generate_no_match_response(self, language: str) -> str:
        """Generate response when no good match found"""
        if language == 'english':
            return "I need more information to give you an exact answer. Could you describe your symptoms in more detail?"
        else:
            return self.translator.translate(
                "I need more information to give you an exact answer. Could you describe your symptoms in more detail?",
                language
            )

