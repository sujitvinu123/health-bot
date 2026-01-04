from translation_service import AdvancedTranslationService

ts = AdvancedTranslationService()
print('Testing language detection:')

test_texts = [
    'I have headache',
    'உடல் வலி இருக்கு',
    'முடல் வலி இருக்கு',
    'मुझे सिर दर्द है',
    'Tengo dolor de cabeza',
    "J'ai mal à la tête",
    'Body pain iruku da',  # Tanglish
    'Main bhi thoda headache hai',  # Hinglish
    'ശരീരം വേദനയുണ്ട്',  # Malayalam
    'दोस्त मुझे दर्द है',  # Hindi
    'தலைவலி இருக்கு',  # Tamil
    'கண்ணில் வலி',  # Tamil
    'സെക്സ് ചെയ്യുമ്പോൾ വേദന',  # Malayalam
    'ശരീരം ചൂടാണ്',  # Malayalam
]

for i, text in enumerate(test_texts):
    try:
        lang = ts.detect_language(text)
        print(f'{i+1}. Text: "{text}" -> Language: {lang}')
    except Exception as e:
        print(f'{i+1}. Error with "{text}": {e}')

print('\nTesting fallback method directly:')
for text in test_texts[:5]:
    try:
        lang = ts._detect_language_fallback(text)
        print(f'"{text[:20]}..." -> {lang}')
    except Exception as e:
        print(f'Error with fallback: {e}')

print('\nTesting full processing:')
from medcare import MedCare80B
try:
    medcare = MedCare80B()
    for text in ['I have headache', 'உடல் வலி இருக்கு', 'मुझे सिर दर्द है']:
        result = medcare.process_message(text)
        print(f'Input: "{text}" -> Response length: {len(result.get("response", ""))} chars')
except Exception as e:
    print(f'MedCare init error: {e}')
