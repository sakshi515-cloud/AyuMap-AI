/**
 * AI-Assisted NAMASTE & ICD-11 TM2 Terminology Mapping Portal Controller
 * Full multilingual interface handling for English, Hindi, and Marathi.
 * Features automated Expert Review in Percentages (no manual approved/none options).
 */

// Multilingual UI Translation Dictionary
const I18N_DICT = {
  en: {
    portal_title: "AI-Assisted and Explainable API for Intelligent Mapping of NAMASTE and ICD-11 TM2 Terminologies in Indian EMR Systems",
    portal_subtitle: "Standardized AYUSH NAMASTE & WHO ICD-11 TM2 Terminology Harmonization for Indian Healthcare",
    system_status: "Database Active (NAMASTE / ICD-11)",
    input_section_title: "Medical Terminology Input Form",
    instruction_text: "Enter a medical term in English, Hindi, or Marathi to find a possible matching terminology.",
    label_term: "Enter Medical Term",
    term_placeholder: "e.g., Madhumeha, Fever, सांधेदुखी, High BP, Acidity...",
    label_lang: "Select Input Language",
    label_desc: "Optional Description / Clinical Context",
    desc_placeholder: "e.g., Patient complaining of burning chest pain, acidity after meals...",
    btn_find: "Find Matching Term",
    btn_searching: "Searching Terminology...",
    quick_examples_label: "Click any example to test instantly:",
    
    // Result Card
    result_card_title: "Terminology Mapping Result",
    label_original_term: "Entered Medical Term",
    label_matched_term: "Suggested Matching Term",
    label_matching_code: "Verified Standard Codes",
    label_confidence: "Matching Confidence Score",
    label_explanation: "Simple Explanation",
    label_mapping_status: "Mapping Status",
    label_method: "Matching Algorithm",
    label_category: "Clinical Category",
    label_alternatives: "Alternative Candidates",
    
    // Status Labels
    status_match_found: "Possible Match Found",
    status_review_required: "Requires Expert Review",
    status_no_match: "No Suitable Match Found",

    // Confidence Note
    confidence_note: "A higher score means the terms are more similar. It does not guarantee that the medical meanings are identical.",
    
    // Expert Review in Percentages
    review_card_title: "Clinical Expert Review Requirement",
    label_expert_review_pct: "Expert Review Requirement",
    label_review_priority: "Human-in-the-Loop Review Priority",
    label_expert_status: "Expert Review (%)",

    // Final Result
    final_card_title: "Final Terminology Result & Verification",
    btn_download_json: "Download JSON",
    btn_download_csv: "Download CSV",
    
    // Audit History
    audit_card_title: "Recent Terminology Mappings (EMR Audit Trail)",
    table_col_id: "ID",
    table_col_term: "Entered Term",
    table_col_matched: "Suggested NAMASTE Term",
    table_col_code: "Codes (NAMASTE / ICD-11)",
    table_col_confidence: "Confidence",
    table_col_status: "Status",
    table_col_review: "Expert Review (%)",
    table_col_actions: "Actions",
    btn_export_all_csv: "Export All History (CSV)"
  },
  
  hi: {
    portal_title: "भारतीय ईएमआर प्रणालियों में NAMASTE और ICD-11 TM2 शब्दावली के बुद्धिमान मिलान हेतु एआई-सहायक एवं व्याख्यात्मक एपीआई",
    portal_subtitle: "भारतीय स्वास्थ्य सेवा के लिए मानकीकृत आयुष NAMASTE एवं WHO ICD-11 TM2 शब्दावली समन्वय",
    system_status: "डेटाबेस सक्रिय (NAMASTE / ICD-11)",
    input_section_title: "चिकित्सा शब्दावली इनपुट फॉर्म",
    instruction_text: "संभावित चिकित्सा शब्दावली खोजने के लिए अंग्रेजी, हिंदी या मराठी में एक चिकित्सा शब्द दर्ज करें।",
    label_term: "चिकित्सा शब्द दर्ज करें",
    term_placeholder: "उदा. मधुमेह, बुखार, सांधेदुखी, हाई बीपी, एसिडिटी...",
    label_lang: "इनपुट भाषा चुनें",
    label_desc: "अतिरिक्त विवरण / नैदानिक संदर्भ (वैकल्पिक)",
    desc_placeholder: "उदा. भोजन के बाद सीने में जलन, खट्टी डकारें...",
    btn_find: "मिलता-जुलता शब्द खोजें",
    btn_searching: "शब्दावली खोजी जा रही है...",
    quick_examples_label: "तुरंत परीक्षण के लिए किसी भी उदाहरण पर क्लिक करें:",
    
    // Result Card
    result_card_title: "शब्दावली मिलान परिणाम",
    label_original_term: "दर्ज किया गया चिकित्सा शब्द",
    label_matched_term: "सुझाया गया मिलता-जुलता शब्द",
    label_matching_code: "प्रमाणित मानक कोड",
    label_confidence: "समानता स्कोर (Confidence)",
    label_explanation: "सरल व्याख्या",
    label_mapping_status: "मैपिंग स्थिति",
    label_method: "मिलान विधि (Algorithm)",
    label_category: "चिकित्सा श्रेणी",
    label_alternatives: "वैकल्पिक उम्मीदवार शब्द",
    
    // Status Labels
    status_match_found: "संभावित मिलान मिला",
    status_review_required: "विशेषज्ञ समीक्षा आवश्यक है",
    status_no_match: "कोई उपयुक्त मिलान नहीं मिला",

    // Confidence Note
    confidence_note: "अधिक स्कोर का मतलब है कि दोनों शब्द अधिक मिलते-जुलते हैं। इसका मतलब यह नहीं है कि दोनों का चिकित्सा अर्थ बिल्कुल समान है।",
    
    // Expert Review in Percentages
    review_card_title: "चिकित्सा विशेषज्ञ समीक्षा आवश्यकता",
    label_expert_review_pct: "विशेषज्ञ समीक्षा आवश्यकता",
    label_review_priority: "मानव समीक्षा प्राथमिकता",
    label_expert_status: "विशेषज्ञ समीक्षा (%)",

    // Final Result
    final_card_title: "अंतिम शब्दावली परिणाम एवं सत्यापन",
    btn_download_json: "डाउनलोड JSON",
    btn_download_csv: "डाउनलोड CSV",
    
    // Audit History
    audit_card_title: "हाल ही में किए गए शब्दावली मैपिंग (ईएमआर ऑडिट ट्रेल)",
    table_col_id: "आईडी",
    table_col_term: "दर्ज शब्द",
    table_col_matched: "सुझाया गया आयुष शब्द",
    table_col_code: "कोड (NAMASTE / ICD-11)",
    table_col_confidence: "समानता",
    table_col_status: "स्थिति",
    table_col_review: "विशेषज्ञ समीक्षा (%)",
    table_col_actions: "कार्रवाई",
    btn_export_all_csv: "सभी इतिहास निर्यात करें (CSV)"
  },
  
  mr: {
    portal_title: "भारतीय ईएमआर प्रणालींमध्ये NAMASTE आणि ICD-11 TM2 संज्ञांच्या बुद्धिमान मॅपिंगसाठी एआय-सहाय्यक व स्पष्टीकरणात्मक एपीआय",
    portal_subtitle: "भारतीय आरोग्यसेवेसाठी प्रमाणित आयुष NAMASTE आणि WHO ICD-11 TM2 संज्ञांचे सुसूत्रीकरण",
    system_status: "डेटाबेस सुरू आहे (NAMASTE / ICD-11)",
    input_section_title: "वैद्यकीय संज्ञा इनपुट फॉर्म",
    instruction_text: "संभाव्य जुळणारी वैद्यकीय संज्ञा शोधण्यासाठी इंग्रजी, हिंदी किंवा मराठीमध्ये संज्ञा प्रविष्ट करा.",
    label_term: "वैद्यकीय संज्ञा प्रविष्ट करा",
    term_placeholder: "उदा. मधुमेह, ताप, सांधेदुखी, हाय बीपी, पित्त...",
    label_lang: "इनपुट भाषा निवडा",
    label_desc: "अधिक माहिती / नैदानिक संदर्भ (ऐच्छिक)",
    desc_placeholder: "उदा. जेवणानंतर छातीत जळजळ होणे, आंबट ढेकर येणे...",
    btn_find: "जुळणारी संज्ञा शोधा",
    btn_searching: "संज्ञा शोधत आहे...",
    quick_examples_label: "त्वरित तपासणीसाठी कोणत्याही उदाहरणावर क्लिक करा:",
    
    // Result Card
    result_card_title: "संज्ञा मॅपिंग निकाल",
    label_original_term: "प्रविष्ट केलेली वैद्यकीय संज्ञा",
    label_matched_term: "सुचवलेली जुळणारी संज्ञा",
    label_matching_code: "प्रमाणित मानक कोड",
    label_confidence: "साम्य स्कोअर (Confidence)",
    label_explanation: "सोपे स्पष्टीकरण",
    label_mapping_status: "मॅपिंग स्थिती",
    label_method: "मॅपिंग अल्गोरिदम",
    label_category: "वैद्यकीय वर्गवारी",
    label_alternatives: "इतर संभाव्य संज्ञा",
    
    // Status Labels
    status_match_found: "संभाव्य जुळणारी संज्ञा सापडली",
    status_review_required: "तज्ज्ञांकडून पडताळणी आवश्यक",
    status_no_match: "कोणतीही जुळणारी संज्ञा सापडली नाही",

    // Confidence Note
    confidence_note: "जास्त स्कोअर म्हणजे दोन्ही संज्ञा अधिक मिळत्या-जुळत्या आहेत. याचा अर्थ दोन्हींचा वैद्यकीय अर्थ पूर्णपणे सारखाच आहे, असे नाही.",
    
    // Expert Review in Percentages
    review_card_title: "वैद्यकीय तज्ज्ञ पुनरावलोकन आवश्यकता",
    label_expert_review_pct: "तज्ज्ञ पुनरावलोकन आवश्यकता",
    label_review_priority: "तज्ज्ञ पुनरावलोकन प्राधान्य",
    label_expert_status: "तज्ज्ञ पुनरावलोकन (%)",

    // Final Result
    final_card_title: "अंतिम संज्ञा निकाल व प्रमाणीकरण",
    btn_download_json: "डाउनलोड JSON",
    btn_download_csv: "डाउनलोड CSV",
    
    // Audit History
    audit_card_title: "अलीकडील संज्ञा मॅपिंग (ईएमआर ऑडिट ट्रेल)",
    table_col_id: "आयडी",
    table_col_term: "प्रविष्ट संज्ञा",
    table_col_matched: "सुचवलेली आयुष संज्ञा",
    table_col_code: "कोड (NAMASTE / ICD-11)",
    table_col_confidence: "साम्य",
    table_col_status: "स्थिती",
    table_col_review: "तज्ज्ञ पुनरावलोकन (%)",
    table_col_actions: "कृती",
    btn_export_all_csv: "सर्व इतिहास डाउनलोड करा (CSV)"
  }
};


// Additional interface languages. Terminology matching coverage depends on available synonym records.
const EXTRA_I18N = {
  pa: { portal_title:"ਭਾਰਤੀ EMR ਪ੍ਰਣਾਲੀਆਂ ਵਿੱਚ NAMASTE ਅਤੇ ICD-11 TM2 ਸ਼ਬਦਾਵਲੀ ਮੈਪਿੰਗ ਲਈ AI ਸਹਾਇਤਾ ਪ੍ਰਣਾਲੀ", portal_subtitle:"ਭਾਰਤੀ ਸਿਹਤ ਸੇਵਾ ਲਈ AYUSH ਸ਼ਬਦਾਵਲੀ ਮਿਆਰੀਕਰਨ", system_status:"ਡਾਟਾਬੇਸ ਸਰਗਰਮ", input_section_title:"ਮੈਡੀਕਲ ਸ਼ਬਦਾਵਲੀ ਦਾਖਲਾ ਫਾਰਮ", instruction_text:"ਮੈਚ ਲੱਭਣ ਲਈ ਚੁਣੀ ਭਾਸ਼ਾ ਵਿੱਚ ਮੈਡੀਕਲ ਸ਼ਬਦ ਲਿਖੋ।", label_term:"ਮੈਡੀਕਲ ਸ਼ਬਦ ਦਰਜ ਕਰੋ", term_placeholder:"ਉਦਾਹਰਨ: ਮਧੂਮੇਹ, ਬੁਖ਼ਾਰ, ਦਮਾ", label_lang:"ਭਾਸ਼ਾ ਚੁਣੋ", label_desc:"ਵਾਧੂ ਵੇਰਵਾ / ਕਲੀਨੀਕਲ ਸੰਦਰਭ", desc_placeholder:"ਮਰੀਜ਼ ਦੇ ਲੱਛਣਾਂ ਜਾਂ ਸੰਦਰਭ ਦਾ ਵੇਰਵਾ", btn_find:"ਮਿਲਦਾ ਸ਼ਬਦ ਲੱਭੋ", btn_searching:"ਖੋਜ ਜਾਰੀ ਹੈ...", quick_examples_label:"ਤੁਰੰਤ ਜਾਂਚ ਲਈ ਉਦਾਹਰਨ ਚੁਣੋ:", result_card_title:"ਸ਼ਬਦਾਵਲੀ ਮੈਪਿੰਗ ਨਤੀਜਾ", label_original_term:"ਦਰਜ ਕੀਤਾ ਸ਼ਬਦ", label_matched_term:"ਸੁਝਾਇਆ ਗਿਆ ਸ਼ਬਦ", label_matching_code:"ਮਿਆਰੀ ਕੋਡ", label_confidence:"ਸਮਾਨਤਾ ਸਕੋਰ", label_explanation:"ਵਿਆਖਿਆ", label_mapping_status:"ਮੈਪਿੰਗ ਸਥਿਤੀ", label_method:"ਮੈਚਿੰਗ ਵਿਧੀ", label_category:"ਸ਼੍ਰੇਣੀ", label_alternatives:"ਹੋਰ ਸੰਭਾਵੀ ਸ਼ਬਦ", status_match_found:"ਸੰਭਾਵੀ ਮੇਲ ਮਿਲਿਆ", status_review_required:"ਮਾਹਿਰ ਸਮੀਖਿਆ ਲੋੜੀਂਦੀ", status_no_match:"ਕੋਈ ਢੁੱਕਵਾਂ ਮੇਲ ਨਹੀਂ", confidence_note:"ਵੱਧ ਸਕੋਰ ਸ਼ਬਦਾਂ ਦੀ ਸਮਾਨਤਾ ਦਰਸਾਉਂਦਾ ਹੈ; ਇਹ ਕਲੀਨੀਕਲ ਸਮਾਨਤਾ ਦੀ ਗਾਰੰਟੀ ਨਹੀਂ।", review_card_title:"ਮਾਹਿਰ ਸਮੀਖਿਆ ਲੋੜ", label_expert_review_pct:"ਮਾਹਿਰ ਸਮੀਖਿਆ ਲੋੜ", label_review_priority:"ਮਨੁੱਖੀ ਸਮੀਖਿਆ ਤਰਜੀਹ", label_expert_status:"ਮਾਹਿਰ ਸਮੀਖਿਆ (%)", final_card_title:"ਅੰਤਿਮ ਸ਼ਬਦਾਵਲੀ ਨਤੀਜਾ", btn_download_json:"JSON ਡਾਊਨਲੋਡ ਕਰੋ", btn_download_csv:"CSV ਡਾਊਨਲੋਡ ਕਰੋ", audit_card_title:"ਹਾਲੀਆ ਮੈਪਿੰਗ ਰਿਕਾਰਡ", table_col_id:"ID", table_col_term:"ਦਰਜ ਸ਼ਬਦ", table_col_matched:"ਸੁਝਾਇਆ ਸ਼ਬਦ", table_col_code:"ਕੋਡ", table_col_confidence:"ਸਮਾਨਤਾ", table_col_status:"ਸਥਿਤੀ", table_col_review:"ਮਾਹਿਰ ਸਮੀਖਿਆ", table_col_actions:"ਕਾਰਵਾਈ", btn_export_all_csv:"ਸਾਰਾ ਇਤਿਹਾਸ CSV ਵਿੱਚ ਡਾਊਨਲੋਡ ਕਰੋ" },
  gu: { portal_title:"ભારતીય EMR સિસ્ટમમાં NAMASTE અને ICD-11 TM2 શબ્દાવલીના બુદ્ધિશાળી મેપિંગ માટે AI સહાય", portal_subtitle:"ભારતીય આરોગ્યસેવા માટે AYUSH શબ્દાવલીનું માનકીકરણ", system_status:"ડેટાબેઝ સક્રિય", input_section_title:"તબીબી શબ્દાવલી દાખલ ફોર્મ", instruction_text:"મેળ ખાતો શબ્દ શોધવા પસંદ કરેલી ભાષામાં તબીબી શબ્દ દાખલ કરો.", label_term:"તબીબી શબ્દ દાખલ કરો", term_placeholder:"દા.ત. મધુમેહ, તાવ, દમ", label_lang:"ભાષા પસંદ કરો", label_desc:"વૈકલ્પિક વર્ણન / ક્લિનિકલ સંદર્ભ", desc_placeholder:"દર્દીના લક્ષણો અથવા સંદર્ભ લખો", btn_find:"મેળ ખાતો શબ્દ શોધો", btn_searching:"શોધ ચાલુ છે...", quick_examples_label:"ઝડપી પરીક્ષણ માટે ઉદાહરણ પસંદ કરો:", result_card_title:"શબ્દાવલી મેપિંગ પરિણામ", label_original_term:"દાખલ કરેલો શબ્દ", label_matched_term:"સૂચવાયેલ શબ્દ", label_matching_code:"માનક કોડ", label_confidence:"સમાનતા સ્કોર", label_explanation:"સમજૂતી", label_mapping_status:"મેપિંગ સ્થિતિ", label_method:"મેચિંગ પદ્ધતિ", label_category:"શ્રેણી", label_alternatives:"વૈકલ્પિક શબ્દો", status_match_found:"સંભવિત મેળ મળ્યો", status_review_required:"નિષ્ણાત સમીક્ષા જરૂરી", status_no_match:"યોગ્ય મેળ મળ્યો નથી", confidence_note:"ઊંચો સ્કોર શબ્દોની સમાનતા બતાવે છે; તે તબીબી સમાનતાની ખાતરી નથી.", review_card_title:"નિષ્ણાત સમીક્ષા જરૂરિયાત", label_expert_review_pct:"નિષ્ણાત સમીક્ષા જરૂરિયાત", label_review_priority:"માનવીય સમીક્ષા પ્રાથમિકતા", label_expert_status:"નિષ્ણાત સમીક્ષા (%)", final_card_title:"અંતિમ શબ્દાવલી પરિણામ", btn_download_json:"JSON ડાઉનલોડ", btn_download_csv:"CSV ડાઉનલોડ", audit_card_title:"તાજેતરના મેપિંગ રેકોર્ડ", table_col_id:"ID", table_col_term:"દાખલ શબ્દ", table_col_matched:"સૂચવાયેલ શબ્દ", table_col_code:"કોડ", table_col_confidence:"સમાનતા", table_col_status:"સ્થિતિ", table_col_review:"નિષ્ણાત સમીક્ષા", table_col_actions:"ક્રિયા", btn_export_all_csv:"બધો ઇતિહાસ CSVમાં ડાઉનલોડ કરો" },
  ta: { portal_title:"இந்திய EMR அமைப்புகளில் NAMASTE மற்றும் ICD-11 TM2 சொற்களை அறிவார்ந்த முறையில் இணைக்கும் AI உதவி அமைப்பு", portal_subtitle:"இந்திய சுகாதாரத்திற்கான AYUSH சொற்களஞ்சிய ஒருமைப்படுத்தல்", system_status:"தரவுத்தளம் செயல்பாட்டில்", input_section_title:"மருத்துவ சொல் உள்ளீட்டு படிவம்", instruction_text:"பொருத்தமான சொல்லைக் கண்டறிய தேர்ந்தெடுத்த மொழியில் மருத்துவச் சொல்லை உள்ளிடவும்.", label_term:"மருத்துவச் சொல்லை உள்ளிடவும்", term_placeholder:"எ.கா. நீரிழிவு, காய்ச்சல், ஆஸ்துமா", label_lang:"மொழியைத் தேர்ந்தெடுக்கவும்", label_desc:"கூடுதல் விளக்கம் / மருத்துவச் சூழல்", desc_placeholder:"நோயாளியின் அறிகுறிகள் அல்லது சூழலை எழுதவும்", btn_find:"பொருத்தமான சொல்லைக் கண்டறி", btn_searching:"தேடுகிறது...", quick_examples_label:"சோதனைக்கு ஓர் எடுத்துக்காட்டைத் தேர்ந்தெடுக்கவும்:", result_card_title:"சொல் பொருத்த முடிவு", label_original_term:"உள்ளிட்ட சொல்", label_matched_term:"பரிந்துரைக்கப்பட்ட சொல்", label_matching_code:"தரநிலைக் குறியீடு", label_confidence:"ஒற்றுமை மதிப்பெண்", label_explanation:"விளக்கம்", label_mapping_status:"பொருத்த நிலை", label_method:"பொருத்த முறை", label_category:"வகை", label_alternatives:"மாற்று சொற்கள்", status_match_found:"சாத்தியமான பொருத்தம் கிடைத்தது", status_review_required:"நிபுணர் மதிப்பாய்வு தேவை", status_no_match:"பொருத்தமான சொல் இல்லை", confidence_note:"அதிக மதிப்பெண் சொற்களின் ஒற்றுமையைக் காட்டும்; மருத்துவப் பொருள் ஒன்றே என உறுதி செய்யாது.", review_card_title:"நிபுணர் மதிப்பாய்வு தேவை", label_expert_review_pct:"மதிப்பாய்வு தேவை", label_review_priority:"மனித மதிப்பாய்வு முன்னுரிமை", label_expert_status:"நிபுணர் மதிப்பாய்வு (%)", final_card_title:"இறுதி சொல் முடிவு", btn_download_json:"JSON பதிவிறக்கு", btn_download_csv:"CSV பதிவிறக்கு", audit_card_title:"சமீபத்திய பொருத்தப் பதிவுகள்", table_col_id:"ID", table_col_term:"உள்ளிட்ட சொல்", table_col_matched:"பரிந்துரைக்கப்பட்ட சொல்", table_col_code:"குறியீடு", table_col_confidence:"ஒற்றுமை", table_col_status:"நிலை", table_col_review:"மதிப்பாய்வு", table_col_actions:"செயல்கள்", btn_export_all_csv:"அனைத்து பதிவுகளையும் CSV ஆகப் பதிவிறக்கு" },
  or: { portal_title:"ଭାରତୀୟ EMR ପ୍ରଣାଳୀରେ NAMASTE ଏବଂ ICD-11 TM2 ଶବ୍ଦାବଳୀର ବୁଦ୍ଧିମାନ ମ୍ୟାପିଂ ପାଇଁ AI ସହାୟତା", portal_subtitle:"ଭାରତୀୟ ସ୍ୱାସ୍ଥ୍ୟସେବା ପାଇଁ AYUSH ଶବ୍ଦାବଳୀ ମାନକୀକରଣ", system_status:"ଡାଟାବେସ୍ ସକ୍ରିୟ", input_section_title:"ଚିକିତ୍ସା ଶବ୍ଦାବଳୀ ଇନପୁଟ୍ ଫର୍ମ", instruction_text:"ମେଳ ଖାଉଥିବା ଶବ୍ଦ ଖୋଜିବାକୁ ବାଛିଥିବା ଭାଷାରେ ଶବ୍ଦ ଲେଖନ୍ତୁ।", label_term:"ଚିକିତ୍ସା ଶବ୍ଦ ଲେଖନ୍ତୁ", term_placeholder:"ଉଦାହରଣ: ମଧୁମେହ, ଜ୍ୱର, ଆଜମା", label_lang:"ଭାଷା ବାଛନ୍ତୁ", label_desc:"ଅତିରିକ୍ତ ବିବରଣୀ / କ୍ଲିନିକାଲ୍ ପରିପ୍ରେକ୍ଷ୍ୟ", desc_placeholder:"ରୋଗୀଙ୍କ ଲକ୍ଷଣ କିମ୍ବା ପରିପ୍ରେକ୍ଷ୍ୟ ଲେଖନ୍ତୁ", btn_find:"ମେଳ ଖାଉଥିବା ଶବ୍ଦ ଖୋଜନ୍ତୁ", btn_searching:"ଖୋଜା ଚାଲିଛି...", quick_examples_label:"ପରୀକ୍ଷା ପାଇଁ ଉଦାହରଣ ବାଛନ୍ତୁ:", result_card_title:"ଶବ୍ଦାବଳୀ ମ୍ୟାପିଂ ଫଳାଫଳ", label_original_term:"ଦିଆଯାଇଥିବା ଶବ୍ଦ", label_matched_term:"ପ୍ରସ୍ତାବିତ ଶବ୍ଦ", label_matching_code:"ମାନକ କୋଡ୍", label_confidence:"ସମାନତା ସ୍କୋର୍", label_explanation:"ବ୍ୟାଖ୍ୟା", label_mapping_status:"ମ୍ୟାପିଂ ସ୍ଥିତି", label_method:"ମେଳ ପଦ୍ଧତି", label_category:"ବର୍ଗ", label_alternatives:"ବିକଳ୍ପ ଶବ୍ଦ", status_match_found:"ସମ୍ଭାବ୍ୟ ମେଳ ମିଳିଲା", status_review_required:"ବିଶେଷଜ୍ଞ ସମୀକ୍ଷା ଆବଶ୍ୟକ", status_no_match:"ଉପଯୁକ୍ତ ମେଳ ମିଳିଲା ନାହିଁ", confidence_note:"ଅଧିକ ସ୍କୋର୍ ଶବ୍ଦର ସମାନତା ଦର୍ଶାଏ; ଏହା ଚିକିତ୍ସା ଅର୍ଥ ସମାନ ବୋଲି ନିଶ୍ଚିତ କରେନାହିଁ।", review_card_title:"ବିଶେଷଜ୍ଞ ସମୀକ୍ଷା ଆବଶ୍ୟକତା", label_expert_review_pct:"ସମୀକ୍ଷା ଆବଶ୍ୟକତା", label_review_priority:"ମାନବ ସମୀକ୍ଷା ପ୍ରାଥମିକତା", label_expert_status:"ବିଶେଷଜ୍ଞ ସମୀକ୍ଷା (%)", final_card_title:"ଅନ୍ତିମ ଶବ୍ଦାବଳୀ ଫଳାଫଳ", btn_download_json:"JSON ଡାଉନଲୋଡ୍", btn_download_csv:"CSV ଡାଉନଲୋଡ୍", audit_card_title:"ସମ୍ପ୍ରତି ମ୍ୟାପିଂ ରେକର୍ଡ", table_col_id:"ID", table_col_term:"ଦିଆଯାଇଥିବା ଶବ୍ଦ", table_col_matched:"ପ୍ରସ୍ତାବିତ ଶବ୍ଦ", table_col_code:"କୋଡ୍", table_col_confidence:"ସମାନତା", table_col_status:"ସ୍ଥିତି", table_col_review:"ସମୀକ୍ଷା", table_col_actions:"କାର୍ଯ୍ୟ", btn_export_all_csv:"ସମସ୍ତ ଇତିହାସ CSV ଡାଉନଲୋଡ୍" }
};
Object.entries(EXTRA_I18N).forEach(([code, values]) => { I18N_DICT[code] = { ...I18N_DICT.en, ...values }; });

// State Variables
let currentLanguage = 'en';
const LOCALES = {en:'en-IN',hi:'hi-IN',mr:'mr-IN',pa:'pa-IN',gu:'gu-IN',ta:'ta-IN',or:'or-IN'};
function localizeDigits(value, lang=currentLanguage){ return new Intl.NumberFormat(LOCALES[lang] || 'en-IN',{useGrouping:false,maximumFractionDigits:2}).format(Number(value)); }

let currentActiveRecord = null;

// Initialization
document.addEventListener('DOMContentLoaded', () => {
  setupLanguageSelector();
  setupForm();
  setupQuickChips();
  loadAuditHistory();
  applyLanguage(currentLanguage);

  // Check URL parameters for pre-filled term or direct record view
  const params = new URLSearchParams(window.location.search);
  const termParam = params.get('term');
  if (termParam) {
    document.getElementById('medical-term-input').value = termParam;
    processMappingSubmit();
  }
});

// One language selector controls both interface language and input language.
function setupLanguageSelector() {
  const langSelect = document.getElementById('input-language-select');
  if (!langSelect) return;
  try { const saved = localStorage.getItem('appLanguage'); if (saved && [...langSelect.options].some(o => o.value === saved)) langSelect.value = saved; } catch (_) {}
  currentLanguage = langSelect.value || 'en';
  langSelect.addEventListener('change', () => {
    currentLanguage = langSelect.value || 'en';
    try { localStorage.setItem('appLanguage', currentLanguage); } catch (_) {}
    applyLanguage(currentLanguage);
    if (currentActiveRecord) {
      renderResultCard(currentActiveRecord);
      renderExpertReviewMetric(currentActiveRecord);
      renderFinalResultCard(currentActiveRecord);
    }
  });
}

// Apply Language to all UI text nodes
function applyLanguage(lang) {
  const dict = I18N_DICT[lang] || I18N_DICT['en'];
  document.documentElement.lang = lang === 'or' ? 'or' : lang;
  document.querySelectorAll('[data-i18n]').forEach(el => {
    const key = el.getAttribute('data-i18n');
    if (dict[key]) {
      el.textContent = dict[key];
    }
  });

  const termInput = document.getElementById('medical-term-input');
  if (termInput && dict.term_placeholder) {
    termInput.placeholder = dict.term_placeholder;
  }

  const descInput = document.getElementById('medical-desc-input');
  if (descInput && dict.desc_placeholder) {
    descInput.placeholder = dict.desc_placeholder;
  }
}

// Setup Form Submission
function setupForm() {
  const form = document.getElementById('medical-term-form');
  if (form) {
    form.addEventListener('submit', (e) => {
      e.preventDefault();
      processMappingSubmit();
    });
  }
}

// Setup Quick 1-Click Demonstration Chips
function setupQuickChips() {
  document.querySelectorAll('.sample-chip').forEach(chip => {
    chip.addEventListener('click', () => {
      const term = chip.getAttribute('data-term');
      const lang = chip.getAttribute('data-lang') || currentLanguage;
      if (term) {
        document.getElementById('medical-term-input').value = term;
        document.getElementById('input-language-select').value = lang;
        currentLanguage = lang;
        applyLanguage(currentLanguage);
        processMappingSubmit();
      }
    });
  });
}

// Process Mapping Submission via API
async function processMappingSubmit() {
  const termInput = document.getElementById('medical-term-input');
  const term = termInput.value.trim();
  const langSelect = document.getElementById('input-language-select');
  const inputLang = langSelect.value || currentLanguage;
  const desc = document.getElementById('medical-desc-input').value.trim();

  if (!term) {
    showToast('Please enter a medical term / कृपया एक चिकित्सा शब्द दर्ज करें.', 'warning');
    return;
  }

  const btn = document.getElementById('btn-find-term');
  const btnSpinner = document.getElementById('btn-spinner');
  const btnText = document.getElementById('btn-text');
  const dict = I18N_DICT[currentLanguage];

  btn.disabled = true;
  btnSpinner.classList.remove('d-none');
  btnText.textContent = dict.btn_searching;

  try {
    const response = await fetch('/api/mapping', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        term: term,
        language: inputLang,
        description: desc
      })
    });

    const result = await response.json();
    if (!response.ok || result.status !== 'success') {
      throw new Error(result.message || 'Mapping request failed');
    }

    currentActiveRecord = result.data;

    // Reveal and Render Sections
    document.getElementById('initial-placeholder').classList.add('d-none');
    document.getElementById('mapping-results-section').classList.remove('d-none');
    document.getElementById('expert-review-section').classList.remove('d-none');
    document.getElementById('final-result-section').classList.remove('d-none');

    renderResultCard(currentActiveRecord);
    renderExpertReviewMetric(currentActiveRecord);
    renderFinalResultCard(currentActiveRecord);

    document.getElementById('mapping-results-section').scrollIntoView({ behavior: 'smooth', block: 'start' });

    loadAuditHistory();
    showToast('Medical term mapped successfully!', 'success');

  } catch (error) {
    console.error('Mapping error:', error);
    showToast(error.message || 'Failed to map terminology', 'danger');
  } finally {
    btn.disabled = false;
    btnSpinner.classList.add('d-none');
    btnText.textContent = dict.btn_find;
  }
}

// Render Mapping Result Card (Section 5, 6, 7)
function renderResultCard(data) {
  const dict = I18N_DICT[currentLanguage];
  const status = data.mapping_status;
  const score = data.confidence_score;
  const pct = Math.round(score * 1000) / 10;
  const suggested = data.suggested_term;

  const statusBadge = document.getElementById('res-status-badge');
  const confBar = document.getElementById('res-confidence-bar');

  if (status === 'POSSIBLE_MATCH_FOUND') {
    statusBadge.className = 'status-pill-green';
    statusBadge.innerHTML = `<i class="bi bi-check-circle-fill"></i> ${dict.status_match_found}`;
    confBar.className = 'confidence-bar green';
  } else if (status === 'REQUIRES_EXPERT_REVIEW') {
    statusBadge.className = 'status-pill-orange';
    statusBadge.innerHTML = `<i class="bi bi-exclamation-triangle-fill"></i> ${dict.status_review_required}`;
    confBar.className = 'confidence-bar orange';
  } else {
    statusBadge.className = 'status-pill-red';
    statusBadge.innerHTML = `<i class="bi bi-x-circle-fill"></i> ${dict.status_no_match}`;
    confBar.className = 'confidence-bar red';
  }

  document.getElementById('res-original-term').textContent = data.original_term;

  const termNameElem = document.getElementById('res-suggested-term');
  const codesElem = document.getElementById('res-codes-container');
  const catElem = document.getElementById('res-category');

  if (suggested && status !== 'NO_SUITABLE_MATCH') {
    let displayName = suggested.term;
    if (currentLanguage === 'hi' && suggested.term_hi) {
      displayName = `${suggested.term_hi} (${suggested.term})`;
    } else if (currentLanguage === 'mr' && suggested.term_mr) {
      displayName = `${suggested.term_mr} (${suggested.term})`;
    }
    termNameElem.textContent = displayName;

    let codeHtml = '';
    if (suggested.namaste_code) {
      codeHtml += `<span class="code-chip code-chip-namaste"><i class="bi bi-bookmark-fill"></i> NAMASTE: ${escapeHtml(suggested.namaste_code)}</span> `;
    }
    if (suggested.icd11_tm2_code) {
      codeHtml += `<span class="code-chip code-chip-icd11"><i class="bi bi-diagram-3-fill"></i> ICD-11 TM2: ${escapeHtml(suggested.icd11_tm2_code)}</span> `;
    }
    if (suggested.icd11_biomed_code) {
      codeHtml += `<span class="code-chip code-chip-biomed"><i class="bi bi-hospital-fill"></i> ICD-11 Biomed: ${escapeHtml(suggested.icd11_biomed_code)}</span> `;
    }
    codesElem.innerHTML = codeHtml || `<span class="badge bg-secondary">Verified AYUSH Concept</span>`;

    catElem.textContent = (currentLanguage === 'hi' && suggested.category_hi) ? suggested.category_hi :
                          ((currentLanguage === 'mr' && suggested.category_mr) ? suggested.category_mr : suggested.category);
  } else {
    termNameElem.innerHTML = `<span class="text-danger fst-italic">${dict.status_no_match}</span>`;
    codesElem.innerHTML = `<span class="badge bg-secondary">Unassigned / No Candidate</span>`;
    catElem.textContent = 'N/A';
  }

  document.getElementById('res-confidence-pct').textContent = `${localizeDigits(pct)}%`;
  confBar.style.width = `${pct}%`;

  const catBadge = document.getElementById('res-confidence-category');
  if (score >= 0.85) {
    catBadge.className = 'badge bg-success fs-6';
    catBadge.textContent = currentLanguage === 'hi' ? 'उच्च समानता' : (currentLanguage === 'mr' ? 'उच्च साम्य' : 'High Similarity');
  } else if (score >= 0.50) {
    catBadge.className = 'badge bg-warning text-dark fs-6';
    catBadge.textContent = currentLanguage === 'hi' ? 'मध्यम समानता' : (currentLanguage === 'mr' ? 'मध्यम साम्य' : 'Moderate Similarity');
  } else {
    catBadge.className = 'badge bg-danger fs-6';
    catBadge.textContent = currentLanguage === 'hi' ? 'कम समानता' : (currentLanguage === 'mr' ? 'कमी साम्य' : 'Low Similarity');
  }

  const explTextElem = document.getElementById('res-explanation-text');
  let simpleExpl = data.simple_explanation_en;
  if (currentLanguage === 'hi' && data.simple_explanation_hi) {
    simpleExpl = data.simple_explanation_hi;
  } else if (currentLanguage === 'mr' && data.simple_explanation_mr) {
    simpleExpl = data.simple_explanation_mr;
  }
  explTextElem.textContent = simpleExpl || data.matching_explanation || dict.instruction_text;

  document.getElementById('res-confidence-note').textContent = dict.confidence_note;
  document.getElementById('res-matching-method').textContent = data.matching_method;
}

// Render Expert Review in Percentages Metric Card (Section 5)
function renderExpertReviewMetric(data) {
  const revPct = data.expert_review_percentage || (data.expert_review_pct !== undefined ? `${data.expert_review_pct}%` : '0.0%');
  const rawVal = (data.expert_review_pct !== undefined) ? data.expert_review_pct : (parseFloat(revPct) || 0);

  document.getElementById('expert-review-pct-val').textContent = revPct;
  document.getElementById('expert-review-pct-bar-label').textContent = revPct;

  const bar = document.getElementById('expert-review-bar');
  bar.style.width = `${rawVal}%`;

  const levelBadge = document.getElementById('review-level-badge');
  const levelText = document.getElementById('expert-review-level-text');
  const guidanceText = document.getElementById('expert-review-guidance');

  if (rawVal >= 70) {
    bar.className = 'confidence-bar orange';
    levelBadge.className = 'badge bg-warning text-dark';
    levelBadge.textContent = currentLanguage === 'hi' ? 'उच्च समीक्षा आवश्यकता' :
                             (currentLanguage === 'mr' ? 'उच्च पुनरावलोकन आवश्यकता' : 'Review Recommended');
    levelText.textContent = currentLanguage === 'hi' ? 'चिकित्सक द्वारा सत्यापन की दृढ़ अनुशंसा की जाती है' :
                            (currentLanguage === 'mr' ? 'वैद्यकीय तज्ज्ञांकडून खात्री करून घेण्याची शिफारस केली जाते' : 'Clinical validation recommended');
    guidanceText.textContent = currentLanguage === 'hi' ? 'संभावित नैदानिक अस्पष्टता के कारण मानव विशेषज्ञ समीक्षा आवश्यकता उच्च है।' :
                               (currentLanguage === 'mr' ? 'संभाव्य नैदानिक संदिग्धतेमुळे तज्ज्ञ पुनरावलोकनाचे प्रमाण जास्त आहे.' : 'Algorithmic indicators suggest potential diagnostic ambiguity. Clinical review recommended.');
  } else {
    bar.className = 'confidence-bar green';
    levelBadge.className = 'badge bg-success';
    levelBadge.textContent = currentLanguage === 'hi' ? 'न्यूनतम समीक्षा आवश्यकता' :
                             (currentLanguage === 'mr' ? 'किमान पुनरावलोकन आवश्यकता' : 'Low Review Need');
    levelText.textContent = currentLanguage === 'hi' ? 'उच्च एआई विश्वसनीयता' :
                            (currentLanguage === 'mr' ? 'उच्च एआय विश्वासार्हता' : 'High AI Confidence');
    guidanceText.textContent = currentLanguage === 'hi' ? 'यह शब्द आयुष NAMASTE और ICD-11 TM2 मानक से अत्यधिक मेल खाता है। न्यूनतम समीक्षा आवश्यकता।' :
                               (currentLanguage === 'mr' ? 'ही संज्ञा आयुष NAMASTE आणि ICD-11 TM2 मानकांशी जुळते. किमान पुनरावलोकन आवश्यक.' : 'High lexical and semantic concordance with standardized terminology. Minimal review needed.');
  }
}

// Render Final Result Card (Section 6)
function renderFinalResultCard(data) {
  const dict = I18N_DICT[currentLanguage];
  document.getElementById('final-original-term').textContent = data.original_term;
  
  const suggested = data.suggested_term;
  let termDisplay = 'N/A';
  if (suggested && data.mapping_status !== 'NO_SUITABLE_MATCH') {
    termDisplay = (currentLanguage === 'hi' && suggested.term_hi) ? suggested.term_hi :
                  ((currentLanguage === 'mr' && suggested.term_mr) ? suggested.term_mr : suggested.term);
  }
  document.getElementById('final-suggested-term').textContent = termDisplay;

  let codeStr = 'N/A';
  if (suggested) {
    codeStr = `${suggested.namaste_code || ''} | ${suggested.icd11_tm2_code || ''}`.trim(' |');
  }
  document.getElementById('final-codes').textContent = codeStr;

  document.getElementById('final-confidence').textContent = `${localizeDigits(data.confidence_score * 100)}%`;

  let finalExpl = data.simple_explanation_en;
  if (currentLanguage === 'hi' && data.simple_explanation_hi) finalExpl = data.simple_explanation_hi;
  if (currentLanguage === 'mr' && data.simple_explanation_mr) finalExpl = data.simple_explanation_mr;
  document.getElementById('final-explanation').textContent = finalExpl || data.matching_explanation;

  const mapStatusElem = document.getElementById('final-mapping-status');
  if (data.mapping_status === 'POSSIBLE_MATCH_FOUND') {
    mapStatusElem.innerHTML = `<span class="badge bg-success fs-6">${dict.status_match_found}</span>`;
  } else if (data.mapping_status === 'REQUIRES_EXPERT_REVIEW') {
    mapStatusElem.innerHTML = `<span class="badge bg-warning text-dark fs-6">${dict.status_review_required}</span>`;
  } else {
    mapStatusElem.innerHTML = `<span class="badge bg-danger fs-6">${dict.status_no_match}</span>`;
  }

  // Expert Review purely in Percentages (No Approved, No None)
  const revPct = data.expert_review_percentage || (data.expert_review_pct !== undefined ? `${data.expert_review_pct}%` : '0.0%');
  const rawVal = (data.expert_review_pct !== undefined) ? data.expert_review_pct : (parseFloat(revPct) || 0);

  const revStatusElem = document.getElementById('final-review-status');
  if (rawVal >= 70) {
    revStatusElem.innerHTML = `<span class="badge bg-warning text-dark fs-6"><i class="bi bi-shield-exclamation me-1"></i> ${revPct} (Review Recommended)</span>`;
  } else {
    revStatusElem.innerHTML = `<span class="badge bg-success fs-6"><i class="bi bi-shield-check me-1"></i> ${revPct} (High AI Confidence)</span>`;
  }

  document.getElementById('btn-export-json').onclick = () => {
    window.location.href = `/api/export/json/${data.id}`;
  };

  document.getElementById('btn-export-csv').onclick = () => {
    window.location.href = `/api/export/csv/${data.id}`;
  };
}

// Load and Render Recent Mappings Audit Trail Table
async function loadAuditHistory() {
  const tbody = document.getElementById('audit-history-tbody');
  if (!tbody) return;

  try {
    const res = await fetch('/api/mapping/history?page=1&per_page=8');
    const json = await res.json();
    if (!res.ok || json.status !== 'success') return;

    const records = json.data || [];
    const dict = I18N_DICT[currentLanguage];

    if (records.length === 0) {
      tbody.innerHTML = `<tr><td colspan="8" class="text-center text-muted py-3">No mapping records saved yet.</td></tr>`;
      return;
    }

    tbody.innerHTML = records.map(r => {
      const suggested = r.suggested_term;
      let termDisplay = 'N/A';
      if (suggested) {
        termDisplay = (currentLanguage === 'hi' && suggested.term_hi) ? suggested.term_hi :
                      ((currentLanguage === 'mr' && suggested.term_mr) ? suggested.term_mr : suggested.term);
      }

      let codeDisplay = '-';
      if (suggested) {
        codeDisplay = `<span class="small font-monospace">${escapeHtml(suggested.namaste_code || '')}</span>`;
      }

      let statusBadge = '';
      if (r.mapping_status === 'POSSIBLE_MATCH_FOUND') {
        statusBadge = `<span class="badge bg-success-subtle text-success border border-success-subtle">${dict.status_match_found}</span>`;
      } else if (r.mapping_status === 'REQUIRES_EXPERT_REVIEW') {
        statusBadge = `<span class="badge bg-warning-subtle text-warning-emphasis border border-warning-subtle">${dict.status_review_required}</span>`;
      } else {
        statusBadge = `<span class="badge bg-danger-subtle text-danger border border-danger-subtle">${dict.status_no_match}</span>`;
      }

      // Expert Review purely in Percentages (No Approved, No None)
      const revPct = r.expert_review_percentage || (r.expert_review_pct !== undefined ? `${r.expert_review_pct}%` : '0.0%');
      const raw = (r.expert_review_pct !== undefined) ? r.expert_review_pct : (parseFloat(revPct) || 0);

      let revBadge = `<span class="badge bg-success-subtle text-success border border-success-subtle">${revPct}</span>`;
      if (raw >= 70) {
        revBadge = `<span class="badge bg-warning-subtle text-warning-emphasis border border-warning-subtle">${revPct}</span>`;
      }

      return `
        <tr>
          <td class="fw-bold text-secondary">#${r.id}</td>
          <td>
            <div class="fw-bold text-dark">${escapeHtml(r.original_term)}</div>
            <span class="badge bg-light text-secondary border" style="font-size: 0.7rem;">${r.language.toUpperCase()}</span>
          </td>
          <td class="fw-semibold text-primary">${escapeHtml(termDisplay)}</td>
          <td>${codeDisplay}</td>
          <td><span class="fw-bold">${r.confidence_percentage}</span></td>
          <td>${statusBadge}</td>
          <td>${revBadge}</td>
          <td>
            <div class="d-flex gap-1">
              <a href="/api/export/json/${r.id}" class="btn btn-sm btn-outline-secondary py-0 px-1" title="Download JSON">
                <i class="bi bi-filetype-json"></i>
              </a>
              <a href="/api/export/csv/${r.id}" class="btn btn-sm btn-outline-secondary py-0 px-1" title="Download CSV">
                <i class="bi bi-filetype-csv"></i>
              </a>
            </div>
          </td>
        </tr>
      `;
    }).join('');

  } catch (err) {
    console.error('Failed to load audit history:', err);
  }
}

// Toast notification helper
function showToast(message, type = 'info') {
  const container = document.getElementById('toast-container');
  if (!container) return;

  const bg = type === 'success' ? 'bg-success text-white' : (type === 'danger' ? 'bg-danger text-white' : (type === 'warning' ? 'bg-warning text-dark' : 'bg-primary text-white'));
  const toastId = 'toast-' + Date.now();
  const html = `
    <div id="${toastId}" class="toast align-items-center ${bg} border-0 show shadow" role="alert" aria-live="assertive" aria-atomic="true">
      <div class="d-flex">
        <div class="toast-body small fw-semibold">
          ${escapeHtml(message)}
        </div>
        <button type="button" class="btn-close btn-close-white me-2 m-auto" data-bs-dismiss="toast" aria-label="Close" onclick="document.getElementById('${toastId}').remove()"></button>
      </div>
    </div>
  `;
  container.insertAdjacentHTML('beforeend', html);
  setTimeout(() => {
    const el = document.getElementById(toastId);
    if (el) el.remove();
  }, 4000);
}

function escapeHtml(str) {
  if (!str) return '';
  return String(str)
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
    .replace(/'/g, '&#039;');
}
