import json
import re
from typing import Dict, List, Optional, Tuple
from config import Config

class AdvancedMedicalKnowledgeSystem:
    """
    Advanced Medical Knowledge System - Doctor-level comprehensive medical intelligence
    Provides sophisticated, context-aware medical guidance with comprehensive medical knowledge
    Designed to handle thousands of medical conditions with clinical accuracy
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
            self.risk_assessment_rules = json.loads(Config.RISK_ASSESSMENT_RULES) if Config.RISK_ASSESSMENT_RULES else {}
        except (TypeError, json.JSONDecodeError):
            self.risk_assessment_rules = {}
        
        try:
            self.treatment_guidelines = json.loads(Config.TREATMENT_GUIDELINES) if Config.TREATMENT_GUIDELINES else {}
        except (TypeError, json.JSONDecodeError):
            self.treatment_guidelines = {}
        
        try:
            self.multilingual_content = json.loads(Config.MULTILINGUAL_CONTENT) if Config.MULTILINGUAL_CONTENT else {}
        except (TypeError, json.JSONDecodeError):
            self.multilingual_content = {}
        
        # Comprehensive medical knowledge patterns (built-in for advanced guidance)
        self._initialize_comprehensive_medical_patterns()
    
    def _initialize_comprehensive_medical_patterns(self):
        """Initialize comprehensive medical knowledge patterns for doctor-level guidance"""
        # Comprehensive symptom-detection patterns
        self.comprehensive_symptoms = {
            'headache': {
                'keywords': ['headache', 'head pain', 'head ache', 'migraine', 'cephalgia', 'head hurting', 'throbbing head'],
                'types': ['tension', 'migraine', 'cluster', 'sinus'],
                'severity_indicators': ['severe', 'debilitating', 'unbearable', 'worst ever'],
                'associated_symptoms': ['nausea', 'vomiting', 'sensitivity to light', 'visual disturbances'],
                'clinical_context': 'Headaches can range from tension-type to migraines, cluster headaches, or secondary headaches from other conditions. Evaluation requires understanding pattern, triggers, associated symptoms, and neurological signs.'
            },
            'fever': {
                'keywords': ['fever', 'temperature', 'high temp', 'hot', 'burning', 'pyrexia', 'hyperthermia'],
                'severity_indicators': ['high fever', 'persistent fever', 'fever over 103'],
                'associated_symptoms': ['chills', 'sweating', 'body ache', 'fatigue'],
                'clinical_context': 'Fever is a sign of infection, inflammation, or other medical conditions. Pattern, duration, and associated symptoms help determine cause. High or persistent fevers require medical evaluation.'
            },
            'cough': {
                'keywords': ['cough', 'coughing', 'hacking', 'productive cough', 'dry cough'],
                'types': ['productive', 'dry', 'chronic', 'acute'],
                'associated_symptoms': ['sputum', 'blood', 'chest pain', 'shortness of breath'],
                'clinical_context': 'Cough evaluation considers duration (acute vs chronic), character (dry vs productive), associated symptoms, and patient history. Can indicate respiratory infections, asthma, COPD, or other conditions.'
            },
            'chest_pain': {
                'keywords': ['chest pain', 'chest discomfort', 'heart pain', 'chest pressure', 'chest tightness'],
                'severity_indicators': ['severe', 'crushing', 'radiating'],
                'associated_symptoms': ['shortness of breath', 'sweating', 'nausea', 'arm pain'],
                'clinical_context': 'Chest pain requires immediate evaluation. Cardiac causes (MI, angina), pulmonary causes (PE, pneumothorax), gastrointestinal causes, or musculoskeletal causes. Always consider cardiac until proven otherwise in appropriate clinical context.'
            },
            'abdominal_pain': {
                'keywords': ['stomach pain', 'abdominal pain', 'belly pain', 'stomach ache', 'abdomen pain'],
                'locations': ['upper', 'lower', 'right', 'left', 'central'],
                'types': ['cramping', 'sharp', 'dull', 'burning'],
                'clinical_context': 'Abdominal pain evaluation considers location, character, timing, associated symptoms, and patient history. Can indicate gastrointestinal, genitourinary, vascular, or other conditions.'
            },
            'shortness_of_breath': {
                'keywords': ['shortness of breath', 'difficulty breathing', 'breathless', 'can\'t breathe', 'dyspnea'],
                'severity_indicators': ['severe', 'at rest', 'sudden'],
                'clinical_context': 'Dyspnea can indicate cardiac, pulmonary, or other conditions. Acute onset, especially with chest pain or other symptoms, requires urgent evaluation.'
            },
            'body_pain': {
                'keywords': ['body pain', 'body ache', 'muscle pain', 'joint pain', 'body aches', 'muscle aches', 'leg pain', 'arm pain', 'back pain'],
                'clinical_context': 'Body pain can be caused by infections (like dengue, malaria, flu), overexertion, arthritis, or other conditions. Location, duration, and associated symptoms help determine cause.'
            },
            'nausea_vomiting': {
                'keywords': ['nausea', 'vomiting', 'vomit', 'throwing up', 'feel like vomiting', 'sick to stomach'],
                'clinical_context': 'Nausea and vomiting can indicate gastroenteritis, food poisoning, pregnancy, medication side effects, or other conditions. Dehydration is a key concern.'
            },
            'diarrhea': {
                'keywords': ['diarrhea', 'loose motion', 'loose stool', 'watery stool', 'frequent stool'],
                'clinical_context': 'Diarrhea can be caused by infections, food intolerance, medications, or underlying conditions. Dehydration prevention is crucial.'
            },
            'fatigue': {
                'keywords': ['fatigue', 'tired', 'tiredness', 'weakness', 'exhaustion', 'no energy', 'lethargy'],
                'clinical_context': 'Fatigue can indicate infections, anemia, thyroid disorders, diabetes, depression, or other conditions. Duration and associated symptoms are important.'
            },
            'sore_throat': {
                'keywords': ['sore throat', 'throat pain', 'painful throat', 'difficulty swallowing', 'throat infection'],
                'clinical_context': 'Sore throat is commonly caused by viral infections but can also be bacterial (strep throat) or other causes. Fever and swollen glands suggest infection.'
            },
            'rash': {
                'keywords': ['rash', 'skin rash', 'spots', 'itching', 'itchy skin', 'hives', 'red spots'],
                'clinical_context': 'Skin rashes can indicate allergies, infections (viral, bacterial, fungal), autoimmune conditions, or other causes. Pattern and associated symptoms help determine cause.'
            },
            'weight_loss': {
                'keywords': ['weight loss', 'losing weight', 'lost weight', 'unintentional weight loss'],
                'clinical_context': 'Unexplained weight loss can indicate diabetes, thyroid disorders, cancer, infections (TB, HIV), or other conditions. Requires medical evaluation.'
            },
            'night_sweats': {
                'keywords': ['night sweats', 'sweating at night', 'wake up sweating'],
                'clinical_context': 'Night sweats can indicate infections (TB, HIV), hormonal conditions, malignancies, or other causes. Often accompanied by fever or weight loss.'
            },
            'swollen_lymph_nodes': {
                'keywords': ['swollen glands', 'swollen lymph nodes', 'lumps in neck', 'swelling in armpit', 'swollen neck'],
                'clinical_context': 'Swollen lymph nodes often indicate infection but can also be caused by malignancies or autoimmune conditions. Location and duration are important.'
            },
            'runny_nose': {
                'keywords': ['runny nose', 'nasal congestion', 'blocked nose', 'stuffy nose', 'sneezing'],
                'clinical_context': 'Runny nose and congestion are common in colds, allergies, and sinus infections. Usually self-limiting but may need treatment if persistent.'
            },
            'eye_problems': {
                'keywords': ['eye pain', 'red eyes', 'blurred vision', 'eye problem', 'vision problem', 'itchy eyes'],
                'clinical_context': 'Eye symptoms can indicate infections, allergies, glaucoma, or other conditions. Sudden vision changes require urgent evaluation.'
            },
            'urinary_problems': {
                'keywords': ['burning urination', 'frequent urination', 'painful urination', 'blood in urine', 'urinary problem'],
                'clinical_context': 'Urinary symptoms can indicate UTI, kidney problems, diabetes, or prostate issues. Pain and blood require medical evaluation.'
            },
            'menstrual_problems': {
                'keywords': ['period pain', 'irregular periods', 'heavy periods', 'missed period', 'menstrual cramps'],
                'clinical_context': 'Menstrual problems can be normal variations or indicate PCOS, fibroids, thyroid disorders, or other conditions.'
            },
            'anxiety_depression': {
                'keywords': ['anxiety', 'anxious', 'depression', 'depressed', 'sad', 'hopeless', 'worried', 'panic'],
                'clinical_context': 'Mental health symptoms require attention. Anxiety and depression are treatable conditions. Suicidal thoughts require immediate help.'
            }
        }
        
        # Comprehensive condition patterns for clinical reasoning
        self.comprehensive_conditions = {
            'migraine': {
                'symptoms': ['headache', 'nausea', 'photophobia', 'phonophobia'],
                'description': 'Recurrent headache disorder characterized by moderate to severe headaches, often unilateral, pulsating, lasting 4-72 hours. Associated with nausea, vomiting, and sensitivity to light/sound.',
                'clinical_features': 'Unilateral or bilateral headache, pulsating quality, moderate to severe intensity, aggravated by physical activity. May have aura (visual, sensory, or other neurological symptoms).',
                'differential_diagnosis': ['tension headache', 'cluster headache', 'secondary headaches'],
                'red_flags': ['sudden onset severe headache', 'worst headache ever', 'neurological deficits', 'fever and neck stiffness']
            },
            'upper_respiratory_infection': {
                'symptoms': ['cough', 'fever', 'nasal congestion', 'sore throat', 'fatigue'],
                'description': 'Common infection affecting nose, throat, and airways. Usually viral (common cold, influenza).',
                'clinical_features': 'Cough, nasal congestion, sneezing, sore throat, low-grade fever, malaise. Usually self-limiting.',
                'differential_diagnosis': ['influenza', 'bacterial sinusitis', 'allergic rhinitis'],
                'red_flags': ['high persistent fever', 'difficulty breathing', 'chest pain', 'symptoms worsening after initial improvement']
            },
            'gastroenteritis': {
                'symptoms': ['nausea', 'vomiting', 'diarrhea', 'abdominal pain', 'fever'],
                'description': 'Inflammation of stomach and intestines, usually from viral or bacterial infection.',
                'clinical_features': 'Nausea, vomiting, diarrhea (may be watery or contain blood/mucus), abdominal cramping, fever, dehydration risk.',
                'differential_diagnosis': ['food poisoning', 'inflammatory bowel disease', 'appendicitis'],
                'red_flags': ['severe dehydration', 'blood in stool', 'severe abdominal pain', 'high fever', 'persistent vomiting']
            },
            'tension_headache': {
                'symptoms': ['headache', 'pressure', 'tightness'],
                'description': 'Most common type of headache, characterized by bilateral pressure or tightness.',
                'clinical_features': 'Bilateral headache, pressing/tightening quality, mild to moderate intensity, not aggravated by routine physical activity.',
                'differential_diagnosis': ['migraine', 'medication overuse headache'],
                'red_flags': ['sudden onset', 'worst headache ever', 'neurological symptoms']
            },
            
            # ========== INFECTIOUS DISEASES ==========
            'hiv': {
                'keywords': ['hiv', 'aids', 'human immunodeficiency virus', 'hiv positive', 'hiv test'],
                'symptoms': ['fever', 'fatigue', 'swollen lymph nodes', 'weight loss', 'night sweats'],
                'description': 'Human Immunodeficiency Virus (HIV) is a virus that attacks the immune system. Without treatment, it can lead to AIDS. HIV is manageable with proper medical care and antiretroviral therapy (ART).',
                'clinical_features': 'Early symptoms may include flu-like illness (fever, fatigue, swollen glands) 2-4 weeks after infection. Many people have no symptoms for years. Late-stage (AIDS) includes opportunistic infections, significant weight loss, and severe immune deficiency.',
                'transmission': ['Unprotected sexual contact', 'Sharing needles/syringes', 'Mother to child during pregnancy/birth/breastfeeding', 'Blood transfusion (rare in screened blood)'],
                'prevention': [
                    'Use condoms consistently during sexual activity',
                    'Get tested regularly if sexually active with multiple partners',
                    'Never share needles or syringes',
                    'Consider PrEP (Pre-Exposure Prophylaxis) if at high risk',
                    'Get tested with partners before unprotected sex',
                    'Pregnant women should get tested to prevent mother-to-child transmission'
                ],
                'testing': [
                    'HIV testing is confidential and widely available',
                    'Rapid tests can give results in 20 minutes',
                    'Window period: antibody tests accurate 23-90 days after exposure',
                    'NAT (Nucleic Acid Test) can detect HIV 10-33 days after exposure',
                    'Regular testing recommended for high-risk individuals'
                ],
                'treatment': [
                    'Antiretroviral Therapy (ART) is highly effective',
                    'ART can reduce viral load to undetectable levels',
                    'Undetectable = Untransmittable (U=U)',
                    'Lifelong daily medication required',
                    'Regular monitoring of CD4 count and viral load',
                    'Free ART available through government programs in many countries'
                ],
                'living_with_hiv': [
                    'With proper treatment, people with HIV can live long, healthy lives',
                    'Maintain regular medical appointments',
                    'Take medications exactly as prescribed',
                    'Eat a healthy, balanced diet',
                    'Exercise regularly',
                    'Avoid alcohol and smoking',
                    'Manage stress and mental health'
                ],
                'when_to_seek_help': [
                    'If you think you may have been exposed to HIV',
                    'After unprotected sex with unknown status partner',
                    'If experiencing flu-like symptoms after potential exposure',
                    'For regular screening if sexually active'
                ],
                'red_flags': ['Unexplained weight loss', 'Persistent fever', 'Recurring infections', 'Swollen lymph nodes for weeks'],
                'resources': 'Contact local health department, HIV testing centers, or AIDS hotlines for confidential testing and support.'
            },
            'tuberculosis': {
                'keywords': ['tb', 'tuberculosis', 'chest infection', 'persistent cough'],
                'symptoms': ['persistent cough', 'coughing blood', 'night sweats', 'weight loss', 'fever', 'fatigue'],
                'description': 'Tuberculosis (TB) is a bacterial infection that primarily affects the lungs but can affect other parts of the body. It spreads through the air when an infected person coughs or sneezes.',
                'clinical_features': 'Persistent cough lasting more than 2-3 weeks, coughing up blood or sputum, chest pain, weakness, weight loss, fever, night sweats.',
                'prevention': ['BCG vaccination', 'Good ventilation', 'Cover mouth when coughing', 'Complete full treatment course', 'Contact tracing'],
                'treatment': ['6-9 months of antibiotic combination therapy', 'DOTS (Directly Observed Treatment Short-course)', 'Free treatment available in government hospitals'],
                'red_flags': ['Coughing blood', 'Severe weight loss', 'High fever', 'Difficulty breathing'],
                'when_to_seek_help': ['Cough lasting more than 2 weeks', 'Coughing blood', 'Unexplained weight loss', 'Night sweats']
            },
            'malaria': {
                'keywords': ['malaria', 'mosquito fever', 'chills and fever'],
                'symptoms': ['high fever', 'chills', 'sweating', 'headache', 'body aches', 'nausea', 'vomiting'],
                'description': 'Malaria is a mosquito-borne disease caused by Plasmodium parasites. It can be life-threatening if not treated promptly.',
                'clinical_features': 'Cyclic fever with chills and sweating, headache, muscle pain, fatigue, nausea. Severe malaria can cause organ failure.',
                'prevention': ['Sleep under insecticide-treated mosquito nets', 'Use mosquito repellent', 'Eliminate stagnant water', 'Wear long-sleeved clothing', 'Take antimalarial prophylaxis when traveling'],
                'treatment': ['Artemisinin-based combination therapy (ACT)', 'Early diagnosis and treatment is crucial', 'Complete full course of medication'],
                'red_flags': ['Very high fever', 'Altered consciousness', 'Difficulty breathing', 'Severe anemia', 'Multiple organ failure'],
                'when_to_seek_help': ['High fever with chills', 'Recent travel to malaria-endemic area', 'Symptoms not improving with home treatment']
            },
            'dengue': {
                'keywords': ['dengue', 'dengue fever', 'breakbone fever', 'mosquito bite fever'],
                'symptoms': ['high fever', 'severe headache', 'pain behind eyes', 'joint pain', 'muscle pain', 'rash', 'bleeding'],
                'description': 'Dengue is a viral infection transmitted by Aedes mosquitoes. It can range from mild to severe (dengue hemorrhagic fever).',
                'clinical_features': 'Sudden high fever, severe headache, pain behind eyes, joint and muscle pain, rash appearing 2-5 days after fever, nausea/vomiting.',
                'prevention': ['Eliminate mosquito breeding sites', 'Use mosquito repellent', 'Wear protective clothing', 'Use mosquito nets', 'Keep surroundings clean'],
                'treatment': ['No specific antiviral treatment', 'Supportive care with fluids and rest', 'Paracetamol for fever (NOT aspirin or ibuprofen)', 'Monitor platelet count'],
                'red_flags': ['Severe abdominal pain', 'Persistent vomiting', 'Bleeding from gums/nose', 'Blood in vomit/stool', 'Rapid breathing', 'Fatigue/restlessness'],
                'when_to_seek_help': ['Fever with joint/muscle pain', 'Bleeding symptoms', 'Severe abdominal pain', 'Persistent vomiting']
            },
            'covid19': {
                'keywords': ['covid', 'covid-19', 'coronavirus', 'corona', 'sars-cov-2'],
                'symptoms': ['fever', 'cough', 'fatigue', 'loss of taste', 'loss of smell', 'difficulty breathing', 'body aches'],
                'description': 'COVID-19 is a respiratory illness caused by the SARS-CoV-2 virus. Symptoms range from mild to severe.',
                'clinical_features': 'Fever, dry cough, fatigue, loss of taste/smell, shortness of breath, muscle aches. Severe cases may develop pneumonia.',
                'prevention': ['Vaccination', 'Wearing masks in crowded places', 'Hand hygiene', 'Social distancing', 'Good ventilation'],
                'treatment': ['Most cases: rest, fluids, symptom management', 'Antiviral medications for high-risk patients', 'Hospitalization for severe cases', 'Oxygen therapy if needed'],
                'red_flags': ['Difficulty breathing', 'Persistent chest pain', 'Confusion', 'Bluish lips/face', 'Oxygen saturation below 94%'],
                'when_to_seek_help': ['Difficulty breathing', 'Persistent fever', 'Symptoms worsening after initial improvement']
            },
            'typhoid': {
                'keywords': ['typhoid', 'typhoid fever', 'enteric fever'],
                'symptoms': ['sustained fever', 'headache', 'abdominal pain', 'constipation or diarrhea', 'rose spots'],
                'description': 'Typhoid fever is a bacterial infection caused by Salmonella typhi, spread through contaminated food and water.',
                'clinical_features': 'Sustained high fever (stepladder pattern), headache, abdominal discomfort, constipation or diarrhea, rose-colored spots on chest.',
                'prevention': ['Drink safe/boiled water', 'Eat properly cooked food', 'Hand hygiene', 'Typhoid vaccination', 'Proper sanitation'],
                'treatment': ['Antibiotics (fluoroquinolones, azithromycin, ceftriaxone)', 'Fluids and rest', 'Complete full antibiotic course'],
                'red_flags': ['Intestinal perforation', 'Severe abdominal pain', 'Intestinal bleeding', 'Confusion'],
                'when_to_seek_help': ['High persistent fever', 'Severe abdominal pain', 'Blood in stool']
            },
            
            # ========== CHRONIC CONDITIONS ==========
            'diabetes': {
                'keywords': ['diabetes', 'sugar', 'blood sugar', 'diabetic', 'high glucose'],
                'symptoms': ['frequent urination', 'excessive thirst', 'unexplained weight loss', 'fatigue', 'blurred vision', 'slow healing wounds'],
                'description': 'Diabetes is a chronic condition where the body cannot properly process blood sugar (glucose). Type 1 is autoimmune; Type 2 is related to lifestyle and genetics.',
                'clinical_features': 'Polyuria (frequent urination), polydipsia (excessive thirst), polyphagia (increased hunger), fatigue, blurred vision, slow wound healing.',
                'types': ['Type 1 Diabetes: Body does not produce insulin', 'Type 2 Diabetes: Body does not use insulin properly', 'Gestational Diabetes: During pregnancy'],
                'prevention': ['Maintain healthy weight', 'Regular physical activity', 'Balanced diet low in sugar and refined carbs', 'Regular blood sugar monitoring', 'Avoid smoking'],
                'management': [
                    'Regular blood sugar monitoring',
                    'Medication (insulin or oral medications) as prescribed',
                    'Healthy diet with controlled carbohydrates',
                    'Regular exercise',
                    'Foot care and regular check-ups',
                    'Eye and kidney screening annually'
                ],
                'red_flags': ['Very high blood sugar (>300 mg/dL)', 'Diabetic ketoacidosis symptoms', 'Severe hypoglycemia', 'Non-healing foot ulcers'],
                'when_to_seek_help': ['Blood sugar consistently high or low', 'Signs of infection', 'Foot wounds', 'Vision changes']
            },
            'hypertension': {
                'keywords': ['high blood pressure', 'bp', 'hypertension', 'blood pressure high'],
                'symptoms': ['usually no symptoms', 'headache', 'shortness of breath', 'nosebleeds', 'dizziness'],
                'description': 'Hypertension (high blood pressure) is when blood pressure is consistently elevated. It is often called the "silent killer" because it usually has no symptoms.',
                'clinical_features': 'Blood pressure consistently above 140/90 mmHg. Usually asymptomatic until complications develop.',
                'prevention': ['Reduce salt intake', 'Maintain healthy weight', 'Regular exercise', 'Limit alcohol', 'Avoid smoking', 'Manage stress', 'Regular BP monitoring'],
                'management': [
                    'Lifestyle modifications (diet, exercise, weight loss)',
                    'DASH diet (low sodium, high potassium)',
                    'Antihypertensive medications as prescribed',
                    'Regular blood pressure monitoring',
                    'Reduce stress'
                ],
                'red_flags': ['BP above 180/120 mmHg', 'Severe headache', 'Chest pain', 'Vision problems', 'Difficulty breathing'],
                'when_to_seek_help': ['Very high BP readings', 'Symptoms like severe headache or chest pain', 'Medications not controlling BP']
            },
            'asthma': {
                'keywords': ['asthma', 'wheezing', 'breathing difficulty', 'inhaler'],
                'symptoms': ['wheezing', 'shortness of breath', 'chest tightness', 'coughing', 'difficulty breathing at night'],
                'description': 'Asthma is a chronic respiratory condition where airways become inflamed and narrowed, causing breathing difficulties.',
                'clinical_features': 'Recurrent wheezing, breathlessness, chest tightness, and coughing. Symptoms often worse at night or early morning, or triggered by exercise/allergens.',
                'triggers': ['Dust mites', 'Pollen', 'Pet dander', 'Smoke', 'Cold air', 'Exercise', 'Respiratory infections'],
                'management': [
                    'Identify and avoid triggers',
                    'Use controller medications (inhaled corticosteroids) daily',
                    'Keep rescue inhaler available',
                    'Develop asthma action plan with doctor',
                    'Regular follow-up visits'
                ],
                'red_flags': ['Severe breathing difficulty', 'Lips turning blue', 'Rescue inhaler not helping', 'Cannot speak full sentences'],
                'when_to_seek_help': ['Severe asthma attack', 'Symptoms not controlled by medications', 'Waking at night frequently']
            },
            
            # ========== WOMEN'S HEALTH ==========
            'pregnancy': {
                'keywords': ['pregnant', 'pregnancy', 'expecting', 'missed period', 'prenatal'],
                'symptoms': ['missed period', 'nausea', 'breast tenderness', 'fatigue', 'frequent urination'],
                'description': 'Pregnancy is a natural condition requiring regular prenatal care to ensure health of mother and baby.',
                'prenatal_care': [
                    'Regular prenatal check-ups',
                    'Take folic acid and prenatal vitamins',
                    'Eat balanced, nutritious diet',
                    'Avoid alcohol, smoking, and drugs',
                    'Get recommended vaccinations',
                    'Stay physically active with safe exercises'
                ],
                'warning_signs': ['Severe headache', 'Vision changes', 'Severe abdominal pain', 'Vaginal bleeding', 'Decreased fetal movement', 'High blood pressure'],
                'red_flags': ['Heavy vaginal bleeding', 'Severe abdominal pain', 'High fever', 'Seizures', 'Severe swelling'],
                'when_to_seek_help': ['Any warning signs', 'Reduced fetal movement', 'Signs of labor before 37 weeks']
            },
            'menstrual_problems': {
                'keywords': ['period', 'menstrual', 'periods', 'irregular periods', 'heavy periods', 'painful periods'],
                'symptoms': ['irregular cycles', 'heavy bleeding', 'painful cramps', 'missed periods'],
                'description': 'Menstrual problems include irregular cycles, heavy bleeding, painful periods, or absence of periods.',
                'management': [
                    'Track menstrual cycle',
                    'Pain relief with NSAIDs for cramps',
                    'Heat application for pain',
                    'Healthy diet and exercise',
                    'Consult doctor if symptoms are severe or unusual'
                ],
                'red_flags': ['Bleeding through pad/tampon every hour', 'Periods lasting more than 7 days', 'Severe pain not relieved by medication', 'Bleeding between periods'],
                'when_to_seek_help': ['Very heavy or prolonged bleeding', 'Severe pain', 'Periods stopping for 3+ months (if not pregnant)']
            },
            
            # ========== MENTAL HEALTH ==========
            'depression': {
                'keywords': ['depression', 'depressed', 'sad', 'hopeless', 'suicidal thoughts', 'mental health'],
                'symptoms': ['persistent sadness', 'loss of interest', 'fatigue', 'sleep problems', 'appetite changes', 'difficulty concentrating', 'thoughts of death'],
                'description': 'Depression is a common mental health condition characterized by persistent feelings of sadness, hopelessness, and loss of interest in activities.',
                'clinical_features': 'Depressed mood, loss of interest/pleasure, weight changes, sleep disturbances, fatigue, feelings of worthlessness, difficulty concentrating, thoughts of death.',
                'support': [
                    'Talk to someone you trust',
                    'Seek professional help (counselor, psychiatrist)',
                    'Medications can be very effective',
                    'Regular exercise helps',
                    'Maintain social connections',
                    'Avoid alcohol and drugs'
                ],
                'red_flags': ['Thoughts of suicide', 'Self-harm', 'Inability to function daily', 'Psychotic symptoms'],
                'crisis_resources': 'If you are having thoughts of suicide, please reach out to a crisis helpline immediately or go to the nearest hospital.',
                'when_to_seek_help': ['Symptoms lasting more than 2 weeks', 'Difficulty functioning at work/home', 'Thoughts of self-harm']
            },
            'anxiety': {
                'keywords': ['anxiety', 'anxious', 'panic', 'worry', 'nervous', 'panic attack'],
                'symptoms': ['excessive worry', 'restlessness', 'difficulty concentrating', 'sleep problems', 'rapid heartbeat', 'sweating', 'trembling'],
                'description': 'Anxiety disorders involve excessive fear or worry that affects daily functioning. Panic attacks are sudden episodes of intense fear.',
                'management': [
                    'Deep breathing exercises',
                    'Progressive muscle relaxation',
                    'Regular exercise',
                    'Limit caffeine and alcohol',
                    'Cognitive behavioral therapy (CBT)',
                    'Medications if recommended by doctor'
                ],
                'red_flags': ['Panic attacks becoming frequent', 'Unable to leave house', 'Affecting work/relationships significantly'],
                'when_to_seek_help': ['Anxiety interfering with daily life', 'Physical symptoms like chest pain', 'Unable to control worry']
            },
            
            # ========== SKIN CONDITIONS ==========
            'skin_rash': {
                'keywords': ['rash', 'skin rash', 'itching', 'hives', 'eczema', 'skin problem'],
                'symptoms': ['redness', 'itching', 'bumps', 'blisters', 'dry skin', 'scaling'],
                'description': 'Skin rashes can have many causes including allergies, infections, autoimmune conditions, or irritants.',
                'common_causes': ['Allergic reactions', 'Eczema', 'Psoriasis', 'Fungal infections', 'Viral infections', 'Contact dermatitis'],
                'management': [
                    'Identify and avoid triggers',
                    'Keep skin moisturized',
                    'Avoid scratching',
                    'Antihistamines for itching',
                    'Topical steroids if prescribed'
                ],
                'red_flags': ['Widespread rash with fever', 'Difficulty breathing with rash', 'Rapidly spreading rash', 'Blisters covering large area'],
                'when_to_seek_help': ['Rash not improving after 1-2 weeks', 'Signs of infection', 'Rash with fever']
            },
            
            # ========== DIGESTIVE DISORDERS ==========
            'acidity': {
                'keywords': ['acidity', 'acid reflux', 'heartburn', 'gerd', 'indigestion', 'stomach burning'],
                'symptoms': ['burning sensation in chest', 'sour taste', 'difficulty swallowing', 'regurgitation', 'bloating'],
                'description': 'Acidity or acid reflux occurs when stomach acid flows back into the esophagus, causing burning sensation and discomfort.',
                'management': [
                    'Eat smaller, more frequent meals',
                    'Avoid spicy, fatty, and acidic foods',
                    'Do not lie down immediately after eating',
                    'Elevate head while sleeping',
                    'Avoid smoking and alcohol',
                    'Antacids for quick relief',
                    'Proton pump inhibitors if chronic'
                ],
                'red_flags': ['Difficulty swallowing', 'Vomiting blood', 'Black stools', 'Severe chest pain', 'Unexplained weight loss'],
                'when_to_seek_help': ['Symptoms occurring more than twice weekly', 'Not responding to antacids', 'Warning signs present']
            },
            
            # ========== COMMON AILMENTS ==========
            'common_cold': {
                'keywords': ['cold', 'runny nose', 'sneezing', 'stuffy nose', 'common cold'],
                'symptoms': ['runny nose', 'sneezing', 'sore throat', 'mild cough', 'mild fever', 'body aches'],
                'description': 'The common cold is a viral infection of the upper respiratory tract. It is usually mild and self-limiting.',
                'management': [
                    'Rest and stay hydrated',
                    'Warm fluids like soup or tea',
                    'Gargle with warm salt water',
                    'Over-the-counter decongestants',
                    'Honey for cough (not for children under 1 year)',
                    'Paracetamol for fever/body aches'
                ],
                'prevention': ['Wash hands frequently', 'Avoid close contact with sick people', 'Do not touch face with unwashed hands'],
                'red_flags': ['High fever', 'Symptoms lasting more than 10 days', 'Difficulty breathing', 'Worsening symptoms'],
                'when_to_seek_help': ['Fever above 103°F', 'Symptoms not improving after a week', 'Difficulty breathing']
            },
            'diarrhea': {
                'keywords': ['diarrhea', 'loose motion', 'loose stools', 'watery stools', 'stomach upset'],
                'symptoms': ['frequent loose stools', 'abdominal cramps', 'nausea', 'dehydration signs'],
                'description': 'Diarrhea is characterized by loose, watery stools occurring more frequently than usual. Can be caused by infections, food, or medications.',
                'management': [
                    'Oral Rehydration Solution (ORS) - most important!',
                    'Drink plenty of fluids',
                    'Eat bland foods (rice, bananas, toast)',
                    'Avoid dairy, fatty, and spicy foods',
                    'Zinc supplements for children',
                    'Probiotics may help'
                ],
                'red_flags': ['Blood in stool', 'Severe dehydration', 'High fever', 'Diarrhea lasting more than 3 days', 'Unable to keep fluids down'],
                'when_to_seek_help': ['Signs of severe dehydration', 'Blood in stool', 'High fever', 'Not improving after 2-3 days']
            },
            
            # ========== EMERGENCY CONDITIONS ==========
            'heart_attack': {
                'keywords': ['heart attack', 'cardiac arrest', 'myocardial infarction', 'mi', 'heart problem'],
                'symptoms': ['chest pain', 'arm pain', 'jaw pain', 'shortness of breath', 'sweating', 'nausea'],
                'description': '⚠️ EMERGENCY: Heart attack occurs when blood flow to the heart is blocked. This is a life-threatening emergency requiring immediate medical attention.',
                'clinical_features': 'Crushing chest pain, pain radiating to left arm/jaw/back, shortness of breath, cold sweats, nausea, anxiety, feeling of impending doom.',
                'immediate_actions': [
                    '🚨 CALL EMERGENCY SERVICES IMMEDIATELY (108/102/911)',
                    'Chew an aspirin if available and not allergic',
                    'Sit or lie down in comfortable position',
                    'Loosen tight clothing',
                    'Stay calm and wait for emergency help',
                    'If unconscious and not breathing, start CPR'
                ],
                'prevention': ['Healthy diet low in saturated fats', 'Regular exercise', 'No smoking', 'Control blood pressure and diabetes', 'Manage stress', 'Regular health check-ups'],
                'red_flags': ['Severe chest pain', 'Pain radiating to arm/jaw', 'Difficulty breathing', 'Loss of consciousness'],
                'when_to_seek_help': ['ANY chest pain - call emergency immediately', 'Do not drive yourself to hospital']
            },
            'stroke': {
                'keywords': ['stroke', 'brain attack', 'paralysis', 'face drooping', 'slurred speech'],
                'symptoms': ['sudden numbness', 'confusion', 'trouble speaking', 'vision problems', 'severe headache', 'dizziness'],
                'description': '⚠️ EMERGENCY: Stroke occurs when blood supply to brain is interrupted. Act FAST - every minute counts! Brain cells die rapidly without blood.',
                'clinical_features': 'Use FAST: Face drooping, Arm weakness, Speech difficulty, Time to call emergency. Sudden severe headache, confusion, vision loss.',
                'immediate_actions': [
                    '🚨 CALL EMERGENCY IMMEDIATELY - Time is critical!',
                    'Note the time symptoms started (important for treatment)',
                    'Do NOT give food or water (risk of choking)',
                    'Keep person comfortable and still',
                    'If unconscious, place in recovery position',
                    'Be prepared to do CPR if needed'
                ],
                'prevention': ['Control blood pressure', 'Manage diabetes', 'Healthy diet', 'Regular exercise', 'No smoking', 'Limit alcohol', 'Treat atrial fibrillation'],
                'red_flags': ['Sudden face drooping', 'Arm weakness', 'Speech problems', 'Sudden severe headache', 'Vision loss'],
                'when_to_seek_help': ['Call emergency IMMEDIATELY for any stroke symptoms', 'Treatment within 3-4.5 hours critical']
            },
            'meningitis': {
                'keywords': ['meningitis', 'brain fever', 'neck stiffness', 'brain infection'],
                'symptoms': ['severe headache', 'high fever', 'stiff neck', 'sensitivity to light', 'confusion', 'rash'],
                'description': '⚠️ SERIOUS: Meningitis is inflammation of membranes around brain and spinal cord. Can be life-threatening. Bacterial meningitis is a medical emergency.',
                'clinical_features': 'Severe headache, high fever, stiff neck (unable to touch chin to chest), photophobia, altered consciousness, petechial rash (does not blanch when pressed).',
                'prevention': ['Vaccination (Meningococcal, Hib, Pneumococcal)', 'Good hygiene', 'Avoid sharing personal items', 'Maintain strong immune system'],
                'treatment': ['Hospitalization required', 'IV antibiotics for bacterial meningitis', 'Supportive care', 'Close contacts may need preventive antibiotics'],
                'red_flags': ['Severe headache with fever', 'Stiff neck', 'Rash that does not fade under pressure', 'Confusion', 'Seizures'],
                'when_to_seek_help': ['Immediately for any suspected meningitis symptoms', 'Do not wait - can progress rapidly']
            },
            'appendicitis': {
                'keywords': ['appendicitis', 'appendix', 'right side stomach pain', 'lower right pain'],
                'symptoms': ['pain around navel moving to right lower abdomen', 'nausea', 'vomiting', 'fever', 'loss of appetite'],
                'description': '⚠️ URGENT: Appendicitis is inflammation of the appendix. Requires surgical treatment. If untreated, appendix can rupture causing serious complications.',
                'clinical_features': 'Pain starting around navel, then localizing to right lower quadrant. Rebound tenderness, fever, nausea/vomiting, loss of appetite.',
                'treatment': ['Surgery (appendectomy) is standard treatment', 'Antibiotics', 'Hospitalization required', 'Do not eat or drink before surgery'],
                'red_flags': ['Severe abdominal pain', 'Pain suddenly worsening then improving (possible rupture)', 'High fever', 'Rigid abdomen'],
                'when_to_seek_help': ['Immediately for severe right-sided abdominal pain', 'Do not take pain medications that may mask symptoms']
            },
            'pneumonia': {
                'keywords': ['pneumonia', 'lung infection', 'chest infection'],
                'symptoms': ['cough with phlegm', 'fever', 'difficulty breathing', 'chest pain', 'fatigue'],
                'description': 'Pneumonia is a lung infection that can be caused by bacteria, viruses, or fungi. Can range from mild to life-threatening, especially in elderly and immunocompromised.',
                'clinical_features': 'Cough with sputum (may be yellow/green/blood-tinged), fever, shortness of breath, chest pain worse with breathing, fatigue, confusion (in elderly).',
                'prevention': ['Pneumococcal vaccination', 'Flu vaccination', 'Good hand hygiene', 'No smoking', 'Healthy lifestyle'],
                'treatment': ['Antibiotics for bacterial pneumonia', 'Rest and fluids', 'Fever management', 'Hospitalization for severe cases', 'Oxygen therapy if needed'],
                'red_flags': ['Difficulty breathing', 'Chest pain', 'High fever', 'Confusion', 'Bluish lips/fingernails'],
                'when_to_seek_help': ['Difficulty breathing', 'High fever not responding to medication', 'Coughing blood', 'Confusion']
            },
            'kidney_stones': {
                'keywords': ['kidney stone', 'renal calculus', 'kidney pain', 'back pain radiating'],
                'symptoms': ['severe back/side pain', 'pain radiating to groin', 'blood in urine', 'nausea', 'painful urination'],
                'description': 'Kidney stones are hard deposits of minerals and salts that form inside kidneys. Can cause severe pain when passing through urinary tract.',
                'clinical_features': 'Severe colicky pain in back/flank radiating to groin, hematuria (blood in urine), nausea/vomiting, painful urination, frequent urination.',
                'prevention': ['Drink plenty of water (2-3 liters daily)', 'Reduce salt intake', 'Limit animal protein', 'Avoid excess oxalate-rich foods if prone to stones'],
                'treatment': ['Pain management', 'Hydration', 'Alpha-blockers to help pass stones', 'Lithotripsy for larger stones', 'Surgery for very large stones'],
                'red_flags': ['Fever with kidney stone pain (infection)', 'Unable to pass urine', 'Severe uncontrolled pain', 'Blood in urine'],
                'when_to_seek_help': ['Severe pain', 'Fever', 'Blood in urine', 'Unable to urinate']
            },
            'sepsis': {
                'keywords': ['sepsis', 'blood poisoning', 'septic shock', 'severe infection'],
                'symptoms': ['high fever or low temperature', 'rapid heart rate', 'rapid breathing', 'confusion', 'extreme pain'],
                'description': '⚠️ LIFE-THREATENING: Sepsis is a life-threatening response to infection where body attacks its own tissues. Requires immediate emergency treatment.',
                'clinical_features': 'Fever >101°F or <96.8°F, heart rate >90, respiratory rate >20, confusion, decreased urine output, mottled skin, low blood pressure.',
                'immediate_actions': [
                    '🚨 CALL EMERGENCY IMMEDIATELY',
                    'This is a medical emergency',
                    'Early treatment dramatically improves survival',
                    'Note symptoms and time of onset'
                ],
                'red_flags': ['Fever with confusion', 'Rapid breathing', 'Rapid heart rate', 'Cold/clammy skin', 'Decreased urination'],
                'when_to_seek_help': ['IMMEDIATELY - sepsis can progress to organ failure within hours']
            },
            
            # ========== ADVANCED CHRONIC CONDITIONS ==========
            'thyroid_disorders': {
                'keywords': ['thyroid', 'hypothyroid', 'hyperthyroid', 'goiter', 'thyroid problem'],
                'symptoms': ['weight changes', 'fatigue', 'temperature sensitivity', 'hair loss', 'mood changes'],
                'description': 'Thyroid disorders affect the thyroid gland which controls metabolism. Can be underactive (hypothyroidism) or overactive (hyperthyroidism).',
                'types': [
                    'Hypothyroidism: Underactive thyroid - fatigue, weight gain, cold intolerance, depression',
                    'Hyperthyroidism: Overactive thyroid - weight loss, rapid heartbeat, anxiety, heat intolerance'
                ],
                'prevention': ['Adequate iodine intake', 'Regular check-ups if family history', 'Avoid excessive soy if thyroid issues'],
                'management': ['Thyroid function tests (TSH, T3, T4)', 'Hormone replacement for hypothyroidism', 'Anti-thyroid medications for hyperthyroidism', 'Regular monitoring'],
                'red_flags': ['Severe fatigue', 'Rapid/irregular heartbeat', 'Difficulty breathing', 'Sudden weight changes'],
                'when_to_seek_help': ['Unexplained weight changes', 'Persistent fatigue', 'Neck swelling', 'Irregular heartbeat']
            },
            'arthritis': {
                'keywords': ['arthritis', 'joint pain', 'joint swelling', 'rheumatoid', 'osteoarthritis'],
                'symptoms': ['joint pain', 'joint stiffness', 'swelling', 'reduced range of motion', 'warmth around joints'],
                'description': 'Arthritis refers to inflammation of joints causing pain and stiffness. Common types include osteoarthritis (wear and tear) and rheumatoid arthritis (autoimmune).',
                'types': [
                    'Osteoarthritis: Degenerative joint disease, common in older adults',
                    'Rheumatoid Arthritis: Autoimmune condition affecting joint lining',
                    'Gout: Caused by uric acid crystal deposits in joints'
                ],
                'management': [
                    'Regular gentle exercise',
                    'Maintain healthy weight',
                    'Hot/cold therapy',
                    'Pain relief medications',
                    'Physical therapy',
                    'Disease-modifying drugs for rheumatoid arthritis'
                ],
                'red_flags': ['Sudden severe joint pain', 'Joint redness and warmth with fever', 'Inability to move joint'],
                'when_to_seek_help': ['Persistent joint pain', 'Joint swelling not improving', 'Morning stiffness lasting over an hour']
            },
            'cancer_warning_signs': {
                'keywords': ['cancer', 'tumor', 'lump', 'cancer symptoms', 'oncology'],
                'symptoms': ['unexplained weight loss', 'persistent fatigue', 'lumps', 'changes in skin', 'persistent cough'],
                'description': '⚠️ Cancer warning signs should be evaluated promptly. Early detection significantly improves outcomes for most cancers.',
                'warning_signs': [
                    'Unexplained weight loss (>10 lbs without trying)',
                    'Persistent fatigue not relieved by rest',
                    'New lumps or masses anywhere on body',
                    'Changes in skin moles (ABCDE rule)',
                    'Persistent cough or hoarseness',
                    'Changes in bowel or bladder habits',
                    'Non-healing sores',
                    'Unusual bleeding or discharge',
                    'Difficulty swallowing'
                ],
                'prevention': [
                    'No smoking/tobacco',
                    'Limit alcohol',
                    'Maintain healthy weight',
                    'Regular exercise',
                    'Protect skin from sun',
                    'Vaccinations (HPV, Hepatitis B)',
                    'Regular screening as recommended'
                ],
                'red_flags': ['Rapidly growing lump', 'Unexplained weight loss', 'Blood in stool/urine/cough', 'Persistent unexplained pain'],
                'when_to_seek_help': ['Any persistent unexplained symptoms', 'New lumps', 'Changes in existing moles', 'Unexplained weight loss']
            },
            'anemia': {
                'keywords': ['anemia', 'low hemoglobin', 'iron deficiency', 'pale', 'weakness'],
                'symptoms': ['fatigue', 'weakness', 'pale skin', 'shortness of breath', 'dizziness', 'cold hands and feet'],
                'description': 'Anemia occurs when blood lacks enough healthy red blood cells or hemoglobin. Common causes include iron deficiency, vitamin deficiency, or chronic disease.',
                'types': ['Iron-deficiency anemia', 'Vitamin B12 deficiency', 'Folic acid deficiency', 'Chronic disease anemia', 'Hemolytic anemia'],
                'prevention': ['Iron-rich diet (leafy greens, meat, legumes)', 'Vitamin C with iron for absorption', 'B12 for vegetarians', 'Regular health check-ups'],
                'management': ['Iron supplements if iron-deficient', 'B12 injections if deficient', 'Treat underlying cause', 'Diet modifications', 'Blood transfusion in severe cases'],
                'red_flags': ['Severe fatigue', 'Chest pain', 'Rapid heartbeat', 'Shortness of breath at rest'],
                'when_to_seek_help': ['Persistent fatigue', 'Pale skin', 'Shortness of breath', 'Dizziness']
            },

            # ========== CARDIOVASCULAR DISEASES ==========
            'coronary_artery_disease': {
                'keywords': ['coronary artery disease', 'cad', 'heart disease', 'blocked arteries', 'atherosclerosis'],
                'symptoms': ['chest pain', 'shortness of breath', 'fatigue', 'palpitations', 'dizziness'],
                'description': 'Coronary artery disease (CAD) is a condition where plaque builds up in the coronary arteries, reducing blood flow to the heart muscle.',
                'prevention': ['Low-fat diet', 'Regular exercise', 'No smoking', 'Control blood pressure and diabetes', 'Healthy weight'],
                'management': ['Medications (statins, beta-blockers, ACE inhibitors)', 'Lifestyle changes', 'Angioplasty or bypass surgery if severe'],
                'red_flags': ['Chest pain at rest', 'Severe shortness of breath', 'Fainting', 'Rapid heartbeat'],
                'when_to_seek_help': ['New chest pain', 'Worsening symptoms', 'Symptoms not controlled by medications']
            },
            'hypertrophic_cardiomyopathy': {
                'keywords': ['hypertrophic cardiomyopathy', 'hcm', 'thick heart muscle', 'enlarged heart'],
                'symptoms': ['chest pain', 'shortness of breath', 'fatigue', 'dizziness', 'fainting', 'palpitations'],
                'description': 'Hypertrophic cardiomyopathy (HCM) is a condition where the heart muscle becomes abnormally thick, making it harder for the heart to pump blood.',
                'prevention': ['Genetic counseling for families', 'Regular screening for family members', 'Avoid strenuous exercise in severe cases'],
                'management': ['Medications (beta-blockers, calcium channel blockers)', 'Implantable defibrillator for high-risk patients', 'Septal myectomy surgery if severe'],
                'red_flags': ['Sudden fainting', 'Severe chest pain', 'Difficulty breathing at rest'],
                'when_to_seek_help': ['Fainting episodes', 'Severe symptoms', 'Family history of sudden cardiac death']
            },
            'arrhythmia': {
                'keywords': ['arrhythmia', 'irregular heartbeat', 'palpitations', 'atrial fibrillation', 'afib'],
                'symptoms': ['irregular heartbeat', 'palpitations', 'dizziness', 'fatigue', 'shortness of breath', 'chest pain'],
                'description': 'Arrhythmia is an abnormal heart rhythm. Atrial fibrillation (AFib) is the most common type, where the heart beats irregularly and often rapidly.',
                'prevention': ['Control blood pressure', 'Maintain healthy weight', 'Limit alcohol and caffeine', 'Regular exercise', 'Treat sleep apnea'],
                'management': ['Medications (beta-blockers, anti-arrhythmics, blood thinners)', 'Cardioversion', 'Catheter ablation', 'Pacemaker or defibrillator'],
                'red_flags': ['Severe dizziness', 'Fainting', 'Chest pain with arrhythmia', 'Shortness of breath'],
                'when_to_seek_help': ['Irregular heartbeat persisting', 'Dizziness or fainting', 'Chest pain']
            },

            # ========== RESPIRATORY DISEASES ==========
            'chronic_obstructive_pulmonary_disease': {
                'keywords': ['copd', 'chronic obstructive pulmonary disease', 'emphysema', 'chronic bronchitis', 'lung disease'],
                'symptoms': ['chronic cough', 'shortness of breath', 'wheezing', 'chest tightness', 'frequent respiratory infections'],
                'description': 'COPD is a progressive lung disease that makes breathing difficult. It includes emphysema and chronic bronchitis, usually caused by smoking.',
                'prevention': ['No smoking', 'Avoid air pollution', 'Vaccinations (flu, pneumococcal)', 'Healthy lifestyle'],
                'management': ['Bronchodilators', 'Steroids (inhaled)', 'Oxygen therapy for severe cases', 'Pulmonary rehabilitation', 'Lung transplant in severe cases'],
                'red_flags': ['Severe shortness of breath', 'Blue lips/fingernails', 'Confusion', 'Fever with increased symptoms'],
                'when_to_seek_help': ['Worsening shortness of breath', 'Increased cough or sputum', 'Fever']
            },
            'asthma': {
                'keywords': ['asthma', 'wheezing', 'breathing difficulty', 'inhaler'],
                'symptoms': ['wheezing', 'shortness of breath', 'chest tightness', 'coughing', 'difficulty breathing at night'],
                'description': 'Asthma is a chronic respiratory condition where airways become inflamed and narrowed, causing breathing difficulties.',
                'triggers': ['Dust mites', 'Pollen', 'Pet dander', 'Smoke', 'Cold air', 'Exercise', 'Respiratory infections'],
                'prevention': ['Identify and avoid triggers', 'Take controller medications regularly', 'Get flu vaccine'],
                'management': ['Controller medications (inhaled corticosteroids)', 'Rescue inhaler for symptoms', 'Allergy medications', 'Avoid triggers'],
                'red_flags': ['Severe breathing difficulty', 'Lips turning blue', 'Rescue inhaler not helping', 'Cannot speak full sentences'],
                'when_to_seek_help': ['Severe asthma attack', 'Symptoms not controlled by medications', 'Waking at night frequently']
            },
            'lung_cancer': {
                'keywords': ['lung cancer', 'lung tumor', 'lung carcinoma', 'bronchogenic carcinoma'],
                'symptoms': ['persistent cough', 'coughing blood', 'chest pain', 'shortness of breath', 'weight loss', 'fatigue'],
                'description': 'Lung cancer is cancer that starts in the lungs. It is the leading cause of cancer deaths worldwide, strongly linked to smoking.',
                'prevention': ['No smoking', 'Avoid secondhand smoke', 'Limit radiation exposure', 'Healthy diet', 'Regular exercise'],
                'management': ['Surgery for early-stage', 'Chemotherapy', 'Radiation therapy', 'Targeted therapy', 'Immunotherapy', 'Palliative care'],
                'red_flags': ['Coughing blood', 'Unexplained weight loss', 'Persistent chest pain', 'New onset wheezing'],
                'when_to_seek_help': ['Persistent cough >3 weeks', 'Coughing blood', 'Unexplained weight loss', 'Chest pain']
            },

            # ========== NEUROLOGICAL DISEASES ==========
            'epilepsy': {
                'keywords': ['epilepsy', 'seizures', 'fits', 'convulsions', 'epileptic'],
                'symptoms': ['seizures', 'loss of consciousness', 'muscle jerks', 'confusion', 'fatigue after seizure'],
                'description': 'Epilepsy is a neurological disorder characterized by recurrent seizures. Seizures are caused by abnormal electrical activity in the brain.',
                'prevention': ['Take medications as prescribed', 'Adequate sleep', 'Avoid triggers (stress, alcohol, flashing lights)', 'Regular medical follow-up'],
                'management': ['Antiepileptic medications', 'Surgery for some cases', 'Vagus nerve stimulation', 'Ketogenic diet for some children', 'Avoid seizure triggers'],
                'red_flags': ['Frequent seizures', 'Injury during seizure', 'Status epilepticus (continuous seizure)', 'Post-ictal confusion lasting hours'],
                'when_to_seek_help': ['First seizure', 'Change in seizure pattern', 'Injury during seizure', 'Seizures not controlled by medication']
            },
            'migraine': {
                'keywords': ['migraine', 'severe headache', 'migraine headache', 'vascular headache'],
                'symptoms': ['severe headache', 'nausea', 'vomiting', 'sensitivity to light', 'sensitivity to sound', 'aura'],
                'description': 'Migraine is a neurological condition characterized by intense, debilitating headaches often accompanied by nausea and sensitivity to light and sound.',
                'prevention': ['Identify and avoid triggers', 'Regular sleep schedule', 'Stress management', 'Regular exercise', 'Certain medications (prophylactic)'],
                'management': ['Acute medications (triptans, NSAIDs)', 'Anti-nausea medications', 'Rest in dark, quiet room', 'Cold compress', 'Prophylactic medications for frequent migraines'],
                'red_flags': ['Sudden severe headache (worst ever)', 'Headache with neurological symptoms', 'Headache with fever', 'New onset after age 50'],
                'when_to_seek_help': ['Headache interfering with daily life', 'Increasing frequency or severity', 'New associated symptoms']
            },
            'multiple_sclerosis': {
                'keywords': ['multiple sclerosis', 'ms', 'demyelinating disease', 'neurological disease'],
                'symptoms': ['vision problems', 'numbness', 'tingling', 'weakness', 'fatigue', 'balance problems', 'cognitive changes'],
                'description': 'Multiple sclerosis (MS) is an autoimmune disease where the immune system attacks the protective covering of nerves, causing communication problems between brain and body.',
                'prevention': ['No specific prevention', 'Vitamin D supplementation may help', 'Healthy lifestyle', 'Avoid smoking'],
                'management': ['Disease-modifying therapies (DMTs)', 'Symptom management medications', 'Physical therapy', 'Occupational therapy', 'Regular monitoring'],
                'red_flags': ['Rapid progression of symptoms', 'Severe weakness', 'Vision loss', 'Balance problems causing falls'],
                'when_to_seek_help': ['New neurological symptoms', 'Worsening of existing symptoms', 'Side effects from medications']
            },

            # ========== ENDOCRINE DISEASES ==========
            'diabetes_type_1': {
                'keywords': ['type 1 diabetes', 'insulin dependent diabetes', 'juvenile diabetes', 't1d'],
                'symptoms': ['frequent urination', 'excessive thirst', 'unexplained weight loss', 'fatigue', 'blurred vision', 'slow healing'],
                'description': 'Type 1 diabetes is an autoimmune condition where the pancreas produces little or no insulin. It usually develops in childhood or young adulthood.',
                'prevention': ['No known prevention', 'Genetic factors play role', 'Early detection important'],
                'management': ['Multiple daily insulin injections', 'Blood sugar monitoring', 'Carbohydrate counting', 'Regular exercise', 'Healthy diet'],
                'red_flags': ['Very high blood sugar (>300 mg/dL)', 'Diabetic ketoacidosis (DKA)', 'Severe hypoglycemia', 'Frequent infections'],
                'when_to_seek_help': ['Blood sugar consistently high or low', 'Signs of DKA (fruity breath, nausea)', 'Severe hypoglycemia']
            },
            'diabetes_type_2': {
                'keywords': ['type 2 diabetes', 'adult onset diabetes', 't2d', 'insulin resistance'],
                'symptoms': ['frequent urination', 'excessive thirst', 'fatigue', 'blurred vision', 'slow healing', 'tingling in hands/feet'],
                'description': 'Type 2 diabetes is a metabolic disorder where the body becomes resistant to insulin or doesn\'t produce enough insulin. Often linked to lifestyle factors.',
                'prevention': ['Maintain healthy weight', 'Regular exercise', 'Healthy diet low in sugar', 'No smoking', 'Limit alcohol'],
                'management': ['Oral medications or insulin', 'Blood sugar monitoring', 'Weight management', 'Regular exercise', 'Healthy diet', 'Regular screening for complications'],
                'red_flags': ['Very high blood sugar', 'Signs of complications (eye, kidney, nerve problems)', 'Foot ulcers', 'Frequent infections'],
                'when_to_seek_help': ['Blood sugar not controlled', 'Signs of complications', 'New symptoms']
            },
            'hyperthyroidism': {
                'keywords': ['hyperthyroidism', 'overactive thyroid', 'thyrotoxicosis', 'graves disease'],
                'symptoms': ['weight loss', 'rapid heartbeat', 'heat intolerance', 'tremor', 'anxiety', 'sweating', 'diarrhea'],
                'description': 'Hyperthyroidism occurs when the thyroid gland produces too much thyroid hormone, speeding up the body\'s metabolism.',
                'prevention': ['Iodine supplementation if deficient', 'Avoid excess iodine intake', 'Regular thyroid function monitoring'],
                'management': ['Anti-thyroid medications', 'Radioactive iodine therapy', 'Thyroidectomy (surgery)', 'Beta-blockers for symptoms'],
                'red_flags': ['Rapid heartbeat', 'Severe weight loss', 'Thyroid eye disease', 'Thyroid storm (medical emergency)'],
                'when_to_seek_help': ['Symptoms interfering with daily life', 'Severe symptoms', 'Weight loss despite good appetite']
            },
            'hypothyroidism': {
                'keywords': ['hypothyroidism', 'underactive thyroid', 'low thyroid', 'hashimotos'],
                'symptoms': ['weight gain', 'fatigue', 'cold intolerance', 'dry skin', 'constipation', 'depression', 'hair loss'],
                'description': 'Hypothyroidism occurs when the thyroid gland doesn\'t produce enough thyroid hormone, slowing down the body\'s metabolism.',
                'prevention': ['Adequate iodine intake', 'Regular thyroid monitoring', 'Treatment of thyroiditis'],
                'management': ['Thyroid hormone replacement (levothyroxine)', 'Regular thyroid function tests', 'Dose adjustment as needed'],
                'red_flags': ['Severe fatigue', 'Weight gain', 'Depression', 'Myxedema coma (rare emergency)'],
                'when_to_seek_help': ['Symptoms not improving with treatment', 'New symptoms', 'Pregnancy (dose adjustment needed)']
            },

            # ========== GASTROINTESTINAL DISEASES ==========
            'irritable_bowel_syndrome': {
                'keywords': ['ibs', 'irritable bowel syndrome', 'spastic colon', 'functional bowel disorder'],
                'symptoms': ['abdominal pain', 'bloating', 'gas', 'diarrhea', 'constipation', 'alternating diarrhea and constipation'],
                'description': 'IBS is a common disorder affecting the large intestine, causing abdominal pain, cramping, bloating, gas, diarrhea, and constipation.',
                'prevention': ['Stress management', 'Regular exercise', 'Adequate fiber intake', 'Probiotics', 'Avoid trigger foods'],
                'management': ['Dietary changes (increase fiber, avoid triggers)', 'Antispasmodic medications', 'Antidepressants (low dose)', 'Probiotics', 'Stress management'],
                'red_flags': ['Blood in stool', 'Unexplained weight loss', 'Severe pain', 'Fever', 'Anemia'],
                'when_to_seek_help': ['Severe symptoms', 'Symptoms not responding to treatment', 'New symptoms']
            },
            'crohns_disease': {
                'keywords': ['crohns disease', 'crohns', 'inflammatory bowel disease', 'ibd'],
                'symptoms': ['abdominal pain', 'diarrhea', 'weight loss', 'fatigue', 'fever', 'mouth sores'],
                'description': 'Crohn\'s disease is a chronic inflammatory bowel disease that can affect any part of the gastrointestinal tract from mouth to anus.',
                'prevention': ['No known prevention', 'Avoid smoking', 'Healthy diet', 'Stress management'],
                'management': ['Anti-inflammatory medications', 'Immunosuppressants', 'Biologic therapies', 'Surgery for complications', 'Nutritional support'],
                'red_flags': ['Severe abdominal pain', 'Blood in stool', 'High fever', 'Signs of intestinal obstruction', 'Weight loss'],
                'when_to_seek_help': ['Severe flare-ups', 'Signs of complications', 'Medications not working']
            },
            'ulcerative_colitis': {
                'keywords': ['ulcerative colitis', 'uc', 'inflammatory bowel disease', 'ibd'],
                'symptoms': ['bloody diarrhea', 'abdominal pain', 'urgency to defecate', 'weight loss', 'fatigue'],
                'description': 'Ulcerative colitis is a chronic inflammatory bowel disease affecting the colon and rectum, causing ulcers and inflammation.',
                'prevention': ['No known prevention', 'Avoid smoking', 'Healthy diet', 'Stress management'],
                'management': ['Anti-inflammatory medications (5-ASA)', 'Steroids for flares', 'Immunosuppressants', 'Biologics', 'Surgery (colectomy) if severe'],
                'red_flags': ['Severe bleeding', 'High fever', 'Severe abdominal pain', 'Signs of toxic megacolon'],
                'when_to_seek_help': ['Severe flare-ups', 'Heavy bleeding', 'High fever', 'Severe pain']
            },
            'gastroesophageal_reflux_disease': {
                'keywords': ['gerd', 'acid reflux', 'heartburn', 'reflux', 'hiatal hernia'],
                'symptoms': ['heartburn', 'regurgitation', 'chest pain', 'difficulty swallowing', 'chronic cough', 'hoarse voice'],
                'description': 'GERD occurs when stomach acid frequently flows back into the esophagus, causing symptoms like heartburn and regurgitation.',
                'prevention': ['Avoid trigger foods (spicy, fatty, acidic)', 'Eat smaller meals', 'Don\'t lie down after eating', 'Maintain healthy weight', 'Elevate head of bed'],
                'management': ['Antacids', 'H2 blockers', 'Proton pump inhibitors (PPIs)', 'Lifestyle modifications', 'Surgery for severe cases'],
                'red_flags': ['Difficulty swallowing', 'Unexplained weight loss', 'Vomiting blood', 'Black stools'],
                'when_to_seek_help': ['Symptoms not responding to medications', 'Difficulty swallowing', 'Chest pain']
            },

            # ========== MUSCULOSKELETAL DISEASES ==========
            'osteoarthritis': {
                'keywords': ['osteoarthritis', 'oa', 'arthritis', 'joint pain', 'degenerative arthritis'],
                'symptoms': ['joint pain', 'stiffness', 'reduced range of motion', 'swelling', 'crepitus'],
                'description': 'Osteoarthritis is the most common form of arthritis, characterized by degeneration of joint cartilage and underlying bone.',
                'prevention': ['Maintain healthy weight', 'Regular exercise', 'Avoid joint injury', 'Proper posture and body mechanics'],
                'management': ['Pain medications (NSAIDs, acetaminophen)', 'Physical therapy', 'Weight management', 'Joint injections', 'Surgery for severe cases'],
                'red_flags': ['Severe pain limiting function', 'Joint deformity', 'Signs of infection (redness, warmth, fever)'],
                'when_to_seek_help': ['Pain interfering with daily activities', 'Joint swelling', 'Reduced mobility']
            },
            'rheumatoid_arthritis': {
                'keywords': ['rheumatoid arthritis', 'ra', 'autoimmune arthritis', 'inflammatory arthritis'],
                'symptoms': ['joint pain', 'swelling', 'stiffness', 'fatigue', 'fever', 'weight loss'],
                'description': 'Rheumatoid arthritis is an autoimmune disease causing chronic inflammation of the joints and potentially other organs.',
                'prevention': ['No known prevention', 'Avoid smoking', 'Healthy lifestyle', 'Early treatment important'],
                'management': ['DMARDs (disease-modifying antirheumatic drugs)', 'NSAIDs for pain', 'Steroids', 'Physical therapy', 'Surgery if needed'],
                'red_flags': ['Severe joint pain and swelling', 'Fever', 'Weight loss', 'Extra-articular manifestations (eyes, lungs, heart)'],
                'when_to_seek_help': ['Persistent joint symptoms', 'Morning stiffness >30 minutes', 'Multiple joint involvement']
            },
            'gout': {
                'keywords': ['gout', 'gouty arthritis', 'uric acid', 'podagra', 'tophi'],
                'symptoms': ['severe joint pain', 'swelling', 'redness', 'warmth', 'sudden onset pain'],
                'description': 'Gout is a form of arthritis caused by high levels of uric acid in the blood, leading to crystal formation in joints.',
                'prevention': ['Low-purine diet', 'Limit alcohol', 'Maintain healthy weight', 'Stay hydrated', 'Avoid certain medications'],
                'management': ['NSAIDs for acute attacks', 'Colchicine', 'Corticosteroids', 'Uric acid-lowering medications (allopurinol)', 'Lifestyle changes'],
                'red_flags': ['Severe pain not responding to treatment', 'Signs of infection', 'Kidney stones', 'Tophi formation'],
                'when_to_seek_help': ['Acute gout attack', 'Frequent attacks', 'Joint damage from recurrent gout']
            },

            # ========== SKIN DISEASES ==========
            'psoriasis': {
                'keywords': ['psoriasis', 'psoriatic', 'scaly skin', 'plaques', 'autoimmune skin disease'],
                'symptoms': ['red patches', 'silvery scales', 'itchy skin', 'dry skin', 'thickened skin'],
                'description': 'Psoriasis is a chronic autoimmune skin condition causing rapid skin cell turnover, resulting in red, scaly patches.',
                'prevention': ['Avoid triggers (stress, infection, certain medications)', 'Moisturize skin', 'Healthy lifestyle'],
                'management': ['Topical treatments (corticosteroids, vitamin D analogs)', 'Light therapy', 'Systemic medications (methotrexate, biologics)', 'Lifestyle modifications'],
                'red_flags': ['Severe itching', 'Infection of lesions', 'Psoriatic arthritis', 'Emotional distress'],
                'when_to_seek_help': ['Symptoms affecting quality of life', 'Joint pain (psoriatic arthritis)', 'Severe flare-ups']
            },
            'eczema': {
                'keywords': ['eczema', 'atopic dermatitis', 'dermatitis', 'atopic eczema'],
                'symptoms': ['itchy skin', 'red patches', 'dry skin', 'cracked skin', 'oozing lesions'],
                'description': 'Eczema (atopic dermatitis) is a chronic skin condition causing inflammation, redness, and itchiness.',
                'prevention': ['Moisturize skin regularly', 'Avoid triggers (wool, soaps, stress)', 'Humidify air in dry climates', 'Avoid extreme temperatures'],
                'management': ['Emollients for dry skin', 'Topical corticosteroids', 'Antihistamines for itching', 'Avoid scratching', 'Wet wrap therapy for severe cases'],
                'red_flags': ['Severe itching affecting sleep', 'Signs of infection (honey-colored crusts, fever)', 'Bleeding from scratching'],
                'when_to_seek_help': ['Severe flare-ups', 'Signs of infection', 'Eczema affecting daily life']
            },
            'acne': {
                'keywords': ['acne', 'pimples', 'zits', 'breakouts', 'acne vulgaris'],
                'symptoms': ['pimples', 'blackheads', 'whiteheads', 'cysts', 'scarring'],
                'description': 'Acne is a skin condition affecting hair follicles and sebaceous glands, causing pimples, blackheads, and cysts.',
                'prevention': ['Gentle cleansing', 'Avoid picking at pimples', 'Healthy diet', 'Manage stress', 'Regular exercise'],
                'management': ['Topical treatments (benzoyl peroxide, retinoids)', 'Oral antibiotics for moderate acne', 'Hormonal treatments', 'Isotretinoin for severe cases'],
                'red_flags': ['Severe scarring', 'Emotional distress', 'Not responding to treatment', 'Signs of infection'],
                'when_to_seek_help': ['Acne not improving with over-the-counter treatments', 'Severe scarring', 'Emotional impact']
            },

            # ========== UROLOGICAL DISEASES ==========
            'urinary_tract_infection': {
                'keywords': ['uti', 'urinary tract infection', 'bladder infection', 'cystitis', 'urethritis'],
                'symptoms': ['frequent urination', 'burning urination', 'cloudy urine', 'blood in urine', 'lower abdominal pain'],
                'description': 'UTI is an infection in any part of the urinary system (kidneys, bladder, ureters, urethra), most commonly in the bladder.',
                'prevention': ['Urinate after intercourse', 'Wipe front to back', 'Stay hydrated', 'Avoid irritating products', 'Cranberry products may help'],
                'management': ['Antibiotics (choice depends on type and severity)', 'Pain relievers', 'Increased fluid intake', 'Urinary analgesics'],
                'red_flags': ['High fever', 'Severe flank pain (kidney involvement)', 'Blood in urine', 'Persistent symptoms after treatment'],
                'when_to_seek_help': ['Symptoms not improving within 2-3 days', 'High fever', 'Severe pain', 'Pregnancy (seek immediate care)']
            },
            'kidney_stones': {
                'keywords': ['kidney stone', 'renal calculus', 'nephrolithiasis', 'kidney pain'],
                'symptoms': ['severe back/side pain', 'pain radiating to groin', 'nausea', 'vomiting', 'blood in urine', 'frequent urination'],
                'description': 'Kidney stones are hard deposits of minerals and salts that form in the kidneys and can cause severe pain when passing.',
                'prevention': ['Drink plenty of water', 'Reduce salt intake', 'Limit oxalate-rich foods if prone', 'Maintain healthy weight'],
                'management': ['Pain medications', 'Increased fluid intake', 'Medications to help pass stone', 'Lithotripsy (sound waves)', 'Surgery for large stones'],
                'red_flags': ['Severe uncontrolled pain', 'Fever (infection)', 'Unable to urinate', 'Vomiting', 'Blood in urine'],
                'when_to_seek_help': ['Severe pain', 'Fever with stone symptoms', 'Unable to urinate', 'Persistent vomiting']
            },

            # ========== WOMEN'S HEALTH ==========
            'endometriosis': {
                'keywords': ['endometriosis', 'endo', 'pelvic pain', 'painful periods', 'dysmenorrhea'],
                'symptoms': ['severe menstrual pain', 'painful intercourse', 'chronic pelvic pain', 'heavy periods', 'infertility'],
                'description': 'Endometriosis is a condition where tissue similar to the lining inside the uterus grows outside the uterus, causing pain and infertility.',
                'prevention': ['No known prevention', 'Early diagnosis and treatment important', 'Regular gynecological care'],
                'management': ['Pain medications', 'Hormonal treatments', 'Surgery (laparoscopy)', 'Fertility treatments if needed'],
                'red_flags': ['Severe pelvic pain', 'Heavy bleeding', 'Infertility', 'Pain interfering with daily life'],
                'when_to_seek_help': ['Severe period pain', 'Chronic pelvic pain', 'Pain with intercourse', 'Infertility concerns']
            },
            'polycystic_ovary_syndrome': {
                'keywords': ['pcos', 'polycystic ovary syndrome', 'irregular periods', 'hormonal imbalance'],
                'symptoms': ['irregular periods', 'excess hair growth', 'weight gain', 'acne', 'infertility', 'hair loss'],
                'description': 'PCOS is a hormonal disorder causing enlarged ovaries with small cysts, leading to irregular periods and hormonal imbalances.',
                'prevention': ['Maintain healthy weight', 'Regular exercise', 'Healthy diet', 'No known complete prevention'],
                'management': ['Hormonal birth control', 'Metformin for insulin resistance', 'Weight management', 'Fertility treatments if needed'],
                'red_flags': ['Severe irregular bleeding', 'Infertility', 'Signs of diabetes', 'Severe acne/hirsutism'],
                'when_to_seek_help': ['Irregular periods', 'Difficulty conceiving', 'Excessive hair growth', 'Weight gain']
            },

            # ========== MEN'S HEALTH ==========
            'benign_prostatic_hyperplasia': {
                'keywords': ['bph', 'benign prostatic hyperplasia', 'enlarged prostate', 'prostate enlargement'],
                'symptoms': ['frequent urination', 'weak urine stream', 'difficulty starting urination', 'nocturia', 'urgency'],
                'description': 'BPH is a non-cancerous enlargement of the prostate gland that can cause urinary symptoms in men.',
                'prevention': ['Healthy lifestyle', 'Maintain healthy weight', 'Regular exercise', 'Limit caffeine/alcohol before bed'],
                'management': ['Medications (alpha-blockers, 5-alpha reductase inhibitors)', 'Minimally invasive procedures', 'Surgery for severe cases'],
                'red_flags': ['Complete inability to urinate', 'Blood in urine', 'Severe pain', 'Signs of infection'],
                'when_to_seek_help': ['Urinary symptoms interfering with life', 'Sudden worsening of symptoms', 'Blood in urine']
            },
            'erectile_dysfunction': {
                'keywords': ['erectile dysfunction', 'ed', 'impotence', 'erection problems'],
                'symptoms': ['difficulty achieving erection', 'difficulty maintaining erection', 'reduced sexual desire'],
                'description': 'Erectile dysfunction is the inability to achieve or maintain an erection sufficient for satisfactory sexual performance.',
                'prevention': ['Healthy lifestyle', 'Control cardiovascular risk factors', 'Regular exercise', 'No smoking', 'Limit alcohol'],
                'management': ['Oral medications (PDE5 inhibitors)', 'Lifestyle changes', 'Psychological counseling', 'Treat underlying conditions'],
                'red_flags': ['Sudden onset ED', 'Painful erections', 'Associated with other symptoms (fatigue, weight loss)'],
                'when_to_seek_help': ['ED affecting quality of life', 'Recent onset', 'Associated with other health issues']
            },

            # ========== PSYCHIATRIC DISORDERS ==========
            'depression': {
                'keywords': ['depression', 'depressed', 'sad', 'hopeless', 'suicidal thoughts', 'mental health'],
                'symptoms': ['persistent sadness', 'loss of interest', 'fatigue', 'sleep problems', 'appetite changes', 'difficulty concentrating', 'thoughts of death'],
                'description': 'Depression is a mood disorder characterized by persistent feelings of sadness, hopelessness, and loss of interest in activities.',
                'prevention': ['Regular exercise', 'Healthy diet', 'Adequate sleep', 'Stress management', 'Social support', 'Limit alcohol'],
                'management': ['Antidepressant medications', 'Psychotherapy (CBT, IPT)', 'Lifestyle changes', 'Support groups', 'ECT for severe cases'],
                'red_flags': ['Suicidal thoughts', 'Self-harm', 'Severe depression with psychotic features', 'Not eating/drinking'],
                'when_to_seek_help': ['Symptoms lasting >2 weeks', 'Thoughts of suicide', 'Inability to function daily', 'Severe symptoms']
            },
            'anxiety_disorder': {
                'keywords': ['anxiety', 'anxious', 'panic attacks', 'generalized anxiety', 'gad', 'social anxiety'],
                'symptoms': ['excessive worry', 'restlessness', 'difficulty concentrating', 'sleep problems', 'muscle tension', 'panic attacks'],
                'description': 'Anxiety disorders involve excessive, persistent worry and fear that interfere with daily activities.',
                'prevention': ['Stress management techniques', 'Regular exercise', 'Adequate sleep', 'Limit caffeine/alcohol', 'Mindfulness practices'],
                'management': ['Antidepressants (SSRIs)', 'Anti-anxiety medications', 'Cognitive behavioral therapy', 'Relaxation techniques', 'Lifestyle changes'],
                'red_flags': ['Panic attacks', 'Avoidance behavior severely limiting life', 'Co-occurring depression', 'Substance abuse'],
                'when_to_seek_help': ['Anxiety interfering with work/school', 'Panic attacks', 'Unable to control worry', 'Physical symptoms']
            },
            'bipolar_disorder': {
                'keywords': ['bipolar', 'bipolar disorder', 'manic depression', 'mood swings'],
                'symptoms': ['mood swings', 'manic episodes', 'depressive episodes', 'increased energy', 'decreased need for sleep', 'racing thoughts'],
                'description': 'Bipolar disorder is characterized by alternating periods of elevated mood (mania) and depression.',
                'prevention': ['Medication adherence', 'Regular sleep schedule', 'Stress management', 'Avoid substance abuse', 'Regular medical follow-up'],
                'management': ['Mood stabilizers', 'Antipsychotics', 'Antidepressants', 'Psychotherapy', 'Lifestyle management', 'Regular monitoring'],
                'red_flags': ['Severe manic episodes', 'Suicidal thoughts', 'Psychotic symptoms', 'Substance abuse', 'Non-adherence to treatment'],
                'when_to_seek_help': ['Mood swings affecting life', 'Manic or depressive episodes', 'Thoughts of harm', 'Medication side effects']
            },

            # ========== INFECTIOUS DISEASES (ADDITIONAL) ==========
            'chickenpox': {
                'keywords': ['chickenpox', 'varicella', 'chicken pox', 'varicella zoster'],
                'symptoms': ['fever', 'itchy rash', 'blisters', 'fatigue', 'headache'],
                'description': 'Chickenpox is a highly contagious viral infection causing an itchy rash and blisters.',
                'prevention': ['Varicella vaccine', 'Avoid contact with infected people', 'Good hygiene'],
                'management': ['Antihistamines for itching', 'Fever reducers', 'Calamine lotion', 'Keep nails short to prevent scratching', 'Isolate until blisters crust over'],
                'red_flags': ['High fever', 'Signs of bacterial infection', 'Breathing difficulties', 'Severe rash in adults'],
                'when_to_seek_help': ['Signs of complications', 'High fever', 'Rash near eyes', 'Immunocompromised individuals']
            },
            'measles': {
                'keywords': ['measles', 'rubeola', 'measles rash', 'khasra'],
                'symptoms': ['high fever', 'cough', 'runny nose', 'red eyes', 'rash'],
                'description': 'Measles is a highly contagious viral infection causing fever, cough, and characteristic rash.',
                'prevention': ['MMR vaccine', 'Avoid contact with infected people', 'Good hygiene'],
                'management': ['Supportive care', 'Fever reducers', 'Hydration', 'Vitamin A supplementation', 'Isolate for 4 days after rash appears'],
                'red_flags': ['High fever', 'Difficulty breathing', 'Convulsions', 'Dehydration', 'Encephalitis'],
                'when_to_seek_help': ['High fever', 'Signs of complications', 'Immunocompromised individuals', 'Pregnancy']
            },
            'hepatitis_b': {
                'keywords': ['hepatitis b', 'hep b', 'liver infection', 'hepatitis'],
                'symptoms': ['fatigue', 'jaundice', 'abdominal pain', 'nausea', 'loss of appetite', 'dark urine'],
                'description': 'Hepatitis B is a viral infection that attacks the liver, can become chronic, and increases risk of liver cancer.',
                'transmission': ['Blood contact', 'Sexual contact', 'Mother to child during birth', 'Sharing needles'],
                'prevention': ['Hepatitis B vaccine', 'Safe sex practices', 'Screening blood donations', 'Avoid sharing needles'],
                'management': ['Antiviral medications for chronic cases', 'Regular monitoring', 'Liver cancer screening', 'Vaccinate close contacts'],
                'red_flags': ['Severe jaundice', 'Abdominal swelling', 'Confusion', 'Bleeding easily', 'Acute liver failure'],
                'when_to_seek_help': ['Jaundice', 'Severe fatigue', 'Abdominal pain', 'Signs of liver failure']
            },

            # ========== CANCERS ==========
            'breast_cancer': {
                'keywords': ['breast cancer', 'breast tumor', 'breast lump', 'mammogram'],
                'symptoms': ['breast lump', 'breast pain', 'nipple discharge', 'skin changes', 'swelling'],
                'description': 'Breast cancer is cancer that forms in breast tissue. Early detection through screening is crucial.',
                'prevention': ['Regular mammograms', 'Breast self-examination', 'Clinical breast exams', 'Healthy lifestyle', 'Limit alcohol'],
                'management': ['Surgery (lumpectomy, mastectomy)', 'Chemotherapy', 'Radiation therapy', 'Hormone therapy', 'Targeted therapies'],
                'red_flags': ['New breast lump', 'Changes in breast appearance', 'Bloody nipple discharge', 'Breast pain'],
                'when_to_seek_help': ['Any breast changes', 'Family history of breast cancer', 'Abnormal mammogram']
            },
            'cervical_cancer': {
                'keywords': ['cervical cancer', 'cervix cancer', 'pap smear', 'hpv'],
                'symptoms': ['abnormal bleeding', 'pelvic pain', 'pain during intercourse', 'unusual discharge'],
                'description': 'Cervical cancer develops in the cervix and is strongly linked to HPV infection. Regular screening can prevent it.',
                'prevention': ['HPV vaccination', 'Regular Pap smears', 'Safe sex practices', 'No smoking'],
                'management': ['Surgery for early stages', 'Chemotherapy', 'Radiation therapy', 'Hormone therapy', 'Immunotherapy'],
                'red_flags': ['Abnormal vaginal bleeding', 'Pelvic pain', 'Post-coital bleeding', 'Unusual discharge'],
                'when_to_seek_help': ['Abnormal Pap smear', 'Symptoms present', 'HPV positive', 'Regular screening']
            },
            'prostate_cancer': {
                'keywords': ['prostate cancer', 'prostate', 'prostate specific antigen', 'psa'],
                'symptoms': ['frequent urination', 'weak urine stream', 'blood in urine', 'back pain', 'erectile dysfunction'],
                'description': 'Prostate cancer develops in the prostate gland. It is common in older men and often grows slowly.',
                'prevention': ['Regular PSA testing', 'Digital rectal exam', 'Healthy diet', 'Regular exercise', 'Limit red meat'],
                'management': ['Active surveillance for slow-growing tumors', 'Surgery (prostatectomy)', 'Radiation therapy', 'Hormone therapy', 'Chemotherapy'],
                'red_flags': ['Difficulty urinating', 'Blood in urine or semen', 'Bone pain', 'Unexplained weight loss'],
                'when_to_seek_help': ['Urinary symptoms', 'Family history', 'Abnormal PSA or DRE', 'Regular screening']
            }
        }
    
    def analyze_query(self, user_message: str, medical_intent: Dict, risk_score: float, language: str = 'english') -> Dict:
        """
        Comprehensive medical analysis with doctor-level clinical reasoning
        Returns detailed, accurate analysis for each user query
        """
        user_message_lower = user_message.lower().strip()
        
        # Extract key medical terms and symptoms from user message with comprehensive analysis
        detected_symptoms = self._detect_symptoms_comprehensively(user_message, language)
        identified_conditions = self._identify_conditions_comprehensively(user_message, detected_symptoms, language)
        clinical_context = self._get_clinical_context_comprehensive(user_message, detected_symptoms, identified_conditions, risk_score, language)
        medical_insight = self._generate_medical_insight_comprehensive(user_message, detected_symptoms, identified_conditions, risk_score, language)
        urgency_assessment = self._assess_urgency(clinical_context, risk_score, language)
        
        # Generate comprehensive, doctor-level recommendations
        recommendations = self._generate_comprehensive_recommendations(
            user_message, detected_symptoms, identified_conditions, risk_score, clinical_context, language
        )
        
        return {
            'user_query': user_message,
            'detected_symptoms': detected_symptoms,
            'conditions': identified_conditions,
            'clinical_context': clinical_context,
            'medical_insight': medical_insight,
            'urgency_assessment': urgency_assessment,
            'recommendations': recommendations,
            'risk_score': risk_score,
            'language': language,
            'query_specific': True,
            'clinical_level': 'comprehensive'  # Indicates doctor-level analysis
        }
    
    def _detect_symptoms_comprehensively(self, user_message: str, language: str) -> List[Dict]:
        """Comprehensive symptom detection with clinical context"""
        symptoms = []
        user_message_lower = user_message.lower()
        
        # Use comprehensive symptom patterns
        for symptom_key, symptom_data in self.comprehensive_symptoms.items():
            keywords = symptom_data.get('keywords', [])
            for keyword in keywords:
                if re.search(r'\b' + re.escape(keyword) + r'\b', user_message_lower):
                    symptoms.append({
                        'name': symptom_key.replace('_', ' ').title(),
                        'pattern_matched': keyword,
                        'clinical_context': symptom_data.get('clinical_context', ''),
                        'types': symptom_data.get('types', []),
                        'severity_indicators': symptom_data.get('severity_indicators', []),
                        'associated_symptoms': symptom_data.get('associated_symptoms', []),
                        'query_context': user_message_lower,
                        'extracted_from_query': True
                    })
                    break  # Avoid duplicates
        
        # Try to get symptom patterns from config if available
        if self.symptom_patterns:
            symptom_keys = list(self.symptom_patterns.keys())
            for symptom_key in symptom_keys[:50]:
                pattern_data = self.symptom_patterns.get(symptom_key, {})
                patterns = pattern_data.get('patterns', [])
                
                for pattern in patterns:
                    if re.search(r'\b' + re.escape(pattern.lower()) + r'\b', user_message_lower):
                        if not any(s['name'].lower() == symptom_key.lower() for s in symptoms):
                            symptoms.append({
                                'name': symptom_key,
                                'pattern_matched': pattern,
                                'severity': pattern_data.get('typical_severity', 'moderate'),
                                'description': pattern_data.get('description', ''),
                                'query_context': user_message_lower
                            })
                        break
        
        return symptoms[:10]
    
    def _identify_conditions_comprehensively(self, user_message: str, symptoms: List[Dict], language: str) -> List[Dict]:
        """Comprehensive condition identification with clinical reasoning"""
        conditions = []
        user_message_lower = user_message.lower()
        symptom_names = [s['name'].lower().replace(' ', '_') for s in symptoms]
        
        # Use comprehensive condition patterns
        for condition_key, condition_data in self.comprehensive_conditions.items():
            required_symptoms = condition_data.get('symptoms', [])
            matches = sum(1 for sym in required_symptoms if any(sym in sn for sn in symptom_names) or any(sym in s['name'].lower() for s in symptoms))
            
            # Also check if condition keywords are in the query
            condition_keywords = [condition_key] + required_symptoms
            keyword_matches = sum(1 for kw in condition_keywords if kw in user_message_lower)
            
            # Also check for direct keyword matches in condition data
            extra_keywords = condition_data.get('keywords', [])
            for kw in extra_keywords:
                if kw.lower() in user_message_lower:
                    keyword_matches += 2  # Higher weight for direct keyword match
            
            if matches >= 2 or keyword_matches > 0:
                confidence = min((matches * 0.6 + keyword_matches * 0.4) / max(len(required_symptoms), 1), 1.0)
                
                # Include ALL condition data for comprehensive response
                conditions.append({
                    'name': condition_key.replace('_', ' ').title(),
                    'match_score': confidence,
                    'matched_symptoms': [s for s in required_symptoms if any(s in sn for sn in symptom_names)],
                    'description': condition_data.get('description', ''),
                    'clinical_features': condition_data.get('clinical_features', ''),
                    'differential_diagnosis': condition_data.get('differential_diagnosis', []),
                    'red_flags': condition_data.get('red_flags', []),
                    # Include prevention, treatment, testing, etc.
                    'prevention': condition_data.get('prevention', []),
                    'treatment': condition_data.get('treatment', []),
                    'management': condition_data.get('management', []),
                    'testing': condition_data.get('testing', []),
                    'transmission': condition_data.get('transmission', []),
                    'living_with': condition_data.get('living_with_hiv', []) or condition_data.get('living_with', []),
                    'when_to_seek_help': condition_data.get('when_to_seek_help', []),
                    'resources': condition_data.get('resources', ''),
                    'types': condition_data.get('types', []),
                    'triggers': condition_data.get('triggers', []),
                    'support': condition_data.get('support', []),
                    'crisis_resources': condition_data.get('crisis_resources', ''),
                    'prenatal_care': condition_data.get('prenatal_care', []),
                    'warning_signs': condition_data.get('warning_signs', []),
                    'common_causes': condition_data.get('common_causes', []),
                    'query_specific': True
                })
        
        # Search knowledge base for matching conditions
        if self.knowledge_base:
            for condition_name, condition_data in list(self.knowledge_base.items())[:100]:
                if isinstance(condition_data, dict):
                    condition_keywords = condition_data.get('keywords', [])
                    condition_description = condition_data.get('description', '').lower()
                    
                    match_score = 0
                    matched_terms = []
                    
                    for keyword in condition_keywords:
                        if keyword.lower() in user_message_lower:
                            match_score += 1
                            matched_terms.append(keyword)
                    
                    if condition_description and any(word in condition_description for word in user_message_lower.split()[:5]):
                        match_score += 0.5
                    
                    if match_score > 0:
                        conditions.append({
                            'name': condition_name,
                            'match_score': match_score / max(len(condition_keywords), 1),
                            'matched_terms': matched_terms,
                            'description': condition_data.get('description', ''),
                            'clinical_features': condition_data.get('clinical_features', ''),
                            'symptoms_match': len([s for s in symptoms if s['name'].lower() in condition_description]),
                            'query_specific': True
                        })
        
        # Sort by match score
        conditions.sort(key=lambda x: x.get('match_score', 0), reverse=True)
        return conditions[:5]
    
    def _get_clinical_context_comprehensive(self, user_message: str, symptoms: List[Dict], conditions: List[Dict], 
                             risk_score: float, language: str) -> Dict:
        """Generate comprehensive clinical context with doctor-level analysis"""
        context = {
            'presenting_complaint': user_message,
            'symptom_count': len(symptoms),
            'potential_conditions_count': len(conditions),
            'risk_level': 'low' if risk_score < 0.4 else ('moderate' if risk_score < 0.7 else 'high'),
            'clinical_priority': 'routine' if risk_score < 0.4 else ('urgent' if risk_score < 0.7 else 'emergency'),
            'query_analysis': {
                'length': len(user_message),
                'medical_terms_count': len([w for w in user_message.lower().split() if w in 
                    ['pain', 'ache', 'fever', 'cough', 'nausea', 'vomit', 'dizziness', 'rash', 'swelling',
                     'bleeding', 'difficulty', 'trouble', 'problem', 'symptom', 'feeling']]),
                'urgency_indicators': len([w for w in user_message.lower().split() if w in 
                    ['severe', 'acute', 'sudden', 'urgent', 'emergency', 'immediate', 'serious']])
            }
        }
        
        # Add comprehensive clinical insights
        if symptoms:
            context['primary_symptoms'] = [s['name'] for s in symptoms[:3]]
            context['symptom_clinical_context'] = [s.get('clinical_context', '') for s in symptoms[:3] if s.get('clinical_context')]
        
        if conditions:
            context['primary_conditions'] = [c['name'] for c in conditions[:2]]
            context['top_condition'] = conditions[0]['name'] if conditions else None
            context['differential_diagnosis'] = conditions[0].get('differential_diagnosis', []) if conditions else []
            context['clinical_features'] = conditions[0].get('clinical_features', '') if conditions else ''
        
        return context
    
    def _generate_medical_insight_comprehensive(self, user_message: str, symptoms: List[Dict], conditions: List[Dict],
                                 risk_score: float, language: str) -> Dict:
        """Generate comprehensive medical insights with clinical reasoning"""
        insight = {
            'query_interpretation': f"Clinical presentation: {user_message}",
            'key_findings': [],
            'differential_considerations': [],
            'clinical_impression': '',
            'red_flags': [],
            'clinical_reasoning': ''
        }
        
        # Comprehensive key findings
        if symptoms:
            symptom_names = [s['name'] for s in symptoms[:3]]
            insight['key_findings'].append(f"Primary symptoms: {', '.join(symptom_names)}")
            
            # Add clinical context for symptoms
            clinical_contexts = [s.get('clinical_context', '') for s in symptoms if s.get('clinical_context')]
            if clinical_contexts:
                insight['key_findings'].append(f"Clinical context: {clinical_contexts[0]}")
        
        # Comprehensive differential considerations
        if conditions:
            condition_names = [c['name'] for c in conditions[:3]]
            insight['differential_considerations'] = condition_names
            insight['clinical_impression'] = f"Possible conditions: {', '.join(condition_names)}"
            
            # Add differential diagnosis
            if conditions[0].get('differential_diagnosis'):
                insight['differential_considerations'].extend(conditions[0]['differential_diagnosis'])
            
            # Add clinical features
            if conditions[0].get('clinical_features'):
                insight['clinical_reasoning'] = conditions[0]['clinical_features']
        
        # Comprehensive red flags
        user_lower = user_message.lower()
        red_flag_patterns = {
            'severe': 'Severe symptoms require immediate medical evaluation',
            'chest pain': 'Chest pain requires urgent evaluation to rule out cardiac causes',
            'difficulty breathing': 'Breathing difficulties are a medical emergency requiring immediate care',
            'worst headache': 'Sudden severe headache ("worst ever") may indicate serious condition requiring urgent evaluation',
            'unconscious': 'Loss of consciousness requires immediate emergency care',
            'heavy bleeding': 'Heavy bleeding requires immediate medical attention',
            'high fever': 'High or persistent fever requires medical evaluation'
        }
        
        for term, message in red_flag_patterns.items():
            if term in user_lower:
                insight['red_flags'].append(message)
        
        # Add condition-specific red flags
        if conditions:
            for condition in conditions[:2]:
                if condition.get('red_flags'):
                    insight['red_flags'].extend(condition['red_flags'])
        
        # Risk-based clinical insights
        if risk_score >= 0.8:
            insight['key_findings'].append('High-risk clinical presentation - emergency evaluation required')
        elif risk_score >= 0.6:
            insight['key_findings'].append('Moderate to high-risk presentation - prompt medical consultation recommended')
        
        return insight
    
    def _assess_urgency(self, context: Dict, risk_score: float, language: str) -> Dict:
        """Advanced urgency assessment"""
        try:
            urgency_levels = json.loads(Config.URGENCY_LEVELS) if Config.URGENCY_LEVELS else {}
        except (TypeError, json.JSONDecodeError):
            urgency_levels = {}
        
        urgency_multilingual = urgency_levels.get('multilingual', {})
        lang_urgency = urgency_multilingual.get(language, urgency_multilingual.get('english', {}))
        
        if risk_score >= 0.8:
            urgency_level = lang_urgency.get('critical', {}) if lang_urgency else {}
            urgency_category = 'critical'
        elif risk_score >= 0.6:
            urgency_level = lang_urgency.get('urgent', {}) if lang_urgency else {}
            urgency_category = 'urgent'
        elif risk_score >= 0.4:
            urgency_level = lang_urgency.get('semi_urgent', {}) if lang_urgency else {}
            urgency_category = 'semi_urgent'
        else:
            urgency_level = lang_urgency.get('routine', {}) if lang_urgency else {}
            urgency_category = 'routine'
        
        return {
            'level': urgency_category,
            'assessment': urgency_level,
            'risk_score': risk_score,
            'recommended_timeline': 'immediate' if risk_score >= 0.8 else ('within hours' if risk_score >= 0.6 else ('within days' if risk_score >= 0.4 else 'routine'))
        }
    
    def _generate_comprehensive_recommendations(self, user_message: str, symptoms: List[Dict], 
                                                conditions: List[Dict], risk_score: float,
                                                clinical_context: Dict, language: str) -> Dict:
        """Generate comprehensive, doctor-level recommendations"""
        recommendations = {
            'immediate_actions': [],
            'clinical_evaluation': [],
            'monitoring': [],
            'follow_up': [],
            'clinical_guidance': []
        }
        
        user_lower = user_message.lower()
        
        # Comprehensive, condition-specific immediate actions
        if any(word in user_lower for word in ['headache', 'head pain', 'migraine']):
            recommendations['immediate_actions'].append('Rest in a quiet, dark room to minimize sensory stimulation and reduce headache intensity')
            recommendations['immediate_actions'].append('Apply a cold compress to forehead or warm compress to neck/shoulders (try both to see which helps)')
            recommendations['immediate_actions'].append('Stay well hydrated - dehydration can worsen headaches')
            recommendations['immediate_actions'].append('Avoid triggers like bright lights, loud noises, strong odors if they worsen the headache')
            recommendations['clinical_guidance'].append('Monitor for red flags: sudden severe headache, worst headache ever, neurological symptoms, fever with neck stiffness - these require immediate medical attention')
        
        if any(word in user_lower for word in ['fever', 'temperature', 'hot']):
            recommendations['immediate_actions'].append('Monitor body temperature every 2-4 hours and record readings to track fever pattern')
            recommendations['immediate_actions'].append('Maintain adequate hydration - drink water, oral rehydration solutions, or clear fluids to prevent dehydration')
            recommendations['immediate_actions'].append('Get adequate rest to support your body\'s immune response')
            recommendations['immediate_actions'].append('Use cool compresses or lukewarm sponge baths to help reduce temperature (avoid cold water as it can cause shivering)')
            recommendations['monitoring'].append('Monitor for signs of dehydration: decreased urination, dry mouth, dizziness, rapid heart rate')
            recommendations['clinical_guidance'].append('Seek medical attention if fever persists >3 days, is very high (>103°F/39.4°C), or is accompanied by severe symptoms')
        
        if any(word in user_lower for word in ['cough', 'coughing']):
            recommendations['immediate_actions'].append('Ensure adequate rest to support recovery and allow the body to fight infection')
            recommendations['immediate_actions'].append('Maintain good air quality - avoid smoke, dust, and other irritants')
            recommendations['immediate_actions'].append('Stay well hydrated - warm liquids like tea with honey may help soothe the throat')
            recommendations['immediate_actions'].append('Use a humidifier or steam inhalation to help moisten airways and reduce cough irritation')
            recommendations['monitoring'].append('Monitor cough character (dry vs productive), frequency, and any associated symptoms like chest pain or shortness of breath')
            recommendations['clinical_guidance'].append('Seek medical evaluation if cough persists >3 weeks, produces blood, or is accompanied by chest pain, difficulty breathing, or high fever')
        
        if any(word in user_lower for word in ['chest pain', 'chest discomfort']):
            recommendations['immediate_actions'].append('STOP any activity immediately and rest')
            recommendations['immediate_actions'].append('Seek immediate medical attention - chest pain requires urgent evaluation to rule out cardiac causes')
            recommendations['clinical_evaluation'].append('Urgent clinical evaluation including ECG, cardiac enzymes, and chest imaging may be necessary')
            recommendations['clinical_guidance'].append('Do not delay - chest pain with associated symptoms (shortness of breath, sweating, nausea, arm pain) may indicate cardiac event requiring immediate care')
        
        if any(word in user_lower for word in ['abdominal pain', 'stomach pain']):
            recommendations['immediate_actions'].append('Avoid solid foods initially if nausea/vomiting present - try clear liquids in small amounts')
            recommendations['immediate_actions'].append('Note the location, character (sharp, dull, cramping), timing, and what makes it better or worse')
            recommendations['monitoring'].append('Monitor for red flags: severe pain, persistent pain, pain with fever, vomiting, or inability to pass stool/gas')
            recommendations['clinical_guidance'].append('Seek immediate medical attention for severe or persistent abdominal pain, especially with fever, vomiting, or other concerning symptoms')
        
        # Comprehensive monitoring recommendations
        if symptoms:
            symptom_list = ', '.join([s['name'] for s in symptoms[:3]])
            recommendations['monitoring'].append(f"Monitor the following symptoms: {symptom_list}")
            recommendations['monitoring'].append("Note changes in severity, frequency, duration, and any new symptoms that develop")
            recommendations['monitoring'].append("Keep a symptom diary to share with healthcare provider if symptoms persist")
        
        # Comprehensive clinical evaluation recommendations
        if conditions:
            condition_names = ', '.join([c['name'] for c in conditions[:2]])
            recommendations['clinical_evaluation'].append(f"Clinical evaluation to assess for {condition_names}")
            recommendations['clinical_evaluation'].append("Physical examination and medical history review")
            recommendations['clinical_evaluation'].append("Consider diagnostic tests based on clinical presentation")
        
        # Risk-based follow-up
        if risk_score >= 0.6:
            recommendations['follow_up'].append('Seek professional medical evaluation as soon as possible - within hours to 24 hours')
            recommendations['follow_up'].append('Bring detailed information about your symptoms: onset, duration, severity, triggers, and any treatments tried')
            recommendations['clinical_guidance'].append('Do not delay medical consultation - prompt evaluation is important for appropriate diagnosis and treatment')
        elif risk_score >= 0.4:
            recommendations['follow_up'].append('Consider medical consultation if symptoms persist, worsen, or new symptoms develop')
            recommendations['follow_up'].append('Monitor symptoms closely and seek care if they do not improve within 24-48 hours')
        else:
            recommendations['follow_up'].append('Monitor symptoms and consult healthcare provider if they persist beyond a few days or worsen')
            recommendations['follow_up'].append('Keep track of symptom patterns and triggers to discuss with healthcare provider if needed')
        
        return recommendations
