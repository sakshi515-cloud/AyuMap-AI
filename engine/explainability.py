"""
Explainable AI (XAI) Module for Multilingual NAMASTE & ICD-11 TM2 Mapping
=========================================================================
Generates plain-language, easy-to-understand explanations in English,
Hindi, and Marathi for ordinary patients and healthcare professionals.
Avoids difficult programming or medical jargon.
"""

def generate_multilingual_explanation(
    original_term: str,
    best_candidate: dict | None,
    alternatives: list[dict],
    confidence_score: float,
    status: str,
    matched_tokens: list[str],
    input_language: str = 'en'
) -> dict:
    """
    Constructs plain-language explanations in English, Hindi, and Marathi.
    """
    score_pct = round(confidence_score * 100, 1)

    # 1. Determine Confidence Category
    if confidence_score >= 0.85:
        confidence_category = "High Similarity"
        confidence_cat_hi = "उच्च समानता"
        confidence_cat_mr = "उच्च साम्य"
    elif confidence_score >= 0.50:
        confidence_category = "Moderate Similarity"
        confidence_cat_hi = "मध्यम समानता"
        confidence_cat_mr = "मध्यम साम्य"
    else:
        confidence_category = "Low Similarity"
        confidence_cat_hi = "कम समानता"
        confidence_cat_mr = "कमी साम्य"

    # 2. Standard Confidence Indicator Guidance Note (from prompt)
    confidence_note_en = (
        "A higher score means the terms are more similar. "
        "It does not guarantee that the medical meanings are identical."
    )
    confidence_note_hi = (
        "अधिक स्कोर का मतलब है कि दोनों शब्द अधिक मिलते-जुलते हैं। "
        "इसका मतलब यह नहीं है कि दोनों का चिकित्सा अर्थ बिल्कुल समान है।"
    )
    confidence_note_mr = (
        "जास्त स्कोअर म्हणजे दोन्ही संज्ञा अधिक मिळत्या-जुळत्या आहेत. "
        "याचा अर्थ दोन्हींचा वैद्यकीय अर्थ पूर्णपणे सारखाच आहे, असे नाही."
    )

    # 3. Case A: No Suitable Match Found (< 50% or no candidate)
    if not best_candidate or status == 'NO_SUITABLE_MATCH':
        expl_en = (
            f"No suitable matching terminology was found for '{original_term}' in the NAMASTE and ICD-11 TM2 dataset. "
            f"The similarity score ({score_pct}%) was too low. "
            f"Please verify the term or submit it for expert clinical review."
        )
        expl_hi = (
            f"दर्ज किए गए शब्द '{original_term}' के लिए NAMASTE और ICD-11 TM2 डेटासेट में कोई उपयुक्त मिलान नहीं मिला। "
            f"समानता ({score_pct}%) बहुत कम थी। "
            f"कृपया शब्द की स्पेलिंग जाँचें या चिकित्सा विशेषज्ञ से सलाह लें।"
        )
        expl_mr = (
            f"तुम्ही दिलेल्या '{original_term}' या संज्ञेसाठी NAMASTE आणि ICD-11 TM2 डेटासेटमध्ये जुळणारी संज्ञा सापडली नाही. "
            f"साम्य ({score_pct}%) खूप कमी होते. "
            f"कृपया शब्दाची तपासणी करा किंवा वैद्यकीय तज्ज्ञांचा सल्ला घ्या."
        )
        status_label_en = "No Suitable Match Found"
        status_label_hi = "कोई उपयुक्त मिलान नहीं मिला"
        status_label_mr = "कोणतीही जुळणारी संज्ञा सापडली नाही"

        return {
            "simple_explanation_en": expl_en,
            "simple_explanation_hi": expl_hi,
            "simple_explanation_mr": expl_mr,
            "summary": expl_en,
            "confidence_category": confidence_category,
            "confidence_category_hi": confidence_cat_hi,
            "confidence_category_mr": confidence_cat_mr,
            "confidence_note_en": confidence_note_en,
            "confidence_note_hi": confidence_note_hi,
            "confidence_note_mr": confidence_note_mr,
            "status_label_en": status_label_en,
            "status_label_hi": status_label_hi,
            "status_label_mr": status_label_mr,
            "matched_keywords": [],
            "recommendation": "No code candidate is recommended. Ask a qualified terminology expert to review the term manually. No medicine or treatment recommendation is made."
        }

    # 4. Target candidate details
    target_name = best_candidate.get('term', '')
    target_name_hi = best_candidate.get('term_hi', target_name)
    target_name_mr = best_candidate.get('term_mr', target_name)
    namaste_code = best_candidate.get('namaste_code', 'Verified Concept')
    icd11_code = best_candidate.get('icd11_tm2_code', '')

    # 5. Case B: Possible Match Found (High Similarity >= 85%)
    if status == 'POSSIBLE_MATCH_FOUND':
        expl_en = (
            f"The system found a strong match for your term with '{target_name}' in the NAMASTE & ICD-11 TM2 dataset. "
            f"This is a high-confidence match ({score_pct}%). "
            f"A healthcare professional can confirm it for electronic medical records."
        )
        expl_hi = (
            f"सिस्टम को आपके द्वारा दर्ज किए गए शब्द के लिए NAMASTE और ICD-11 TM2 डेटासेट में '{target_name_hi}' का सटीक मिलान मिला है। "
            f"यह उच्च समानता ({score_pct}%) वाला मिलान है। "
            f"ईएमआर (EMR) रिकॉर्ड के लिए चिकित्सा विशेषज्ञ से इसकी पुष्टि करवा सकते हैं।"
        )
        expl_mr = (
            f"तुम्ही दिलेल्या संज्ञेसाठी सिस्टमला NAMASTE आणि ICD-11 TM2 डेटासेटमध्ये '{target_name_mr}' चा योग्य जुळणारा पर्याय सापडला आहे. "
            f"हा उच्च साम्य ({score_pct}%) असलेला पर्याय आहे. "
            f"ईएमआर (EMR) नोंदीसाठी वैद्यकीय तज्ज्ञांकडून याची खात्री करून घेता येईल."
        )
        status_label_en = "Possible Match Found"
        status_label_hi = "संभाव्य मिलान मिला"
        status_label_mr = "संभाव्य जुळणारी संज्ञा सापडली"
        recommendation = "High-similarity terminology candidate only. A qualified doctor must verify it before EMR acceptance. No medicine or treatment recommendation is made."

    # 6. Case C: Requires Expert Review (50% - 84% or ambiguous candidates)
    else:
        expl_en = (
            f"The system found a term that has a similar meaning to the term you entered ('{target_name}'). "
            f"This is a possible match ({score_pct}%), but a medical expert should verify it before final use."
        )
        expl_hi = (
            f"सिस्टम को आपके द्वारा दर्ज किए गए शब्द से मिलता-जुलता एक शब्द ('{target_name_hi}') मिला है। "
            f"यह एक संभावित मिलान ({score_pct}%) है। "
            f"अंतिम उपयोग से पहले चिकित्सा विशेषज्ञ से इसकी जाँच करवाएँ।"
        )
        expl_mr = (
            f"तुम्ही दिलेल्या संज्ञेशी मिळती-जुळती संज्ञा ('{target_name_mr}') सिस्टमला सापडली आहे. "
            f"हा एक संभाव्य जुळणारा पर्याय ({score_pct}%) आहे. "
            f"अंतिम वापरापूर्वी वैद्यकीय तज्ज्ञांकडून त्याची तपासणी करून घ्या."
        )
        status_label_en = "Requires Expert Review"
        status_label_hi = "विशेषज्ञ समीक्षा आवश्यक है"
        status_label_mr = "तज्ज्ञांकडून पडताळणी आवश्यक"
        recommendation = "Requires human-in-the-loop terminology review before code acceptance. No medicine or treatment recommendation is made."

    return {
        "simple_explanation_en": expl_en,
        "simple_explanation_hi": expl_hi,
        "simple_explanation_mr": expl_mr,
        "summary": expl_en,
        "confidence_category": confidence_category,
        "confidence_category_hi": confidence_cat_hi,
        "confidence_category_mr": confidence_cat_mr,
        "confidence_note_en": confidence_note_en,
        "confidence_note_hi": confidence_note_hi,
        "confidence_note_mr": confidence_note_mr,
        "status_label_en": status_label_en,
        "status_label_hi": status_label_hi,
        "status_label_mr": status_label_mr,
        "matched_keywords": matched_tokens,
        "recommendation": recommendation
    }
