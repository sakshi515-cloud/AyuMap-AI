"""
Multilingual Text Normalizer for English, Hindi, Marathi, Punjabi, Gujarati, Tamil, and Odia
============================================================
Handles clinical text cleaning, Unicode normalization across Indian scripts,
acronym expansions, and cross-lingual synonym grounding.
"""
import re
import unicodedata

# Standard clinical acronyms and lay terms
MEDICAL_ACRONYMS = {
    "mi": "myocardial infarction hridroga heart attack",
    "htn": "uchha raktachapa essential hypertension high blood pressure",
    "bp": "blood pressure raktachapa raktadab",
    "high bp": "uchha raktachapa high blood pressure hypertension",
    "t2dm": "type 2 diabetes mellitus madhumeha sugar",
    "dm": "diabetes mellitus madhumeha sugar",
    "dm2": "type 2 diabetes mellitus madhumeha",
    "sugar": "madhumeha diabetes mellitus hyperglycemia",
    "gerd": "amlapitta acid reflux gastroesophageal reflux heartburn",
    "ibs": "grahani irritable bowel syndrome malabsorption",
    "ra": "amavata rheumatoid arthritis inflammatory arthritis",
    "oa": "sandhigata vata osteoarthritis degenerative joint",
    "uti": "mutrakrichhra urinary tract infection dysuria burning urine",
    "copd": "tamaka shwasa chronic obstructive pulmonary asthma",
    "sob": "tamaka shwasa shortness of breath dyspnea"
}

# Cross-lingual grounding dictionary (Hindi/Marathi -> Transliterated & English concepts)
CROSS_LINGUAL_SYNONYMS = {
    # Hindi
    "मधुमेह": "madhumeha diabetes mellitus sugar prameha",
    "शुगर": "madhumeha diabetes sugar",
    "ज्वर": "jvara fever pyrexia bukhar taap",
    "बुखार": "jvara fever pyrexia bukhar",
    "आमवात": "amavata rheumatoid arthritis gathiya joint swelling",
    "गठिया": "amavata rheumatoid arthritis gathiya sandhivata",
    "संधिगत वात": "sandhigata vata osteoarthritis knee pain joint wear",
    "जोड़ों का घिसना": "sandhigata vata osteoarthritis joint wear",
    "घुटनों में दर्द": "sandhigata vata osteoarthritis knee pain",
    "तमक श्वास": "tamaka shwasa bronchial asthma dyspnea wheezing dama",
    "दमा": "tamaka shwasa asthma dama breathlessness",
    "श्वास": "tamaka shwasa asthma breathlessness",
    "कास": "kasa cough bronchitis khansi",
    "खांसी": "kasa cough bronchitis khansi",
    "कफ": "kasa cough phlegm bronchitis",
    "अम्लपित्त": "amlapitta hyperacidity gerd acid reflux heartburn",
    "एसिडिटी": "amlapitta hyperacidity gerd acidity",
    "सीने में जलन": "amlapitta heartburn acid reflux gerd",
    "खट्टी डकार": "amlapitta hyperacidity sour belching gerd",
    "कामला": "kamala jaundice hepato biliary peeliya",
    "पीलिया": "kamala jaundice hyperbilirubinemia peeliya",
    "अतिसार": "atisara diarrhea enteritis loose motions dast",
    "दस्त": "atisara diarrhea loose motions dast",
    "संग्रहणी": "grahani malabsorption ibs chronic indigestion",
    "अर्श": "arsha piles hemorrhoids bawasir",
    "बवासीर": "arsha piles hemorrhoids bawasir",
    "हृद्रोग": "hridroga heart disease cardiac angina",
    "हार्ट अटैक": "hridroga acute myocardial infarction heart attack cardiac",
    "उच्च रक्तचाप": "uchha raktachapa hypertension high blood pressure",
    "शीतपित्त": "sheetapitta urticaria hives skin allergy pitti",
    "पित्ती": "sheetapitta urticaria hives pitti allergic rash",
    "अनिद्रा": "anidra insomnia sleep deprivation sleeplessness",
    "नींद न आना": "anidra insomnia sleeplessness",
    "शिरःशूल": "shirashula tension headache cephalea sirdard",
    "सिरदर्द": "shirashula headache cephalea sirdard",
    "विबंध": "vibandha constipation kabz",
    "कब्ज": "vibandha constipation kabz",
    "पक्षाघात": "pakshaghata hemiplegia stroke paralysis lakwa",
    "लकवा": "pakshaghata paralysis stroke hemiplegia lakwa",
    "अग्निमांद्य": "agnimandya dyspepsia indigestion bhuk na lagna",
    "अपचन": "agnimandya dyspepsia indigestion apachan",
    "मूत्रकृच्छ्र": "mutrakrichhra dysuria uti painful urination",
    "पेशाब में जलन": "mutrakrichhra dysuria burning urine uti",
    "वातरक्त": "vatarakta gout hyperuricemia uric acid",
    "स्थौल्य": "sthaulya obesity overweight motapa",
    "मोटापा": "sthaulya obesity overweight motapa",
    "कुष्ठ": "kushtha eczema psoriasis charm rog skin disease",
    "चर्मरोग": "kushtha skin disease eczema psoriasis",
    "पाण्डु": "pandu anemia iron deficiency khoon ki kami",
    "खून की कमी": "pandu anemia iron deficiency",
    "व्रण": "vrana ulcer wound purana ghav",

    # Marathi
    "ताप": "jvara fever pyrexia taap",
    "कणकण": "jvara fever mild fever",
    "सांधेदुखी": "sandhigata vata amavata joint pain osteoarthritis arthritis",
    "सांध्यांची सूज": "amavata rheumatoid arthritis joint swelling",
    "संधिवात": "amavata rheumatoid arthritis sandhivata",
    "गुडघेदुखी": "sandhigata vata knee pain osteoarthritis",
    "दम": "tamaka shwasa bronchial asthma dyspnea wheezing dam",
    "दम लागणे": "tamaka shwasa breathlessness asthma",
    "खोकला": "kasa cough bronchitis khokla",
    "पित्त": "amlapitta hyperacidity acid reflux heartburn pitta",
    "छातीत जळजळ": "amlapitta heartburn acid reflux gerd",
    "कावीळ": "kamala jaundice kavil",
    "जुलाब": "atisara diarrhea loose motions julab",
    "पोट बिघडणे": "atisara diarrhea loose motions",
    "मूळव्याध": "arsha piles hemorrhoids mulvyadh",
    "हृदयविकार": "hridroga heart disease cardiac angina",
    "उच्च रक्तदाब": "uchha raktachapa hypertension high blood pressure",
    "अंगावर गांधी": "sheetapitta urticaria hives skin allergy",
    "पुरळ": "sheetapitta kushtha skin rash allergic eruption",
    "झोप न येणे": "anidra insomnia sleeplessness nidranash",
    "निद्रानाश": "anidra insomnia sleeplessness",
    "डोकेदुखी": "shirashula tension headache dokedukhi",
    "डोके जड": "shirashula headache head heaviness",
    "बद्धकोष्ठता": "vibandha constipation baddhakoshthata",
    "संडास साफ न होणे": "vibandha constipation hard stool",
    "अर्धांगवायू": "pakshaghata hemiplegia stroke paralysis ardhangvayu",
    "भूक न लागणे": "agnimandya dyspepsia loss of appetite",
    "लघवी करताना आग": "mutrakrichhra dysuria burning urine uti",
    "लघवीत जळजळ": "mutrakrichhra dysuria burning urine",
    "लठ्ठपणा": "sthaulya obesity overweight lathhapana",
    "रक्ताची कमतरता": "pandu anemia iron deficiency raktalpta",
    "जखम": "vrana ulcer chronic wound jakham",
    "पांढुरोग": "pandu anemia pale complexion",
    # Punjabi (Gurmukhi)
    "ਬੁਖਾਰ": "jvara fever pyrexia bukhar",
    "ਬੁਖ਼ਾਰ": "jvara fever pyrexia bukhar",
    "ਮਧੂਮੇਹ": "madhumeha diabetes mellitus sugar prameha",
    "ਸ਼ੂਗਰ": "madhumeha diabetes mellitus sugar",
    "ਦਮਾ": "tamaka shwasa asthma dyspnea wheezing",
    "ਜੋੜਾਂ ਦਾ ਦਰਦ": "sandhigata vata amavata joint pain arthritis",
    "ਉੱਚ ਰਕਤਚਾਪ": "uchha raktachapa hypertension high blood pressure",
    # Gujarati
    "તાવ": "jvara fever pyrexia taap",
    "મધુપ્રમેહ": "madhumeha diabetes mellitus sugar prameha",
    "ડાયાબિટીસ": "madhumeha diabetes mellitus sugar",
    "દમ": "tamaka shwasa asthma dyspnea wheezing",
    "સાંધાનો દુખાવો": "sandhigata vata amavata joint pain arthritis",
    "ઉચ્ચ રક્તચાપ": "uchha raktachapa hypertension high blood pressure",
    # Tamil
    "காய்ச்சல்": "jvara fever pyrexia",
    "நீரிழிவு": "madhumeha diabetes mellitus sugar prameha",
    "ஆஸ்துமா": "tamaka shwasa asthma dyspnea wheezing",
    "மூட்டு வலி": "sandhigata vata amavata joint pain arthritis",
    "உயர் இரத்த அழுத்தம்": "uchha raktachapa hypertension high blood pressure",
    # Odia
    "ଜ୍ୱର": "jvara fever pyrexia",
    "ମଧୁମେହ": "madhumeha diabetes mellitus sugar prameha",
    "ଆଜମା": "tamaka shwasa asthma dyspnea wheezing",
    "ଗଣ୍ଠି ଯନ୍ତ୍ରଣା": "sandhigata vata amavata joint pain arthritis",
    "ଉଚ୍ଚ ରକ୍ତଚାପ": "uchha raktachapa hypertension high blood pressure",
}

# Stopwords across English, Hindi, and Marathi
STOP_WORDS = {
    # English
    'a', 'an', 'the', 'and', 'or', 'in', 'on', 'at', 'to', 'for', 'of', 'with',
    'by', 'about', 'is', 'are', 'was', 'were', 'be', 'been', 'patient', 'complaining',
    'history', 'case', 'having', 'has', 'severe', 'mild', 'chronic', 'acute',
    # Hindi
    'का', 'की', 'के', 'में', 'पर', 'से', 'को', 'और', 'या', 'है', 'हैं', 'था', 'थी', 'थे',
    'होना', 'रहा', 'रही', 'होने', 'वाला', 'वाली', 'वाले',
    # Marathi
    'चा', 'ची', 'चे', 'च्या', 'मध्ये', 'वर', 'पासून', 'आणि', 'किंवा', 'आहे', 'आहेत', 'होते',
    'होणे', 'लागणे', 'येणे', 'असणे', 'खूप', 'फार'
}

def clean_text(text: str) -> str:
    """Cleans punctuation, normalizes Unicode, strips excess whitespace."""
    if not text:
        return ""
    # Normalize Unicode (NFC standard)
    text = unicodedata.normalize('NFC', text)
    text = text.lower()
    # Replace punctuation characters with spaces while preserving Devanagari letters and Latin alphanumeric
    # Devanagari Unicode block: \u0900-\u097F
    text = re.sub(r'[-/\\_,;:!?()\[\]"\'\.\।\॥]', ' ', text)
    # Preserve Unicode letters and combining marks from all supported Indian scripts.
    # Python's \w alone drops some vowel signs/combining marks in Tamil and other scripts.
    kept = []
    for ch in text:
        category = unicodedata.category(ch)
        if ch.isspace() or category[0] in ('L', 'M', 'N') or ch == '_':
            kept.append(ch)
        else:
            kept.append(' ')
    text = ''.join(kept)
    # Collapse multiple spaces
    text = re.sub(r'\s+', ' ', text).strip()
    return text

def expand_acronyms_and_multilingual(text: str) -> str:
    """Expands medical acronyms and augments Devanagari terms with cross-lingual synonyms."""
    cleaned = clean_text(text)
    augmented_parts = [cleaned]

    # Check multi-word cross lingual matches
    for term, expansion in CROSS_LINGUAL_SYNONYMS.items():
        if term in cleaned:
            augmented_parts.append(expansion)

    # Check word-by-word acronyms
    words = cleaned.split()
    for word in words:
        if word in MEDICAL_ACRONYMS:
            augmented_parts.append(MEDICAL_ACRONYMS[word])
        if word in CROSS_LINGUAL_SYNONYMS:
            augmented_parts.append(CROSS_LINGUAL_SYNONYMS[word])

    return " ".join(augmented_parts)

def tokenize(text: str, remove_stopwords: bool = True) -> list[str]:
    """Tokenizes text, strips stopwords, and returns meaningful tokens."""
    expanded = expand_acronyms_and_multilingual(text)
    tokens = expanded.split()
    if remove_stopwords:
        tokens = [t for t in tokens if t not in STOP_WORDS and len(t) > 1]
    return list(dict.fromkeys(tokens)) # preserve order, remove duplicates

def normalize_medical_term(text: str) -> str:
    """Returns space-separated normalized representation."""
    tokens = tokenize(text, remove_stopwords=False)
    return " ".join(tokens)
