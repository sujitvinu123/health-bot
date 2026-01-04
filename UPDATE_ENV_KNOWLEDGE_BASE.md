# Medical Knowledge Base Configuration

The bot needs a medical knowledge base to provide contextual responses. You need to add this to your `.env` file.

## Add to your .env file:

```env
MEDICAL_KNOWLEDGE_BASE={"headache": {"keywords": ["headache", "head pain"], "information": "Headaches are common and can have various causes including stress, tension, dehydration, or underlying conditions.", "general_guidance": "Common types include tension headaches and migraines. Most headaches are not serious, but some may require medical attention.", "home_care": "Rest in a quiet, dark room. Apply a cold or warm compress to your head. Stay hydrated. Over-the-counter pain relievers may help if appropriate for you.", "when_to_consult": "Consult a doctor if: headache is severe or sudden, occurs after head injury, is accompanied by fever/stiff neck/confusion, or if you experience frequent headaches."}, "fever": {"keywords": ["fever", "temperature"], "information": "Fever is a body temperature above normal (typically 98.6°F/37°C). It is often a sign that your body is fighting an infection.", "general_guidance": "Fevers are common with infections. Most fevers are not harmful and help the body fight infections.", "home_care": "Rest, drink plenty of fluids, use light clothing, and take over-the-counter fever reducers if appropriate. Monitor temperature regularly.", "when_to_consult": "Seek medical care if: fever is above 103°F (39.4°C), lasts more than 3 days, is accompanied by severe symptoms, or affects infants/young children."}}
```

This is a minimal example. You can expand it with more medical conditions as needed.

