from medcare import MedCare80B

# Test medical analysis directly
medcare = MedCare80B()

test_messages = [
    "I have headache",
    "உடல் வலி இருக்கு",
    "முடல் வலி இருக்கு",
]

for message in test_messages:
    print(f"\n=== Testing: '{message}' ===")

    try:
        # Test language detection
        language = medcare.translator.detect_language(message)
        print(f"Language detected: {language}")

        # Test medical intent analysis
        medical_intent = medcare._analyze_medical_intent(message)
        print(f"Medical intent: {medical_intent}")

        # Test risk scoring
        risk_score = medcare._calculate_risk_score(message, medical_intent)
        print(f"Risk score: {risk_score}")

        # Test medical analysis
        medical_analysis = medcare.knowledge_system.analyze_query(message, medical_intent, risk_score, language)
        print(f"Detected symptoms: {len(medical_analysis.get('detected_symptoms', []))}")
        print(f"Identified conditions: {len(medical_analysis.get('conditions', []))}")

        # Test response generation
        response_text = medcare.simple_generator.generate_simple_response(
            medical_analysis, message, risk_score, language, 'whatsapp'
        )
        print(f"Response length: {len(response_text)}")
        print(f"Response preview: {response_text[:100]}...")

    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()
