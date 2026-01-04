# Multilingual Response System Configuration

The system now supports **automatic language detection and multilingual responses**. All responses are generated in the user's detected language.

## Required Configuration

### MULTILINGUAL_CONTENT

Your `.env` file must include `MULTILINGUAL_CONTENT` with labels and text in all supported languages:

```json
{
  "english": {
    "clinical_assessment": "CLINICAL ASSESSMENT",
    "identified_condition": "Identified Condition",
    "clinical_confidence": "Clinical Confidence",
    "clinical_significance_label": "Clinical Significance",
    "clinical_interpretation_label": "CLINICAL INTERPRETATION",
    "clinical_reasoning_label": "Clinical Reasoning",
    "key_considerations_label": "KEY CLINICAL CONSIDERATIONS",
    "red_flags_label": "RED FLAGS TO MONITOR",
    "immediate_actions_label": "IMMEDIATE ACTIONS",
    "clinical_evaluation_label": "CLINICAL EVALUATION RECOMMENDED",
    "diagnostic_considerations_label": "DIAGNOSTIC CONSIDERATIONS",
    "urgency_assessment_label": "URGENCY ASSESSMENT",
    "level_label": "Level",
    "timeframe_label": "Timeframe",
    "clinical_evaluation_recommended": "Clinical evaluation recommended",
    "presenting_symptoms": "Presenting symptoms include",
    "general_query_interpretation": "General medical query received. Further clinical evaluation recommended.",
    "insufficient_information": "Insufficient information for specific condition identification.",
    "maintain_hydration": "Maintain hydration",
    "consult_healthcare_professional": "Consult healthcare professional for comprehensive assessment",
    "clinical_examination": "Clinical history and physical examination",
    "observe_symptoms": "Observe symptom progression"
  },
  "tamil": {
    "clinical_assessment": "மருத்துவ மதிப்பீடு",
    "identified_condition": "கண்டறியப்பட்ட நிலை",
    "clinical_confidence": "மருத்துவ நம்பகத்தன்மை",
    "clinical_significance_label": "மருத்துவ முக்கியத்துவம்",
    "clinical_interpretation_label": "மருத்துவ விளக்கம்",
    "clinical_reasoning_label": "மருத்துவ தர்க்கம்",
    "key_considerations_label": "முக்கிய மருத்துவ பரிசீலனைகள்",
    "red_flags_label": "கண்காணிக்க வேண்டிய எச்சரிக்கை அறிகுறிகள்",
    "immediate_actions_label": "உடனடி நடவடிக்கைகள்",
    "clinical_evaluation_label": "மருத்துவ மதிப்பீடு பரிந்துரைக்கப்படுகிறது",
    "diagnostic_considerations_label": "கண்டறியும் பரிசீலனைகள்",
    "urgency_assessment_label": "அவசரத்தன்மை மதிப்பீடு",
    "level_label": "நிலை",
    "timeframe_label": "நேர அளவு",
    "clinical_evaluation_recommended": "மருத்துவ மதிப்பீடு பரிந்துரைக்கப்படுகிறது",
    "presenting_symptoms": "வெளிப்படுத்தும் அறிகுறிகள்",
    "general_query_interpretation": "பொது மருத்துவ வினவல் பெறப்பட்டது. மேலும் மருத்துவ மதிப்பீடு பரிந்துரைக்கப்படுகிறது.",
    "insufficient_information": "குறிப்பிட்ட நிலையை அடையாளம் காண போதுமான தகவல் இல்லை.",
    "maintain_hydration": "நீரேற்றத்தை பராமரிக்கவும்",
    "consult_healthcare_professional": "விரிவான மதிப்பீட்டிற்கு மருத்துவ நிபுணரை ஆலோசிக்கவும்",
    "clinical_examination": "மருத்துவ வரலாறு மற்றும் உடல் பரிசோதனை",
    "observe_symptoms": "அறிகுறி முன்னேற்றத்தை கண்காணிக்கவும்"
  },
  "hindi": {
    "clinical_assessment": "नैदानिक मूल्यांकन",
    "identified_condition": "पहचानी गई स्थिति",
    "clinical_confidence": "नैदानिक विश्वसनीयता",
    "clinical_significance_label": "नैदानिक महत्व",
    "clinical_interpretation_label": "नैदानिक व्याख्या",
    "clinical_reasoning_label": "नैदानिक तर्क",
    "key_considerations_label": "मुख्य नैदानिक विचार",
    "red_flags_label": "निगरानी के लिए लाल झंडे",
    "immediate_actions_label": "तत्काल कार्रवाई",
    "clinical_evaluation_label": "नैदानिक मूल्यांकन अनुशंसित",
    "diagnostic_considerations_label": "नैदानिक विचार",
    "urgency_assessment_label": "जरूरत मूल्यांकन",
    "level_label": "स्तर",
    "timeframe_label": "समय सीमा",
    "clinical_evaluation_recommended": "नैदानिक मूल्यांकन अनुशंसित",
    "presenting_symptoms": "प्रस्तुत लक्षण",
    "general_query_interpretation": "सामान्य चिकित्सा प्रश्न प्राप्त हुआ। आगे नैदानिक मूल्यांकन अनुशंसित है।",
    "insufficient_information": "विशिष्ट स्थिति की पहचान के लिए अपर्याप्त जानकारी।",
    "maintain_hydration": "हाइड्रेशन बनाए रखें",
    "consult_healthcare_professional": "व्यापक मूल्यांकन के लिए स्वास्थ्य सेवा पेशेवर से परामर्श करें",
    "clinical_examination": "नैदानिक इतिहास और शारीरिक परीक्षा",
    "observe_symptoms": "लक्षण प्रगति का निरीक्षण करें"
  },
  "telugu": {
    "clinical_assessment": "వైద్య అంచనా",
    "identified_condition": "గుర్తించబడిన స్థితి",
    "clinical_confidence": "వైద్య విశ్వసనీయత",
    "clinical_significance_label": "వైద్య ప్రాముఖ్యత",
    "clinical_interpretation_label": "వైద్య వివరణ",
    "clinical_reasoning_label": "వైద్య తార్కికం",
    "key_considerations_label": "ప్రధాన వైద్య పరిశీలనలు",
    "red_flags_label": "మానిటర్ చేయవలసిన ఎరుపు జెండాలు",
    "immediate_actions_label": "తక్షణ చర్యలు",
    "clinical_evaluation_label": "వైద్య అంచనా సిఫారసు చేయబడింది",
    "diagnostic_considerations_label": "నిర్ధారణ పరిశీలనలు",
    "urgency_assessment_label": "అత్యవసరత అంచనా",
    "level_label": "స్థాయి",
    "timeframe_label": "సమయ వ్యవధి",
    "clinical_evaluation_recommended": "వైద్య అంచనా సిఫారసు చేయబడింది",
    "presenting_symptoms": "ప్రస్తుత లక్షణాలు",
    "general_query_interpretation": "సాధారణ వైద్య ప్రశ్న అందుకుంది. మరింత వైద్య అంచనా సిఫారసు చేయబడింది.",
    "insufficient_information": "నిర్దిష్ట స్థితిని గుర్తించడానికి సమాచారం సరిపోదు.",
    "maintain_hydration": "హైడ్రేషన్ను నిర్వహించండి",
    "consult_healthcare_professional": "సమగ్ర అంచనా కోసం ఆరోగ్య సంరక్షణ నిపుణుడిని సంప్రదించండి",
    "clinical_examination": "వైద్య చరిత్ర మరియు శారీరక పరీక్ష",
    "observe_symptoms": "లక్షణ పురోగతిని గమనించండి"
  },
  "malayalam": {
    "clinical_assessment": "മെഡിക്കൽ അവലോകനം",
    "identified_condition": "കണ്ടെത്തിയ അവസ്ഥ",
    "clinical_confidence": "മെഡിക്കൽ വിശ്വാസ്യത",
    "clinical_significance_label": "മെഡിക്കൽ പ്രാധാന്യം",
    "clinical_interpretation_label": "മെഡിക്കൽ വ്യാഖ്യാനം",
    "clinical_reasoning_label": "മെഡിക്കൽ യുക്തി",
    "key_considerations_label": "പ്രധാന മെഡിക്കൽ പരിഗണനകൾ",
    "red_flags_label": "നിരീക്ഷിക്കേണ്ട ചെങ്കൊടി",
    "immediate_actions_label": "ഉടനടി നടപടികൾ",
    "clinical_evaluation_label": "മെഡിക്കൽ അവലോകനം ശുപാർശ ചെയ്യുന്നു",
    "diagnostic_considerations_label": "രോഗനിർണയ പരിഗണനകൾ",
    "urgency_assessment_label": "ആവശ്യകത അവലോകനം",
    "level_label": "ലെവൽ",
    "timeframe_label": "സമയക്രമം",
    "clinical_evaluation_recommended": "മെഡിക്കൽ അവലോകനം ശുപാർശ ചെയ്യുന്നു",
    "presenting_symptoms": "വരുന്ന ലക്ഷണങ്ങൾ",
    "general_query_interpretation": "പൊതു മെഡിക്കൽ ചോദ്യം ലഭിച്ചു. കൂടുതൽ മെഡിക്കൽ അവലോകനം ശുപാർശ ചെയ്യുന്നു.",
    "insufficient_information": "നിർദ്ദിഷ്ട അവസ്ഥ തിരിച്ചറിയുന്നതിന് അപര്യാപ്ത വിവരങ്ങൾ.",
    "maintain_hydration": "ജലാംശം നിലനിർത്തുക",
    "consult_healthcare_professional": "വിശാലമായ അവലോകനത്തിന് ആരോഗ്യ പരിരക്ഷണ പ്രൊഫഷണലിനെ ആശ്രയിക്കുക",
    "clinical_examination": "മെഡിക്കൽ ചരിത്രവും ശാരീരിക പരിശോധനയും",
    "observe_symptoms": "ലക്ഷണ പുരോഗതി നിരീക്ഷിക്കുക"
  },
  "urdu": {
    "clinical_assessment": "کلینیکل تشخیص",
    "identified_condition": "شناخت شدہ حالت",
    "clinical_confidence": "کلینیکل اعتماد",
    "clinical_significance_label": "کلینیکل اہمیت",
    "clinical_interpretation_label": "کلینیکل تشریح",
    "clinical_reasoning_label": "کلینیکل استدلال",
    "key_considerations_label": "اہم کلینیکل اعتبارات",
    "red_flags_label": "نگرانی کرنے کے لئے خطرے کی علامات",
    "immediate_actions_label": "فوری کارروائی",
    "clinical_evaluation_label": "کلینیکل تشخیص کی سفارش",
    "diagnostic_considerations_label": "تشخیصی اعتبارات",
    "urgency_assessment_label": "فوری تشخیص",
    "level_label": "سطح",
    "timeframe_label": "وقت کی حد",
    "clinical_evaluation_recommended": "کلینیکل تشخیص کی سفارش",
    "presenting_symptoms": "موجودہ علامات",
    "general_query_interpretation": "عام طبی سوال موصول ہوا۔ مزید کلینیکل تشخیص کی سفارش کی گئی ہے۔",
    "insufficient_information": "مخصوص حالت کی شناخت کے لیے ناکافی معلومات۔",
    "maintain_hydration": "ہائیڈریشن برقرار رکھیں",
    "consult_healthcare_professional": "جامع تشخیص کے لیے صحت کی دیکھ بھال کے پیشہ ور سے مشورہ کریں",
    "clinical_examination": "کلینیکل تاریخ اور جسمانی معائنہ",
    "observe_symptoms": "علامات کی پیشرفت کا مشاہدہ کریں"
  }
}
```

## Medical Knowledge Base with Multilingual Support

Each condition in your `MEDICAL_KNOWLEDGE_BASE` should include multilingual content:

```json
{
  "headache": {
    "keywords": ["headache", "head pain"],
    "symptoms": ["headache"],
    "clinical_significance": "Headaches are common...",
    "clinical_interpretation": "Requires comprehensive evaluation...",
    "key_considerations": ["Rule out secondary causes..."],
    "red_flags": ["Thunderclap onset..."],
    "recommendations": {
      "immediate_actions": ["Assess for red flag features..."],
      "clinical_evaluation": ["Comprehensive neurological examination..."]
    },
    "multilingual": {
      "tamil": {
        "clinical_significance": "தலைவலி மிகவும் பொதுவானது...",
        "clinical_interpretation": "விரிவான மதிப்பீடு தேவை...",
        "key_considerations": ["இரண்டாம் நிலை காரணங்களை விலக்கவும்..."],
        "red_flags": ["திடீர் தோற்றம்..."],
        "recommendations": {
          "immediate_actions": ["எச்சரிக்கை அம்சங்களை மதிப்பிடவும்..."],
          "clinical_evaluation": ["விரிவான நரம்பியல் பரிசோதனை..."]
        }
      },
      "hindi": {
        "clinical_significance": "सिरदर्द सामान्य है...",
        "clinical_interpretation": "व्यापक मूल्यांकन की आवश्यकता है...",
        "key_considerations": ["द्वितीयक कारणों से इंकार करें..."],
        "red_flags": ["थंडरक्लैप शुरुआत..."],
        "recommendations": {
          "immediate_actions": ["लाल झंडे सुविधाओं का आकलन करें..."],
          "clinical_evaluation": ["व्यापक न्यूरोलॉजिकल परीक्षा..."]
        }
      }
    }
  }
}
```

## System Behavior

- **Automatic Language Detection**: System detects language from user's message
- **Multilingual Responses**: All responses generated in user's language
- **Fallback to English**: If translation not available, falls back to English
- **No Templates**: All content comes from knowledge base

The system now responds in the user's language automatically!

