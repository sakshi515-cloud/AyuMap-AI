"""
Demonstration Terminology Dataset & Database Seeder for NAMASTE & ICD-11 TM2
=============================================================================
Academic and Software Research Demonstration Dataset for Indian EMR Systems.
Harmonizes AYUSH NAMASTE portal terminologies with WHO ICD-11 Traditional
Medicine Module 2 (TM2) and dual biomedical codes.
Clearly labelled as sample demonstration data for research purposes.
"""
from datetime import datetime, timedelta
import json
from database.models import TerminologyRecord, MappingRecord, ExpertReview
from database.db import Session

NAMASTE_ICD11_DATASET = [
    # 1. Madhumeha / Prameha (Diabetes Mellitus)
    {
        "term": "Madhumeha (Diabetes Mellitus / Prameha)",
        "term_hi": "मधुमेह (प्रमेह / शुगर)",
        "term_mr": "मधुमेह (साखरेचा आजार / डायबेटिस)",
        "namaste_code": "NAM-AYU-0104",
        "icd11_tm2_code": "TM2-DD50",
        "icd11_biomed_code": "5A11",
        "category": "Metabolic and Endocrine Disorders",
        "category_hi": "मेटाबॉलिक विकार",
        "category_mr": "चयापचय व ग्रंथी विकार",
        "system": "NAMASTE AYUSH & WHO ICD-11 TM2",
        "language": "en",
        "description": "Chronic metabolic disorder characterized by turbid, sweet urine (Prameha/Madhumeha), impaired Dhatvagni, persistent hyperglycemia, polyuria, and fatigue.",
        "description_hi": "बार-बार पेशाब आना, अत्यधिक प्यास लगना और रक्त में शर्करा का स्तर बढ़ जाने वाला चिरकालिक रोग।",
        "description_mr": "वारंवार लघवी होणे, खूप तहान लागणे आणि रक्तातील साखरेचे प्रमाण वाढणारा दीर्घकालीन आजार.",
        "synonyms": "madhumeha; diabetes; sugar; high blood sugar; type 2 diabetes; t2dm; prameha; madhumeh; sakhar rog; sakhar bimari; diabetic disorder; hyperglycemia; blood sugar"
    },
    # 2. Jvara (Fever / Pyrexia)
    {
        "term": "Jvara (Pyrexia / Fever Disorder)",
        "term_hi": "ज्वर (बुखार / ताप)",
        "term_mr": "ज्वर (ताप / अंग गरम होणे)",
        "namaste_code": "NAM-AYU-0012",
        "icd11_tm2_code": "TM2-AA10",
        "icd11_biomed_code": "MG45",
        "category": "General Disorders and Fevers",
        "category_hi": "सामान्य रोग व ज्वर",
        "category_mr": "सामान्य विकार व ताप",
        "system": "NAMASTE AYUSH & WHO ICD-11 TM2",
        "language": "en",
        "description": "Systemic thermoregulatory disturbance resulting from Swedavaha Srotas obstruction, characterized by elevated body temperature, body ache, loss of appetite, and thirst.",
        "description_hi": "शरीर का तापमान सामान्य से अधिक बढ़ना, बदन दर्द, ठंड लगना और भूख न लगना।",
        "description_mr": "अंगात उष्णता वाढणे, कणकण, थंडी वाजणे, डोकेदुखी आणि भूक मंदावणे.",
        "synonyms": "jvara; fever; pyrexia; bukhar; taap; hyperthermia; high temperature; jwar; febrile illness; elevated temp; ang garam"
    },
    # 3. Amavata (Rheumatoid Arthritis / Inflammatory Joint Disorder)
    {
        "term": "Amavata (Rheumatoid Arthritis / Joint Inflammation)",
        "term_hi": "आमवात (गठिया / जोड़ों में सूजन)",
        "term_mr": "आमवात (संधिवात / सांध्यांची सूज व वेदना)",
        "namaste_code": "NAM-AYU-0245",
        "icd11_tm2_code": "TM2-FA20",
        "icd11_biomed_code": "FA20",
        "category": "Musculoskeletal Disorders",
        "category_hi": "जोड़ों व अस्थियों के विकार",
        "category_mr": "सांधे व हाडांचे विकार",
        "system": "NAMASTE AYUSH & WHO ICD-11 TM2",
        "language": "en",
        "description": "Systemic inflammatory disorder caused by accumulation of toxic Ama with aggravated Vata in Shleshma Sthanas (synovial joints), causing morning stiffness, swelling, and severe pain.",
        "description_hi": "हाथ-पैरों के जोड़ों में तीव्र सूजन, सुबह के समय जकड़न और असहनीय दर्द होना।",
        "description_mr": "सकाळी उठल्यावर सांधे जखडणे, सांध्यांवर सूज येणे आणि तीव्र कळा मारणे.",
        "synonyms": "amavata; rheumatoid arthritis; RA; joint swelling; joint inflammation; inflammatory arthritis; gathiya; sandhivata; amavat; joint stiffness; painful swollen joints"
    },
    # 4. Sandhigata Vata (Osteoarthritis / Degenerative Joint Disease)
    {
        "term": "Sandhigata Vata (Osteoarthritis / Degenerative Joint Disease)",
        "term_hi": "संधिगत वात (ऑस्टियोआर्थराइटिस / जोड़ों का घिसना)",
        "term_mr": "संधिगत वात (सांधेदुखी / सांध्यांची झीज)",
        "namaste_code": "NAM-AYU-0248",
        "icd11_tm2_code": "TM2-FA24",
        "icd11_biomed_code": "FA00",
        "category": "Musculoskeletal Disorders",
        "category_hi": "जोड़ों व अस्थियों के विकार",
        "category_mr": "सांधे व हाडांचे विकार",
        "system": "NAMASTE AYUSH & WHO ICD-11 TM2",
        "language": "en",
        "description": "Wear-and-tear degeneration of articular cartilage and synovial fluid due to vitiated Vata, typically affecting knee and hip joints with crepitus and movement pain.",
        "description_hi": "उम्र के साथ घुटनों या जोड़ों की हड्डियों का घिसना, दर्द होना और चलने में परेशानी होना।",
        "description_mr": "गुडघे किंवा इतर सांध्यांची झीज होऊन चालताना आवाज येणे व तीव्र वेदना होणे.",
        "synonyms": "sandhigata vata; osteoarthritis; knee pain; joint wear and tear; sandhigat vat; sandhe dukhi; joint stiffness; knee OA; degenerative arthritis; ghutne dard; gudghe dukhi"
    },
    # 5. Tamaka Shwasa (Bronchial Asthma / Dyspnea)
    {
        "term": "Tamaka Shwasa (Bronchial Asthma / Dyspnea)",
        "term_hi": "तमक श्वास (दमा / ब्रोंकियल अस्थमा)",
        "term_mr": "तमक श्वास (दम / श्वास लागणे / अस्थमा)",
        "namaste_code": "NAM-AYU-0182",
        "icd11_tm2_code": "TM2-CA20",
        "icd11_biomed_code": "CA23",
        "category": "Respiratory Disorders",
        "category_hi": "श्वसन तंत्र विकार",
        "category_mr": "श्वसन संस्था विकार",
        "system": "NAMASTE AYUSH & WHO ICD-11 TM2",
        "language": "en",
        "description": "Chronic episodic obstruction of Pranavaha Srotas by Kapha provoking Vata, marked by wheezing (Ghurghuraka), nocturnal dyspnea, and orthopnea relieved by sitting upright.",
        "description_hi": "सांस लेने में अत्यधिक कठिनाई, छाती से सीटी जैसी आवाज आना और रात में सांस फूलना।",
        "description_mr": "श्वास घेण्यास त्रास होणे, छातीत घरघर आवाज येणे आणि रात्री दम लागणे.",
        "synonyms": "tamaka shwasa; asthma; bronchial asthma; shortness of breath; wheezing; dama; dam; shwas rog; breathlessness; respiratory distress; chest wheeze; saans lene me takleef"
    },
    # 6. Kasa (Cough Disorder)
    {
        "term": "Kasa (Cough Disorder / Bronchial Irritation)",
        "term_hi": "कास (खांसी / कफ विकार)",
        "term_mr": "कास (खोकला / कफ विकार)",
        "namaste_code": "NAM-AYU-0175",
        "icd11_tm2_code": "TM2-CA12",
        "icd11_biomed_code": "MD30",
        "category": "Respiratory Disorders",
        "category_hi": "श्वसन तंत्र विकार",
        "category_mr": "श्वसन संस्था विकार",
        "system": "NAMASTE AYUSH & WHO ICD-11 TM2",
        "language": "en",
        "description": "Expulsion of vitiated Prana Vayu through the mouth with sound due to airway obstruction, presented either as dry (Shushka) or wet productive (Ardra) cough.",
        "description_hi": "गले में खराश या जलन के साथ लगातार खांसी आना या बलगम निकलना।",
        "description_mr": "घशात खवखव होऊन सतत खोकला येणे किंवा कफ पडणे.",
        "synonyms": "kasa; cough; chronic cough; dry cough; productive cough; khansi; khokla; bronchial cough; kapha cough; chest cough; throat irritation"
    },
    # 7. Amlapitta (Hyperacidity / GERD)
    {
        "term": "Amlapitta (Hyperacidity / Acid Reflux / GERD)",
        "term_hi": "अम्लपित्त (एसिडिटी / सीने में जलन)",
        "term_mr": "अम्लपित्त (पित्त / छातीत जळजळ / ॲसिडिटी)",
        "namaste_code": "NAM-AYU-0310",
        "icd11_tm2_code": "TM2-DA40",
        "icd11_biomed_code": "DA42",
        "category": "Digestive Disorders",
        "category_hi": "पाचन तंत्र विकार",
        "category_mr": "पचन संस्था विकार",
        "system": "NAMASTE AYUSH & WHO ICD-11 TM2",
        "language": "en",
        "description": "Qualitative increase in Vidagdha Pachaka Pitta (acidic property), presenting with sour eructations (Amlodgara), burning sensation in chest and throat (Hritkanthadaha), and nausea.",
        "description_hi": "सीने और गले में तेज जलन, खट्टी डकारें आना, पेट में भारीपन और उल्टी जैसा लगना।",
        "description_mr": "छातीत व घशात जळजळ होणे, आंबट ढेकर येणे आणि मळमळणे.",
        "synonyms": "amlapitta; acidity; acid reflux; gerd; heartburn; chest burn; amlapita; pitta; sour belching; gastric burn; seene me jalan; chhatit jaljal; hyperacidity"
    },
    # 8. Kamala (Jaundice / Hepato-Biliary Disorder)
    {
        "term": "Kamala (Jaundice / Hepato-Biliary Disorder)",
        "term_hi": "कामला (पीलिया / जांडिस)",
        "term_mr": "कामला (कावीळ / डोळे व त्वचा पिवळी होणे)",
        "namaste_code": "NAM-AYU-0325",
        "icd11_tm2_code": "TM2-DB10",
        "icd11_biomed_code": "MD80",
        "category": "Hepatic and Biliary Disorders",
        "category_hi": "यकृत विकार",
        "category_mr": "यकृत विकार",
        "system": "NAMASTE AYUSH & WHO ICD-11 TM2",
        "language": "en",
        "description": "Vitiation of Pitta in Rakta and Mamsa Dhatus leading to yellow discoloration of sclera, skin, and urine (Netra-Mootra Peetatva), loss of appetite, and asthenia.",
        "description_hi": "आँखों, त्वचा और पेशाब का रंग पीला होना, अत्यधिक कमजोरी और भूख न लगना।",
        "description_mr": "डोळे, त्वचा आणि लघवी पिवळी होणे, अंग गळून जाणे व भूक मंदावणे.",
        "synonyms": "kamala; jaundice; yellow eyes; yellow skin; peeliya; kavil; hyperbilirubinemia; icterus; liver infection; hepatitis; peela peshab"
    },
    # 9. Atisara (Diarrhea / Enteritis)
    {
        "term": "Atisara (Diarrhea / Acute Enteritis)",
        "term_hi": "अतिसार (दस्त / लूज मोशन)",
        "term_mr": "अतिसार (जुलाब / पोट बिघडणे)",
        "namaste_code": "NAM-AYU-0338",
        "icd11_tm2_code": "TM2-DB32",
        "icd11_biomed_code": "ME05",
        "category": "Digestive Disorders",
        "category_hi": "पाचन तंत्र विकार",
        "category_mr": "पचन संस्था विकार",
        "system": "NAMASTE AYUSH & WHO ICD-11 TM2",
        "language": "en",
        "description": "Excessive watery bowel evacuation caused by vitiated Agni and liquefaction of Purisha, characterized by abdominal cramping and fluid loss.",
        "description_hi": "बार-बार पानी जैसे पतले दस्त होना, पेट में मरोड़ और शरीर में पानी की कमी।",
        "description_mr": "वारंवार पातळ जुलाब होणे, पोटात मुरडा येणे आणि अशक्तपणा जाणवणे.",
        "synonyms": "atisara; diarrhea; loose motions; watery stool; dast; julab; dysentery; acute enteritis; bowel purge; loose stools; pet kharab"
    },
    # 10. Grahani (Malabsorption Syndrome / IBS)
    {
        "term": "Grahani (Malabsorption Syndrome / Irritable Bowel Syndrome)",
        "term_hi": "ग्रहणी (पाचन दुर्बलता / संग्रहणी / आईबीएस)",
        "term_mr": "ग्रहणी (अपचन विकार / आतड्यांची शिथिलता / संग्रहणी)",
        "namaste_code": "NAM-AYU-0342",
        "icd11_tm2_code": "TM2-DB45",
        "icd11_biomed_code": "DD91",
        "category": "Digestive Disorders",
        "category_hi": "पाचन तंत्र विकार",
        "category_mr": "पचन संस्था विकार",
        "system": "NAMASTE AYUSH & WHO ICD-11 TM2",
        "language": "en",
        "description": "Dysfunction of Grahani (small intestine assimilation site) due to Agnimandya, alternating between episodes of loose stools and constipation with undigested food in stool.",
        "description_hi": "कभी दस्त और कभी कब्ज होना, खाना ठीक से न पचना और पेट में भारीपन रहना।",
        "description_mr": "कधी पातळ शौचास तर कधी बद्धकोष्ठता, अन्न न पचणे आणि पोटात सतत अस्वस्थता.",
        "synonyms": "grahani; ibs; irritable bowel syndrome; malabsorption; sangrahani; chronic indigestion; weak digestion; spastic colon; irregular digestion; digestion problem"
    },
    # 11. Arsha (Hemorrhoids / Piles)
    {
        "term": "Arsha (Hemorrhoids / Anorectal Vascular Swelling)",
        "term_hi": "अर्श (बवासीर / पाइल्स)",
        "term_mr": "अर्श (मूळव्याध / पाइल्स)",
        "namaste_code": "NAM-AYU-0360",
        "icd11_tm2_code": "TM2-DB70",
        "icd11_biomed_code": "DB60",
        "category": "Anorectal Disorders",
        "category_hi": "गुदा विकार",
        "category_mr": "गुदद्वार विकार",
        "system": "NAMASTE AYUSH & WHO ICD-11 TM2",
        "language": "en",
        "description": "Fleshy projections (Mamsankura) formed in Gudavali due to chronic constipation and vitiated Doshas, presenting with rectal pain, swelling, and bleeding during defecation.",
        "description_hi": "शौच के समय गुदा में तेज दर्द, मस्से निकलना या खून बहना।",
        "description_mr": "शौचाच्या जागी कोंब येणे, वेदना होणे किंवा रक्त पडणे.",
        "synonyms": "arsha; piles; hemorrhoids; anal bleeding; bawasir; mulvyadh; rectal swelling; vascular anal cushions; anal pain; piles mass"
    },
    # 12. Hridroga (Ischemic Heart Disease / Cardiac Angina)
    {
        "term": "Hridroga (Ischemic Heart Disease / Cardiac Angina)",
        "term_hi": "हृद्रोग (हार्ट की बीमारी / सीने में दर्द)",
        "term_mr": "हृद्रोग (हृदयविकार / छातीत दुखणे किंवा धडधड)",
        "namaste_code": "NAM-AYU-0150",
        "icd11_tm2_code": "TM2-BA10",
        "icd11_biomed_code": "BA80",
        "category": "Cardiovascular Disorders",
        "category_hi": "हृदय रोग",
        "category_mr": "हृदय व रक्तवाहिन्या विकार",
        "system": "NAMASTE AYUSH & WHO ICD-11 TM2",
        "language": "en",
        "description": "Affliction of the heart (Hridaya) and Rasavaha Srotas by vitiated Doshas, manifesting as precordial chest pain, squeezing tightness, palpitations, and dyspnea on exertion.",
        "description_hi": "सीने के बाईं ओर दबाव, तेज दर्द, घबराहट और सांस फूलना।",
        "description_mr": "छातीत डाव्या बाजूला तीव्र वेदना, धडधड होणे, घाम येणे आणि दम भरणे.",
        "synonyms": "hridroga; heart disease; cardiac pain; chest tightness; angina; coronary disease; heart attack; dil ki bimari; hruday rog; precordial pain; ischemic chest pain"
    },
    # 13. Uchha Raktachapa (Essential Hypertension / High Blood Pressure)
    {
        "term": "Uchha Raktachapa (Essential Hypertension / High Blood Pressure)",
        "term_hi": "उच्च रक्तचाप (हाई ब्लड प्रेशर / बीपी)",
        "term_mr": "उच्च रक्तदाब (हाय ब्लड प्रेशर / जास्त बीपी)",
        "namaste_code": "NAM-AYU-0155",
        "icd11_tm2_code": "TM2-BA22",
        "icd11_biomed_code": "BA00",
        "category": "Cardiovascular Disorders",
        "category_hi": "हृदय रोग",
        "category_mr": "हृदय व रक्तवाहिन्या विकार",
        "system": "NAMASTE AYUSH & WHO ICD-11 TM2",
        "language": "en",
        "description": "Elevated arterial blood pressure caused by vitiation of Vyana Vayu, Pitta, and Rakta Dhatu, resulting in headaches, dizziness, palpitations, and epistaxis.",
        "description_hi": "रक्तचाप (BP) का लगातार सामान्य से अधिक रहना, सिर भारी रहना और चक्कर आना।",
        "description_mr": "रक्तदाब वाढल्याने डोके जड होणे, चक्कर येणे आणि अस्वस्थ वाटणे.",
        "synonyms": "uchha raktachapa; hypertension; high bp; high blood pressure; raktadab; elevated blood pressure; htn; high pressure; bp vadhlaya; high tension"
    },
    # 14. Sheetapitta (Urticaria / Allergic Wheals)
    {
        "term": "Sheetapitta (Urticaria / Allergic Cutaneous Wheals)",
        "term_hi": "शीतपित्त (पित्ती उछलना / अर्टिकेरिया / चकत्ते)",
        "term_mr": "शीतपित्त (पित्त अंगावर उठणे / त्वचेवर लाल पुरळ)",
        "namaste_code": "NAM-AYU-0420",
        "icd11_tm2_code": "TM2-EA15",
        "icd11_biomed_code": "EB00",
        "category": "Dermatological Disorders",
        "category_hi": "त्वचा विकार",
        "category_mr": "त्वचारोग",
        "system": "NAMASTE AYUSH & WHO ICD-11 TM2",
        "language": "en",
        "description": "Allergic dermatological condition triggered by cold exposure provoking Vata and Kapha along with Pitta, characterized by itchy red circular elevated skin wheals (Mandala).",
        "description_hi": "त्वचा पर लाल रंग के उभरे हुए चकत्ते निकलना, तेज खुजली और जलन होना।",
        "description_mr": "अंगावर लाल गांध्या उठणे, तीव्र खाज सुटणे व आग होणे.",
        "synonyms": "sheetapitta; urticaria; hives; skin allergy; pitti; itching wheals; allergic rash; skin rashes; sheetpitta; cutaneous red spots; khaj; gandhya uthne"
    },
    # 15. Anidra (Insomnia / Sleep Deprivation Disorder)
    {
        "term": "Anidra (Insomnia / Sleep Disturbance)",
        "term_hi": "अनिद्रा (नींद न आना / अनिद्रा रोग)",
        "term_mr": "अनिद्रा (झोप न येणे / निद्रानाश)",
        "namaste_code": "NAM-AYU-0512",
        "icd11_tm2_code": "TM2-FB12",
        "icd11_biomed_code": "7A00",
        "category": "Neurological and Mental Health",
        "category_hi": "मानसिक व मज्जासंस्था विकार",
        "category_mr": "मानसिक व मज्जारोग",
        "system": "NAMASTE AYUSH & WHO ICD-11 TM2",
        "language": "en",
        "description": "Depletion of Tarpaka Kapha and aggravation of Vata and Manasika Rajas, resulting in inability to initiate or maintain restorative sleep, lethargy, and mental fatigue.",
        "description_hi": "रात में समय पर नींद न आना, बार-बार नींद खुलना और दिनभर सुस्ती रहना।",
        "description_mr": "रात्री शांत झोप न लागणे, वारंवार जाग येणे आणि थकवा जाणवणे.",
        "synonyms": "anidra; insomnia; sleeplessness; lack of sleep; neend na aana; zop na yene; sleep disturbance; nidranash; poor sleep; sleepless nights; bekhwabi"
    },
    # 16. Shirashula (Tension Headache / Cephalea)
    {
        "term": "Shirashula (Tension Headache / Cephalea)",
        "term_hi": "शिरःशूल (सिरदर्द / आधासीसी)",
        "term_mr": "शिरःशूल (डोकेदुखी / डोके जड होणे)",
        "namaste_code": "NAM-AYU-0520",
        "icd11_tm2_code": "TM2-FB30",
        "icd11_biomed_code": "8A80",
        "category": "Neurological and Mental Health",
        "category_hi": "मानसिक व मज्जासंस्था विकार",
        "category_mr": "मानसिक व मज्जारोग",
        "system": "NAMASTE AYUSH & WHO ICD-11 TM2",
        "language": "en",
        "description": "Pain, tightness, or pressure localized in cranial region due to vitiated Vata and Pitta doshas affecting Uttamanga (head), triggered by stress or postural strain.",
        "description_hi": "सिर में भारीपन, लगातार दर्द होना या दोनों कनपटियों में दबाव महसूस होना।",
        "description_mr": "डोके प्रचंड दुखणे, डोक्यावर जडपणा जाणवणे किंवा कपाळ दुखणे.",
        "synonyms": "shirashula; headache; head pain; cephalea; sirdard; dokedukhi; cranial tension; migraine; head ache; sir dard; doke dukhणे"
    },
    # 17. Vibandha (Constipation / Bowel Obstipation)
    {
        "term": "Vibandha (Constipation / Impaired Bowel Evacuation)",
        "term_hi": "विबंध (कब्ज / पेट साफ न होना)",
        "term_mr": "विबंध (बद्धकोष्ठता / संडास साफ न होणे)",
        "namaste_code": "NAM-AYU-0375",
        "icd11_tm2_code": "TM2-DB62",
        "icd11_biomed_code": "ME05.1",
        "category": "Digestive Disorders",
        "category_hi": "पाचन तंत्र विकार",
        "category_mr": "पचन संस्था विकार",
        "system": "NAMASTE AYUSH & WHO ICD-11 TM2",
        "language": "en",
        "description": "Impaired expulsion of fecal matter caused by Apana Vayu dysfunction and dry Rooksha Purisha, resulting in hard stools, straining, and bloating.",
        "description_hi": "शौच समय पर साफ न होना, पेट में भारीपन रहना और मल का कड़ा होना।",
        "description_mr": "शौचास कडक होणे, पोट पूर्णपणे साफ न होणे आणि गॅस होणे.",
        "synonyms": "vibandha; constipation; bowel hardness; kabz; baddhakoshthata; irregular bowel; dry stool; hard motions; pet saaf na hona; pot saaf na hone"
    },
    # 18. Pakshaghata (Hemiplegia / Cerebrovascular Stroke)
    {
        "term": "Pakshaghata (Hemiplegia / Ischemic Stroke)",
        "term_hi": "पक्षाघात (लकवा / फालिज / स्ट्रोक)",
        "term_mr": "पक्षाघात (अर्धांगवायू / पक्षाघात / लकवा)",
        "namaste_code": "NAM-AYU-0535",
        "icd11_tm2_code": "TM2-FB42",
        "icd11_biomed_code": "8B00",
        "category": "Neurological and Mental Health",
        "category_hi": "मानसिक व मज्जासंस्था विकार",
        "category_mr": "मानसिक व मज्जारोग",
        "system": "NAMASTE AYUSH & WHO ICD-11 TM2",
        "language": "en",
        "description": "Severe Vata disorder causing paralysis and loss of sensory-motor function of one half of the body (Paksha), corresponding to ischemic stroke with dysarthria and facial asymmetry.",
        "description_hi": "शरीर के एक तरफ के हाथ-पैर का काम करना बंद हो जाना, मुंह टेढ़ा होना और बोलने में परेशानी।",
        "description_mr": "एका बाजूचे हात-पाय लुळे पडणे, तोंड वाकडे होणे आणि बोलता न येणे.",
        "synonyms": "pakshaghata; stroke; paralysis; hemiplegia; lakwa; ardhangvayu; pakshaghat; facial droop; brain stroke; falij; body weakness"
    },
    # 19. Agnimandya (Dyspepsia / Loss of Digestive Appetite)
    {
        "term": "Agnimandya (Dyspepsia / Sluggish Digestion)",
        "term_hi": "अग्निमांद्य (अपचन / भूख न लगना)",
        "term_mr": "अग्निमांद्य (अपचन / भूक मंदावणे)",
        "namaste_code": "NAM-AYU-0305",
        "icd11_tm2_code": "TM2-DA15",
        "icd11_biomed_code": "MD90",
        "category": "Digestive Disorders",
        "category_hi": "पाचन तंत्र विकार",
        "category_mr": "पचन संस्था विकार",
        "system": "NAMASTE AYUSH & WHO ICD-11 TM2",
        "language": "en",
        "description": "Weakness of Jatharagni leading to inability to digest ingested food in normal time, causing heaviness in stomach, nausea, tastelessness, and abdominal fullness.",
        "description_hi": "भूख बिल्कुल न लगना, भोजन के बाद पेट भारी रहना और अपचन होना।",
        "description_mr": "भूक न लागणे, अन्न नीट न पचणे आणि पोट भरल्यासारखे वाटणे.",
        "synonyms": "agnimandya; indigestion; loss of appetite; weak digestion; apachan; bhuk na lagna; sluggish digestion; dyspepsia; manda agni; mandagni"
    },
    # 20. Mutrakrichhra (Dysuria / Painful Urination)
    {
        "term": "Mutrakrichhra (Dysuria / Urinary Tract Discomfort)",
        "term_hi": "मूत्रकृच्छ्र (पेशाब में जलन / यूटीआई)",
        "term_mr": "मूत्रकृच्छ्र (लघवी करताना जळजळ / आग)",
        "namaste_code": "NAM-AYU-0460",
        "icd11_tm2_code": "TM2-GA10",
        "icd11_biomed_code": "MF50",
        "category": "Renal and Urinary Disorders",
        "category_hi": "मूत्र तंत्र विकार",
        "category_mr": "मूत्र संस्था विकार",
        "system": "NAMASTE AYUSH & WHO ICD-11 TM2",
        "language": "en",
        "description": "Difficulty, burning sensation, and pain during micturition due to Pitta-Vata vitiation in Mutravaha Srotas, corresponding to acute cystitis or urethritis.",
        "description_hi": "पेशाब करते समय तेज जलन, दर्द होना और रुक-रुक कर पेशाब आना।",
        "description_mr": "लघवी करताना तीव्र आग होणे, दुखणे आणि वारंवार जावे लागणे.",
        "synonyms": "mutrakrichhra; dysuria; painful urination; burning urine; uti; mutrakricchra; peshab me jalan; laghavi jalan; urinary burning; urine infection; peshab ruk ruk kar aana"
    },
    # 21. Vatarakta (Gout / Hyperuricemia)
    {
        "term": "Vatarakta (Gout / Hyperuricemia Arthritis)",
        "term_hi": "वातरक्त (गाउट / यूरिक एसिड जोड़ों में बढ़ना)",
        "term_mr": "वातरक्त (गाउट / पायाच्या अंगठ्यात सूज व वेदना)",
        "namaste_code": "NAM-AYU-0252",
        "icd11_tm2_code": "TM2-FA30",
        "icd11_biomed_code": "FA25",
        "category": "Musculoskeletal Disorders",
        "category_hi": "जोड़ों व अस्थियों के विकार",
        "category_mr": "सांधे व हाडांचे विकार",
        "system": "NAMASTE AYUSH & WHO ICD-11 TM2",
        "language": "en",
        "description": "Joint disease caused by morbid association of Vata dosha and vitiated Rakta Dhatu, characteristically affecting the great toe (Angushtha) with intense burning, throbbing pain, and redness.",
        "description_hi": "पैर के अंगूठे या छोटे जोड़ों में अचानक तेज दर्द, लालिमा और सूजन आना।",
        "description_mr": "पायाच्या अंगठ्यात अचानक लाल सूज येऊन तीव्र ठसठसणे.",
        "synonyms": "vatarakta; gout; uric acid; podagra; toe pain; vatarakt; big toe swelling; burning joint pain; gouty arthritis; uric acid badhna"
    },
    # 22. Sthaulya (Obesity / Adiposity Disorder)
    {
        "term": "Sthaulya (Obesity / Medoroga)",
        "term_hi": "स्थौल्य (मोटापा / मेदोरोग)",
        "term_mr": "स्थौल्य (लठ्ठपणा / मेदवृद्धी)",
        "namaste_code": "NAM-AYU-0110",
        "icd11_tm2_code": "TM2-DD60",
        "icd11_biomed_code": "5B81",
        "category": "Metabolic and Endocrine Disorders",
        "category_hi": "मेटाबॉलिक विकार",
        "category_mr": "चयापचय व ग्रंथी विकार",
        "system": "NAMASTE AYUSH & WHO ICD-11 TM2",
        "language": "en",
        "description": "Excessive accumulation of Meda Dhatu (adipose tissue) in abdominal, hip, and breast regions causing exertional dyspnea, excessive sweating, and lethargy.",
        "description_hi": "शरीर में अत्यधिक चर्बी और वजन बढ़ना, थोड़ा चलने पर सांस फूलना और थकान होना।",
        "description_mr": "शरीरावर प्रमाणाबाहेर चरबी वाढणे, वजन जास्त होणे आणि थोडे काम केल्यावर धाप लागणे.",
        "synonyms": "sthaulya; obesity; overweight; fatness; motapa; lathhapana; medoroga; excess weight; adiposity; belly fat; vajan vadhणे"
    },
    # 23. Pandu Roga (Anemia / Iron Deficiency)
    {
        "term": "Pandu Roga (Anemia / Pale Complexion Disorder)",
        "term_hi": "पाण्डु रोग (एनीमिया / खून की कमी)",
        "term_mr": "पांढुरोग (रक्ताल्पता / रक्ताची कमतरता / ॲनिमिया)",
        "namaste_code": "NAM-AYU-0160",
        "icd11_tm2_code": "TM2-BA50",
        "icd11_biomed_code": "3A74",
        "category": "Hematological Disorders",
        "category_hi": "रक्त विकार",
        "category_mr": "रक्त विकार",
        "system": "NAMASTE AYUSH & WHO ICD-11 TM2",
        "language": "en",
        "description": "Deficiency in Rakta Dhatu and Ojas presenting as pallor of conjunctiva and fingernails, exertional fatigue, dizziness, and low hemoglobin levels.",
        "description_hi": "शरीर में खून की कमी होना, चेहरे और नाखूनों का पीला या सफेद पड़ना और जल्दी थक जाना।",
        "description_mr": "शरीरातील रक्ताचे प्रमाण कमी होणे, नखे व डोळे पांढरे पडणे आणि चक्कर येणे.",
        "synonyms": "pandu; anemia; iron deficiency; low hemoglobin; khoon ki kami; raktalpta; pandu rog; pale skin; fatigue and pallor; hemoglobin kami"
    },
    # 24. Kushtha (Dermatological Disorders / Psoriasis / Eczema)
    {
        "term": "Kushtha (Chronic Dermatological Disorders / Eczema / Psoriasis)",
        "term_hi": "कुष्ठ (चर्मरोग / सोरायसिस / एक्जिमा)",
        "term_mr": "कुष्ठ (त्वचारोग / सोरायसिस / खरूज / गजकर्ण)",
        "namaste_code": "NAM-AYU-0410",
        "icd11_tm2_code": "TM2-EA10",
        "icd11_biomed_code": "EA90",
        "category": "Dermatological Disorders",
        "category_hi": "त्वचा विकार",
        "category_mr": "त्वचारोग",
        "system": "NAMASTE AYUSH & WHO ICD-11 TM2",
        "language": "en",
        "description": "Broad class of chronic skin disorders involving vitiation of Tridoshas and Twak, Rakta, Mamsa, and Lasika, manifesting with discoloration, scaling, itching, and dryness.",
        "description_hi": "त्वचा पर पपड़ीदार लाल चकत्ते, लगातार खुजली और त्वचा का रूखा होना।",
        "description_mr": "त्वचेवर पांढरे किंवा लाल चट्टे उठणे, खवले पडणे आणि असह्य खाज सुटणे.",
        "synonyms": "kushtha; skin disease; eczema; psoriasis; charm rog; tvacha rog; skin itching; dry scaly skin; dad; khaj; skin eruption; scaling skin"
    },
    # 25. Vrana (Chronic Ulcers / Wounds)
    {
        "term": "Vrana (Chronic Ulcer / Non-Healing Cutaneous Wound)",
        "term_hi": "व्रण (अल्सर / पुराना घाव)",
        "term_mr": "व्रण (अल्सर / न भरणारी जखम)",
        "namaste_code": "NAM-AYU-0470",
        "icd11_tm2_code": "TM2-EA60",
        "icd11_biomed_code": "NE80",
        "category": "Surgical and Wound Disorders",
        "category_hi": "शल्य व व्रण विकार",
        "category_mr": "शल्य व व्रण विकार",
        "system": "NAMASTE AYUSH & WHO ICD-11 TM2",
        "language": "en",
        "description": "Disruption of cutaneous or subcutaneous tissue integrity (Gatravinashanam), either Dushta (non-healing chronic ulcer with discharge) or Shuddha (healthy healing granulating wound).",
        "description_hi": "त्वचा पर पुराना घाव या छाला जो जल्दी ठीक न हो रहा हो और जिससे मवाद निकलता हो।",
        "description_mr": "त्वचेवर झालेली जुनी जखम किंवा व्रण जो लवकर भरून येत नाही.",
        "synonyms": "vrana; ulcer; wound; chronic ulcer; non healing wound; ghav; jakham; purana ghav; dushta vrana; diabetic foot ulcer; bed sore"
    }
]

SAMPLE_AUDIT_MAPPINGS = [
    {
        "original_term": "Madhumeha",
        "input_language": "en",
        "suggested_index": 0, # Madhumeha
        "confidence_score": 0.985,
        "expert_review_pct": 3.0,
        "matching_method": "Exact Standard Terminology Match",
        "simple_explanation_en": "The system found an exact match for your entered term in the NAMASTE portal dataset. This is a high-confidence match with standard AYUSH and ICD-11 TM2 codes.",
        "simple_explanation_hi": "सिस्टम को आपके द्वारा दर्ज किए गए शब्द के लिए NAMASTE डेटासेट में सटीक मिलान मिला है। यह उच्च समानता वाला मिलान है।",
        "simple_explanation_mr": "तुम्ही दिलेल्या संज्ञेसाठी सिस्टमला NAMASTE डेटासेटमध्ये तंतोतंत जुळणारी संज्ञा सापडली आहे. हा उच्च साम्य असलेला पर्याय आहे.",
        "matching_explanation": "Direct lexical identity with canonical record 'Madhumeha (NAM-AYU-0104)'. High confidence concordance with ICD-11 TM2-DD50.",
        "confidence_category": "High Similarity",
        "mapping_status": "POSSIBLE_MATCH_FOUND",
        "hours_ago": 24
    },
    {
        "original_term": "मधुमेह",
        "input_language": "hi",
        "suggested_index": 0, # Madhumeha
        "confidence_score": 0.970,
        "expert_review_pct": 3.0,
        "matching_method": "Multilingual Synonym and Devanagari Match",
        "simple_explanation_en": "The system identified your Hindi term 'मधुमेह' and mapped it to the standard AYUSH concept 'Madhumeha' (Type 2 Diabetes Mellitus) with high confidence.",
        "simple_explanation_hi": "सिस्टम ने आपके हिंदी शब्द 'मधुमेह' को मानक आयुष संकल्पना 'Madhumeha' (टाइप 2 डायबिटीज) से उच्च विश्वास के साथ जोड़ दिया है।",
        "simple_explanation_mr": "सिस्टमने तुमच्या 'मधुमेह' या शब्दाचा संबंध प्रमाणित आयुष संकल्पनेशी ('Madhumeha') यशस्वीपणे जोडला आहे.",
        "matching_explanation": "Multilingual cross-reference matched Hindi Devanagari input 'मधुमेह' to canonical NAMASTE code NAM-AYU-0104.",
        "confidence_category": "High Similarity",
        "mapping_status": "POSSIBLE_MATCH_FOUND",
        "hours_ago": 16
    },
    {
        "original_term": "सांधेदुखी व सूज",
        "input_language": "mr",
        "suggested_index": 3, # Sandhigata Vata
        "confidence_score": 0.680,
        "expert_review_pct": 88.0,
        "matching_method": "Semantic Keyword & Token Overlap",
        "simple_explanation_en": "The system found a term that has a similar meaning to the term you entered. This is a possible match, but a medical expert should verify it before final use.",
        "simple_explanation_hi": "सिस्टम को आपके द्वारा दर्ज किए गए शब्द से मिलता-जुलता एक शब्द मिला है। यह एक संभावित मिलान है। अंतिम उपयोग से पहले चिकित्सा विशेषज्ञ से इसकी जाँच करवाएँ।",
        "simple_explanation_mr": "तुम्ही दिलेल्या संज्ञेशी मिळती-जुळती संज्ञा सिस्टमला सापडली आहे. हा एक संभाव्य जुळणारा पर्याय आहे. अंतिम वापरापूर्वी वैद्यकीय तज्ज्ञांकडून त्याची तपासणी करून घ्या.",
        "matching_explanation": "Moderate similarity (68.0%) between input Marathi joint symptoms and candidate 'Sandhigata Vata'. Potential differential diagnosis with 'Amavata' detected.",
        "confidence_category": "Moderate Similarity",
        "mapping_status": "REQUIRES_EXPERT_REVIEW",
        "hours_ago": 6
    },
    {
        "original_term": "Unknown xyz alien condition 100",
        "input_language": "en",
        "suggested_index": None,
        "confidence_score": 0.120,
        "expert_review_pct": 95.0,
        "matching_method": "TF-IDF Vector Exhaustive Search",
        "simple_explanation_en": "No suitable matching terminology was found in the NAMASTE and ICD-11 TM2 dataset. The similarity was too low.",
        "simple_explanation_hi": "दर्ज किए गए शब्द के लिए NAMASTE और ICD-11 TM2 डेटासेट में कोई उपयुक्त मिलान नहीं मिला। समानता बहुत कम थी।",
        "simple_explanation_mr": "दिलेल्या संज्ञेसाठी NAMASTE आणि ICD-11 TM2 डेटासेटमध्ये कोणतीही जुळणारी संज्ञा सापडली नाही. साम्य खूप कमी होते.",
        "matching_explanation": "Maximum candidate similarity is 12.0%, well below the clinical threshold of 45.0%. No verified NAMASTE or ICD-11 TM2 correlation.",
        "confidence_category": "Low Similarity",
        "mapping_status": "NO_SUITABLE_MATCH",
        "hours_ago": 2
    }
]

def seed_database():
    """Seeds the demonstration NAMASTE & ICD-11 TM2 terminologies and audit log."""
    session = Session()
    try:
        # Check existing count
        count = session.query(TerminologyRecord).count()
        # If count is less than our new dataset size, clear and re-seed with authentic NAMASTE data
        if count < len(NAMASTE_ICD11_DATASET):
            print(f"[Database] Refreshing demonstration dataset with NAMASTE & ICD-11 TM2 records...")
            # Remove old mappings and terminologies cleanly
            session.query(ExpertReview).delete()
            session.query(MappingRecord).delete()
            session.query(TerminologyRecord).delete()
            session.commit()

            inserted_terms = []
            for item in NAMASTE_ICD11_DATASET:
                rec = TerminologyRecord(
                    term=item["term"],
                    term_hi=item.get("term_hi"),
                    term_mr=item.get("term_mr"),
                    namaste_code=item.get("namaste_code"),
                    icd11_tm2_code=item.get("icd11_tm2_code"),
                    icd11_biomed_code=item.get("icd11_biomed_code"),
                    code=f"{item.get('namaste_code')} | ICD-11:{item.get('icd11_tm2_code')}",
                    system=item.get("system", "NAMASTE & ICD-11 TM2"),
                    category=item["category"],
                    category_hi=item.get("category_hi"),
                    category_mr=item.get("category_mr"),
                    language=item.get("language", "en"),
                    description=item["description"],
                    description_hi=item.get("description_hi"),
                    description_mr=item.get("description_mr"),
                    synonyms=item["synonyms"]
                )
                session.add(rec)
                inserted_terms.append(rec)

            session.commit()
            print(f"[Database] Successfully inserted {len(inserted_terms)} NAMASTE & ICD-11 TM2 terminology records.")

            # Seed demonstration audit mappings
            for sample in SAMPLE_AUDIT_MAPPINGS:
                suggested_id = None
                if sample["suggested_index"] is not None and sample["suggested_index"] < len(inserted_terms):
                    suggested_id = inserted_terms[sample["suggested_index"]].id

                created_dt = datetime.utcnow() - timedelta(hours=sample.get("hours_ago", 1))

                # Alternatives demo
                alternatives = []
                if suggested_id:
                    alt1 = inserted_terms[(sample["suggested_index"] + 1) % len(inserted_terms)]
                    alt2 = inserted_terms[(sample["suggested_index"] + 2) % len(inserted_terms)]
                    alternatives = [
                        {
                            "id": alt1.id,
                            "term": alt1.term,
                            "term_hi": alt1.term_hi,
                            "term_mr": alt1.term_mr,
                            "namaste_code": alt1.namaste_code,
                            "icd11_tm2_code": alt1.icd11_tm2_code,
                            "code": alt1.code,
                            "category": alt1.category,
                            "confidence_score": round(max(0.2, sample["confidence_score"] - 0.25), 3),
                            "confidence_percentage": f"{round(max(0.2, sample["confidence_score"] - 0.25) * 100, 1)}%"
                        },
                        {
                            "id": alt2.id,
                            "term": alt2.term,
                            "term_hi": alt2.term_hi,
                            "term_mr": alt2.term_mr,
                            "namaste_code": alt2.namaste_code,
                            "icd11_tm2_code": alt2.icd11_tm2_code,
                            "code": alt2.code,
                            "category": alt2.category,
                            "confidence_score": round(max(0.1, sample["confidence_score"] - 0.42), 3),
                            "confidence_percentage": f"{round(max(0.1, sample["confidence_score"] - 0.42) * 100, 1)}%"
                        }
                    ]

                mapping_rec = MappingRecord(
                    original_term=sample["original_term"],
                    language=sample.get("input_language", "en"),
                    category="General AYUSH Morbidity",
                    user_description="Demonstration initial test entry for portal verification.",
                    suggested_term_id=suggested_id,
                    confidence_score=sample["confidence_score"],
                    confidence_category=sample["confidence_category"],
                    matching_method=sample["matching_method"],
                    simple_explanation_en=sample["simple_explanation_en"],
                    simple_explanation_hi=sample["simple_explanation_hi"],
                    simple_explanation_mr=sample["simple_explanation_mr"],
                    matching_explanation=sample["matching_explanation"],
                    mapping_status=sample["mapping_status"],
                    expert_review_pct=sample.get("expert_review_pct", 0.0),
                    alternatives_json=json.dumps(alternatives),
                    created_date=created_dt
                )
                session.add(mapping_rec)
                session.flush()

            session.commit()
            print("[Database] Initial demonstration audit records created successfully.")
        else:
            print(f"[Database] Active NAMASTE dataset verified ({count} records).")
    except Exception as e:
        session.rollback()
        print(f"[Database Error] Seeding error: {e}")
        raise
    finally:
        session.close()
