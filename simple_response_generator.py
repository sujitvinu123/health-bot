"""
Simple Response Generator for Uneducated Users
Generates plain language, culturally appropriate medical responses
Uses comprehensive medical knowledge for doctor-level guidance
"""
from typing import Dict, List
from translation_service import AdvancedTranslationService
from universe_knowledge_engine import UniverseKnowledgeEngine

class SimpleResponseGenerator:
    """
    Generates simple, accessible medical responses with comprehensive medical knowledge
    - Plain language (no complex medical terms unless necessary)
    - Query-specific (not generic templates)
    - Comprehensive doctor-level guidance
    - Step-by-step instructions
    """
    
    def __init__(self):
        self.translator = AdvancedTranslationService()
        try:
            self.universe_engine = UniverseKnowledgeEngine()
        except Exception as e:
            print(f"Warning: Universe engine initialization failed: {e}")
            self.universe_engine = None
    
    def generate_simple_response(self, medical_analysis: Dict, user_message: str,
                                 risk_score: float, language: str, channel: str = 'whatsapp') -> str:
        """
        Generate comprehensive, query-specific medical response
        Uses comprehensive medical analysis for doctor-level guidance
        """
        response_parts = []
        
        # 1. Greeting with query acknowledgment
        greeting = self._get_greeting(language)
        response_parts.append(greeting)
        response_parts.append("")
        
        # Acknowledge the specific query
        query_acknowledgment = self._acknowledge_query(user_message, language)
        if query_acknowledgment:
            response_parts.append(query_acknowledgment)
            response_parts.append("")
        
        # Try universe engine first for precise matching
        precise_data = None
        if self.universe_engine:
            try:
                precise_match = self.universe_engine.analyze_query_with_precision(user_message, language)
                precise_data = self.universe_engine.get_precise_response_data(precise_match, language)
            except Exception as e:
                print(f"Universe engine error: {e}")
                precise_data = None
        
        # 2. QUERY-SPECIFIC condition/symptom explanation
        condition_info = None
        detected_symptoms = medical_analysis.get('detected_symptoms', [])
        conditions = medical_analysis.get('conditions', [])
        
        # Check if this is a symptom-based query (user describing symptoms)
        # vs a condition-based query (user asking about specific disease like "HIV")
        is_symptom_query = len(detected_symptoms) >= 1 and len(conditions) > 0
        
        # Check if user is asking about a specific condition by name
        user_lower = user_message.lower()
        condition_keywords = ['hiv', 'aids', 'diabetes', 'tb', 'tuberculosis', 'malaria', 'dengue', 
                             'covid', 'typhoid', 'asthma', 'hypertension', 'depression', 'anxiety',
                             'pregnancy', 'cancer', 'heart disease', 'kidney', 'liver']
        is_condition_query = any(kw in user_lower for kw in condition_keywords)
        
        if precise_data and precise_data.get('has_match') and precise_data.get('condition_name'):
            condition_info = self._explain_condition_precisely(precise_data, language)
            response_parts.append(condition_info)
            response_parts.append("")
        elif is_condition_query and conditions and len(conditions) > 0:
            # User asking about specific condition - show comprehensive condition info
            condition_info = self._explain_condition_comprehensively(
                conditions[0], 
                medical_analysis.get('clinical_context', {}),
                medical_analysis.get('medical_insight', {}),
                language,
                user_message
            )
            response_parts.append(condition_info)
            response_parts.append("")
        elif is_symptom_query or (detected_symptoms and len(detected_symptoms) > 0):
            # User describing symptoms - show symptoms + possible conditions
            symptoms_info = self._explain_symptoms_comprehensively(
                detected_symptoms,
                user_message,
                language,
                conditions=conditions
            )
            response_parts.append(symptoms_info)
            response_parts.append("")
        elif conditions and len(conditions) > 0:
            # Fallback to condition explanation
            condition_info = self._explain_condition_comprehensively(
                conditions[0], 
                medical_analysis.get('clinical_context', {}),
                medical_analysis.get('medical_insight', {}),
                language,
                user_message
            )
            response_parts.append(condition_info)
            response_parts.append("")
        else:
            # Query-specific guidance based on user's query
            basic_guidance = self._provide_query_specific_guidance(user_message, risk_score, language)
            response_parts.append(basic_guidance)
            response_parts.append("")
        
        # 3. Comprehensive immediate actions from medical analysis
        if precise_data and precise_data.get('has_match') and precise_data.get('recommendations'):
            immediate_actions = self._explain_immediate_actions_precise(precise_data, language)
            response_parts.append(immediate_actions)
            response_parts.append("")
        elif medical_analysis.get('recommendations', {}).get('immediate_actions'):
            immediate_actions_list = medical_analysis['recommendations']['immediate_actions']
            if immediate_actions_list:  # Check if list is not empty
                immediate_actions = self._explain_immediate_actions(
                    medical_analysis['recommendations'],
                    user_message,
                    language
                )
                if immediate_actions:  # Only add if not empty
                    response_parts.append(immediate_actions)
                    response_parts.append("")
        
        # 4. Clinical evaluation recommendations
        if medical_analysis.get('recommendations', {}).get('clinical_evaluation'):
            clinical_eval = self._explain_clinical_evaluation(
                medical_analysis['recommendations']['clinical_evaluation'],
                user_message,
                language
            )
            if clinical_eval:
                response_parts.append(clinical_eval)
                response_parts.append("")
        
        # 5. Comprehensive monitoring recommendations
        if medical_analysis.get('recommendations', {}).get('monitoring'):
            monitoring_info = self._explain_monitoring(
                medical_analysis['recommendations']['monitoring'],
                user_message,
                language
            )
            if monitoring_info:
                response_parts.append(monitoring_info)
                response_parts.append("")
        
        # 6. Query-specific urgency explanation
        urgency_info = self._explain_urgency_simply(
            medical_analysis.get('urgency_assessment', {}),
            risk_score,
            language,
            user_message
        )
        response_parts.append(urgency_info)
        response_parts.append("")
        
        # 7. Clinical guidance
        if medical_analysis.get('recommendations', {}).get('clinical_guidance'):
            clinical_guidance = self._explain_clinical_guidance(
                medical_analysis['recommendations']['clinical_guidance'],
                user_message,
                language
            )
            if clinical_guidance:
                response_parts.append(clinical_guidance)
                response_parts.append("")
        
        # 8. Query-specific warning signs
        red_flags = []
        if precise_data and precise_data.get('has_match') and precise_data.get('red_flags'):
            red_flags = precise_data['red_flags']
        elif medical_analysis.get('medical_insight', {}).get('red_flags'):
            red_flags = medical_analysis['medical_insight']['red_flags']
        
        if red_flags:
            warnings = self._explain_warnings_simply(red_flags, language)
            response_parts.append(warnings)
            response_parts.append("")
        
        # 9. Safety message
        safety_msg = self._get_safety_message(language)
        response_parts.append(safety_msg)
        
        # Join and translate if needed
        full_response = "\n".join(response_parts)
        
        # Translate to user's language if not English
        if language != 'english' and self.translator.enabled:
            try:
                full_response = self.translator.translate(full_response, language)
            except Exception as e:
                print(f"Translation error: {e}")
        
        # Simplify medical terms for English
        if language == 'english':
            full_response = self.translator.simplify_medical_text(full_response)
        
        return full_response
    
    def _acknowledge_query(self, user_message: str, language: str) -> str:
        """Acknowledge the user's specific query with multi-language support"""
        if language == 'english':
            return f"I understand you're asking about: {user_message}"
        elif language == 'tamil':
            return f"நீங்கள் கேட்கும் விஷயம்: {user_message}"
        elif language == 'tanglish':
            return f"I understand you asking about: {user_message}"  # Tanglish mix
        elif language == 'hindi':
            return f"आप पूछ रहे हैं: {user_message}"
        elif language == 'hinglish':
            return f"Main samajhta hoon aap pooch rahe hain: {user_message}"  # Hinglish mix
        elif language == 'manglish':
            return f"I understand you asking about: {user_message}"  # Manglish mix
        elif language in ['spanish', 'french', 'german', 'italian', 'portuguese']:
            if self.translator.enabled:
                try:
                    english_text = f"I understand you're asking about: {user_message}"
                    return self.translator.translate(english_text, language)
                except:
                    return ""
        else:
            if self.translator.enabled:
                try:
                    english_text = f"I understand you're asking about: {user_message}"
                    return self.translator.translate(english_text, language)
                except:
                    return ""
            return ""
    
    def _explain_symptoms_comprehensively(self, symptoms: List[Dict], user_message: str, language: str, 
                                          conditions: List[Dict] = None) -> str:
        """Explain detected symptoms with comprehensive medical context and possible conditions"""
        if not symptoms:
            return ""
        
        symptom_names = [s.get('name', '') for s in symptoms[:5]]
        symptom_text = ', '.join(symptom_names)
        
        # Get clinical context from symptoms if available
        clinical_contexts = [s.get('clinical_context', '') for s in symptoms if s.get('clinical_context')]
        
        # Check for high-risk symptoms
        high_risk_keywords = ['chest pain', 'difficulty breathing', 'unconscious', 'seizure', 'stroke',
                             'heart attack', 'severe bleeding', 'suicide', 'overdose', 'poisoning',
                             'severe headache', 'paralysis', 'confusion', 'high fever']
        user_lower = user_message.lower()
        is_high_risk = any(kw in user_lower for kw in high_risk_keywords)
        
        if language == 'english':
            explanation = ""
            
            # HIGH RISK WARNING if detected
            if is_high_risk:
                explanation += f"{'='*40}\n"
                explanation += f"⚠️🚨 HIGH RISK ALERT 🚨⚠️\n"
                explanation += f"{'='*40}\n"
                explanation += "Your symptoms may indicate a serious condition.\n"
                explanation += "Please seek IMMEDIATE medical attention!\n"
                explanation += "Call emergency services or go to nearest hospital.\n\n"
            
            # Detected Symptoms Section
            explanation += f"{'='*40}\n"
            explanation += f"🔍 DETECTED SYMPTOMS\n"
            explanation += f"{'='*40}\n"
            for sym in symptoms[:5]:
                sym_name = sym.get('name', '')
                explanation += f"• {sym_name}\n"
            explanation += "\n"
            
            # Clinical Context
            if clinical_contexts:
                explanation += f"{'='*40}\n"
                explanation += f"📋 CLINICAL CONTEXT\n"
                explanation += f"{'='*40}\n"
                for ctx in clinical_contexts[:2]:
                    explanation += f"{ctx}\n"
                explanation += "\n"
            
            # Possible Conditions Section (if conditions provided)
            if conditions and len(conditions) > 0:
                explanation += f"{'='*40}\n"
                explanation += f"🏥 POSSIBLE CONDITIONS\n"
                explanation += f"{'='*40}\n"
                explanation += "Based on your symptoms, possible conditions include:\n\n"
                for i, cond in enumerate(conditions[:3], 1):
                    cond_name = cond.get('name', 'Unknown')
                    cond_desc = cond.get('description', '')
                    # Check if this condition is high-risk
                    cond_red_flags = cond.get('red_flags', [])
                    risk_emoji = "⚠️" if cond_red_flags else "•"
                    explanation += f"{risk_emoji} {i}. {cond_name}\n"
                    if cond_desc:
                        desc_short = cond_desc[:150] + "..." if len(cond_desc) > 150 else cond_desc
                        explanation += f"   {desc_short}\n"
                explanation += "\n"
                
                # Use first condition for detailed guidance
                primary_condition = conditions[0]
                
                # Prevention from primary condition
                prevention = primary_condition.get('prevention', [])
                if prevention:
                    explanation += f"{'='*40}\n"
                    explanation += f"🛡️ PREVENTIVE CARE\n"
                    explanation += f"{'='*40}\n"
                    if isinstance(prevention, list):
                        for item in prevention[:5]:
                            explanation += f"✓ {item}\n"
                    else:
                        explanation += f"{prevention}\n"
                    explanation += "\n"
                
                # Management/Treatment
                management = primary_condition.get('management', []) or primary_condition.get('treatment', [])
                if management:
                    explanation += f"{'='*40}\n"
                    explanation += f"💊 TREATMENT & MANAGEMENT\n"
                    explanation += f"{'='*40}\n"
                    if isinstance(management, list):
                        for item in management[:5]:
                            explanation += f"→ {item}\n"
                    else:
                        explanation += f"{management}\n"
                    explanation += "\n"
                
                # When to seek help
                when_to_seek = primary_condition.get('when_to_seek_help', [])
                if when_to_seek:
                    explanation += f"{'='*40}\n"
                    explanation += f"👨‍⚕️ WHEN TO SEE A DOCTOR\n"
                    explanation += f"{'='*40}\n"
                    if isinstance(when_to_seek, list):
                        for item in when_to_seek[:4]:
                            explanation += f"• {item}\n"
                    else:
                        explanation += f"{when_to_seek}\n"
                    explanation += "\n"
                
                # Red flags - HIGH VISIBILITY
                red_flags = primary_condition.get('red_flags', [])
                if red_flags:
                    explanation += f"{'='*40}\n"
                    explanation += f"🚨⚠️ WARNING SIGNS ⚠️🚨\n"
                    explanation += f"SEEK HELP IMMEDIATELY IF:\n"
                    explanation += f"{'='*40}\n"
                    if isinstance(red_flags, list):
                        for item in red_flags[:4]:
                            explanation += f"❗ {item}\n"
                    else:
                        explanation += f"❗ {red_flags}\n"
                    explanation += "\n"
            else:
                # No conditions matched - provide general guidance
                explanation += f"{'='*40}\n"
                explanation += f"[GENERAL GUIDANCE]\n"
                explanation += f"{'='*40}\n"
                explanation += "Based on your symptoms:\n"
                explanation += "* Rest and stay hydrated\n"
                explanation += "* Monitor your symptoms carefully\n"
                explanation += "* Note any changes or worsening\n"
                explanation += "* Consult a healthcare provider if symptoms persist\n\n"
            
        else:
            if self.translator.enabled:
                english_text = self._explain_symptoms_comprehensively(symptoms, user_message, 'english', conditions)
                return self.translator.translate(english_text, language)
            return ""
        
        return explanation
    
    def _explain_condition_comprehensively(self, condition: Dict, clinical_context: Dict, 
                                         medical_insight: Dict, language: str, user_message: str) -> str:
        """Explain condition with comprehensive medical information in boxed format with emojis"""
        condition_name = condition.get('name', 'your condition')
        description = condition.get('description', '')
        clinical_features = condition.get('clinical_features', '')
        
        # Check if high-risk condition
        high_risk_conditions = ['hiv', 'aids', 'cancer', 'heart attack', 'stroke', 'tuberculosis', 
                                'meningitis', 'sepsis', 'pneumonia', 'diabetes', 'hypertension']
        is_high_risk = any(hr in condition_name.lower() for hr in high_risk_conditions)
        
        if language == 'english':
            explanation = ""
            
            # Header with condition name
            explanation += f"{'='*40}\n"
            risk_indicator = "⚠️ " if is_high_risk else "ℹ️ "
            explanation += f"{risk_indicator}ABOUT: {condition_name.upper()}\n"
            explanation += f"{'='*40}\n\n"
            
            if description:
                explanation += f"📖 {description}\n\n"
            
            if clinical_features:
                explanation += f"🔍 SYMPTOMS & SIGNS:\n{clinical_features}\n\n"
            
            # Transmission section if available (for infectious diseases)
            transmission = condition.get('transmission', [])
            if transmission:
                explanation += f"{'='*40}\n"
                explanation += f"🔄 HOW IT SPREADS\n"
                explanation += f"{'='*40}\n"
                if isinstance(transmission, list):
                    for item in transmission[:5]:
                        explanation += f"• {item}\n"
                else:
                    explanation += f"{transmission}\n"
                explanation += "\n"
            
            # Prevention section if available
            prevention = condition.get('prevention', [])
            if prevention:
                explanation += f"{'='*40}\n"
                explanation += f"🛡️ PREVENTION\n"
                explanation += f"{'='*40}\n"
                if isinstance(prevention, list):
                    for item in prevention[:6]:
                        explanation += f"✓ {item}\n"
                else:
                    explanation += f"{prevention}\n"
                explanation += "\n"
            
            # Treatment/Management section if available
            treatment = condition.get('treatment', []) or condition.get('management', [])
            if treatment:
                explanation += f"{'='*40}\n"
                explanation += f"💊 TREATMENT & MANAGEMENT\n"
                explanation += f"{'='*40}\n"
                if isinstance(treatment, list):
                    for item in treatment[:6]:
                        explanation += f"→ {item}\n"
                else:
                    explanation += f"{treatment}\n"
                explanation += "\n"
            
            # Testing section if available (for conditions like HIV)
            testing = condition.get('testing', [])
            if testing:
                explanation += f"{'='*40}\n"
                explanation += f"🧪 TESTING\n"
                explanation += f"{'='*40}\n"
                if isinstance(testing, list):
                    for item in testing[:5]:
                        explanation += f"• {item}\n"
                else:
                    explanation += f"{testing}\n"
                explanation += "\n"
            
            # Living with condition (for chronic conditions)
            living_with = condition.get('living_with', [])
            if living_with:
                explanation += f"{'='*40}\n"
                explanation += f"💪 LIVING WITH THIS CONDITION\n"
                explanation += f"{'='*40}\n"
                if isinstance(living_with, list):
                    for item in living_with[:5]:
                        explanation += f"• {item}\n"
                else:
                    explanation += f"{living_with}\n"
                explanation += "\n"
            
            # When to seek help
            when_to_seek = condition.get('when_to_seek_help', [])
            if when_to_seek:
                explanation += f"{'='*40}\n"
                explanation += f"👨‍⚕️ WHEN TO SEE A DOCTOR\n"
                explanation += f"{'='*40}\n"
                if isinstance(when_to_seek, list):
                    for item in when_to_seek[:5]:
                        explanation += f"• {item}\n"
                else:
                    explanation += f"{when_to_seek}\n"
                explanation += "\n"
            
            # Red flags/Warning signs - HIGH VISIBILITY
            red_flags = condition.get('red_flags', [])
            if red_flags:
                explanation += f"{'='*40}\n"
                explanation += f"🚨⚠️ WARNING SIGNS ⚠️🚨\n"
                explanation += f"SEEK HELP IMMEDIATELY IF:\n"
                explanation += f"{'='*40}\n"
                if isinstance(red_flags, list):
                    for item in red_flags[:5]:
                        explanation += f"❗ {item}\n"
                else:
                    explanation += f"❗ {red_flags}\n"
                explanation += "\n"
            
            # Resources if available
            resources = condition.get('resources', '')
            if resources:
                explanation += f"{'='*40}\n"
                explanation += f"📞 RESOURCES & HELP\n"
                explanation += f"{'='*40}\n"
                explanation += f"{resources}\n\n"
            
        else:
            if self.translator.enabled:
                english_explanation = self._explain_condition_comprehensively(
                    condition, clinical_context, medical_insight, 'english', user_message
                )
                return self.translator.translate(english_explanation, language)
            return ""
        
        return explanation
    
    def _provide_query_specific_guidance(self, user_message: str, risk_score: float, language: str) -> str:
        """Provide query-specific guidance based on user's query"""
        user_lower = user_message.lower()
        
        if language == 'english':
            guidance = f"Based on your query about '{user_message}', here's comprehensive medical guidance:\n\n"
            
            # Query-specific clinical context
            if any(word in user_lower for word in ['headache', 'head pain', 'migraine']):
                guidance += "Headaches can have various causes including tension, migraines, cluster headaches, or secondary headaches from other conditions. It's important to note the pattern, triggers, associated symptoms, and any neurological signs.\n\n"
            elif any(word in user_lower for word in ['fever', 'temperature']):
                guidance += "Fever indicates your body is fighting an infection or inflammation. The pattern (continuous vs intermittent), duration, and associated symptoms help determine the cause. High or persistent fevers require medical evaluation.\n\n"
            elif any(word in user_lower for word in ['cough', 'coughing']):
                guidance += "Cough evaluation considers duration (acute vs chronic), character (dry vs productive), associated symptoms, and medical history. Can indicate respiratory infections, asthma, COPD, or other conditions.\n\n"
            elif any(word in user_lower for word in ['chest pain', 'chest discomfort']):
                guidance += "Chest pain requires immediate evaluation. It can indicate cardiac causes (heart attack, angina), pulmonary causes (pulmonary embolism, pneumothorax), gastrointestinal causes, or musculoskeletal causes. Always consider cardiac causes until proven otherwise.\n\n"
            elif any(word in user_lower for word in ['abdominal pain', 'stomach pain']):
                guidance += "Abdominal pain evaluation considers location, character (sharp, dull, cramping), timing, associated symptoms, and medical history. Can indicate gastrointestinal, genitourinary, vascular, or other conditions.\n\n"
            else:
                guidance += "Your symptoms need comprehensive evaluation. Please provide details about when symptoms started, their severity, duration, and any factors that make them better or worse.\n\n"
            
            guidance += "Below are specific recommendations based on your symptoms:"
        else:
            if self.translator.enabled:
                english_guidance = self._provide_query_specific_guidance(user_message, risk_score, 'english')
                return self.translator.translate(english_guidance, language)
            return english_guidance if 'english_guidance' in locals() else ""
        
        return guidance
    
    def _explain_immediate_actions(self, recommendations: Dict, user_message: str, language: str) -> str:
        """Explain immediate actions with comprehensive detail and emojis"""
        actions = recommendations.get('immediate_actions', []) if isinstance(recommendations, dict) else []
        
        if not actions or len(actions) == 0:
            return ""
        
        if language == 'english':
            explanation = f"{'='*40}\n"
            explanation += "✅ WHAT TO DO NOW\n"
            explanation += f"{'='*40}\n"
            for i, action in enumerate(actions[:8], 1):
                action_text = str(action).strip()
                if action_text:
                    explanation += f"→ {action_text}\n"
        else:
            if self.translator.enabled:
                english_explanation = self._explain_immediate_actions(recommendations, user_message, 'english')
                return self.translator.translate(english_explanation, language)
            return ""
        
        return explanation.strip()
    
    def _explain_clinical_evaluation(self, clinical_eval_items: List[str], user_message: str, language: str) -> str:
        """Explain clinical evaluation recommendations"""
        if not clinical_eval_items:
            return ""
        
        if language == 'english':
            explanation = "Clinical evaluation recommended:\n\n"
            for item in clinical_eval_items:
                explanation += f"• {item}\n"
        else:
            if self.translator.enabled:
                english_explanation = "Clinical evaluation recommended:\n\n"
                for item in clinical_eval_items:
                    english_explanation += f"• {item}\n"
                return self.translator.translate(english_explanation, language)
            return ""
        
        return explanation.strip()
    
    def _explain_clinical_guidance(self, guidance_items: List[str], user_message: str, language: str) -> str:
        """Explain clinical guidance"""
        if not guidance_items:
            return ""
        
        if language == 'english':
            explanation = "Important clinical guidance:\n\n"
            for item in guidance_items:
                explanation += f"• {item}\n"
        else:
            if self.translator.enabled:
                english_explanation = "Important clinical guidance:\n\n"
                for item in guidance_items:
                    english_explanation += f"• {item}\n"
                return self.translator.translate(english_explanation, language)
            return ""
        
        return explanation.strip()
    
    def _explain_monitoring(self, monitoring_items: List[str], user_message: str, language: str) -> str:
        """Explain what to monitor"""
        if not monitoring_items:
            return ""
        
        if language == 'english':
            explanation = "What to monitor:\n\n"
            for item in monitoring_items:
                explanation += f"• {item}\n"
        else:
            if self.translator.enabled:
                english_explanation = "What to monitor:\n\n"
                for item in monitoring_items:
                    english_explanation += f"• {item}\n"
                return self.translator.translate(english_explanation, language)
            return ""
        
        return explanation.strip()
    
    def _explain_urgency_simply(self, urgency_assessment: Dict, risk_score: float, language: str, user_message: str) -> str:
        """Explain urgency with query context and emojis"""
        urgency_level = urgency_assessment.get('level', 'routine')
        timeline = urgency_assessment.get('recommended_timeline', 'routine')
        
        if language == 'english':
            if risk_score >= 0.8:
                explanation = f"🚨🚨🚨 EMERGENCY 🚨🚨🚨\n"
                explanation += f"This requires IMMEDIATE medical attention!\n"
                explanation += f"→ Call emergency services NOW\n"
                explanation += f"→ Go to nearest hospital immediately\n"
                explanation += f"→ Do NOT delay seeking help"
            elif risk_score >= 0.6:
                explanation = f"⚠️ URGENT - SEE DOCTOR TODAY ⚠️\n"
                explanation += f"You should see a healthcare provider soon.\n"
                explanation += f"→ Within a few hours to 24 hours\n"
                explanation += f"→ Do not delay consultation"
            elif risk_score >= 0.4:
                explanation = f"📋 SCHEDULE APPOINTMENT\n"
                explanation += f"Your concern should be evaluated.\n"
                explanation += f"→ See a doctor within 24-48 hours\n"
                explanation += f"→ Sooner if symptoms worsen"
            else:
                explanation = f"ℹ️ MONITOR & FOLLOW UP\n"
                explanation += f"→ Monitor your symptoms carefully\n"
                explanation += f"→ Consult if they persist or worsen\n"
                explanation += f"→ Routine check-up recommended"
        else:
            if self.translator.enabled:
                english_explanation = self._explain_urgency_simply(urgency_assessment, risk_score, 'english', user_message)
                return self.translator.translate(english_explanation, language)
            return ""
        
        return explanation
    
    def _explain_condition_precisely(self, precise_data: Dict, language: str) -> str:
        """Explain condition using precise match data"""
        condition_name = precise_data.get('condition_name', '')
        clinical_significance = precise_data.get('clinical_significance', '')
        
        if language == 'english':
            explanation = f"Based on your query, this relates to: {condition_name}.\n\n"
            if clinical_significance:
                explanation += f"{clinical_significance}\n\n"
            explanation += "Here's comprehensive guidance:"
        else:
            if self.translator.enabled:
                english_explanation = self._explain_condition_precisely(precise_data, 'english')
                return self.translator.translate(english_explanation, language)
            return ""
        
        return explanation
    
    def _explain_immediate_actions_precise(self, precise_data: Dict, language: str) -> str:
        """Explain immediate actions from precise match"""
        recommendations = precise_data.get('recommendations', {})
        immediate_actions = recommendations.get('immediate', [])
        
        if not immediate_actions:
            return ""
        
        if language == 'english':
            explanation = "What to do right now:\n\n"
            for i, action in enumerate(immediate_actions, 1):
                explanation += f"{i}. {action}\n"
        else:
            if self.translator.enabled:
                english_explanation = self._explain_immediate_actions_precise(precise_data, 'english')
                return self.translator.translate(english_explanation, language)
            return ""
        
        return explanation.strip()
    
    def _explain_warnings_simply(self, red_flags: List[str], language: str) -> str:
        """Explain warning signs with high visibility emojis"""
        if not red_flags:
            return ""
        
        if language == 'english':
            explanation = f"{'='*40}\n"
            explanation += "🚨⚠️ DANGER SIGNS ⚠️🚨\n"
            explanation += "SEEK IMMEDIATE HELP IF:\n"
            explanation += f"{'='*40}\n"
            for flag in red_flags:
                explanation += f"❗ {flag}\n"
        else:
            if self.translator.enabled:
                english_explanation = self._explain_warnings_simply(red_flags, 'english')
                return self.translator.translate(english_explanation, language)
            return ""
        
        return explanation.strip()
    
    def _get_greeting(self, language: str) -> str:
        """Get greeting in user's language"""
        greetings = {
            'english': 'Hello! I understand your health concern.',
            'tamil': 'வணக்கம்! உங்கள் சுகாதார கவலையை நான் புரிந்து கொண்டேன்.',
            'hindi': 'नमस्ते! मैं आपकी स्वास्थ्य चिंता समझ गया हूं।',
            'telugu': 'నమస్కారం! మీ ఆరోగ్య సమస్యను నేను అర్థం చేసుకున్నాను.',
            'malayalam': 'നമസ്കാരം! നിങ്ങളുടെ ആരോഗ്യ ആശങ്ക ഞാൻ മനസ്സിലാക്കി.',
            'urdu': 'ہیلو! میں آپ کی صحت کی فکر سمجھ گیا ہوں۔'
        }
        
        if language in greetings:
            return greetings[language]
        elif self.translator.enabled:
            try:
                return self.translator.translate(greetings['english'], language)
            except:
                return greetings['english']
        return greetings['english']
    
    def _get_safety_message(self, language: str) -> str:
        """Get safety disclaimer"""
        if language == 'english':
            return "Remember: This is information only. Always consult with a healthcare professional for medical advice, diagnosis, and treatment. In emergencies, call emergency services immediately."
        elif self.translator.enabled:
            english_msg = "Remember: This is information only. Always consult with a healthcare professional for medical advice, diagnosis, and treatment. In emergencies, call emergency services immediately."
            return self.translator.translate(english_msg, language)
        return "Remember: This is information only. Always consult with a healthcare professional for medical advice, diagnosis, and treatment. In emergencies, call emergency services immediately."
