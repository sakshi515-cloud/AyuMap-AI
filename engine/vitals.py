"""Transparent adult resting-vitals reference bands for educational display only.
These bands are not a diagnosis and require clinical context, repeat measurements,
age-specific interpretation, and clinician judgement.
"""
import re
import math

def assess_blood_pressure(value):
    if not value: return None
    m = re.fullmatch(r"\s*(\d{2,3})\s*/\s*(\d{2,3})\s*", str(value))
    if not m: raise ValueError("Blood pressure must use systolic/diastolic format, e.g. 120/80 mmHg.")
    sys, dia = map(int, m.groups())
    if not (50 <= sys <= 260 and 30 <= dia <= 160 and sys > dia):
        raise ValueError("Enter a plausible systolic/diastolic reading in mmHg and recheck the measurement.")
    if sys >= 180 or dia >= 120: label, detail, level = "Very high reading", "At or above 180 systolic or 120 diastolic. Repeat promptly and seek urgent clinical assessment; emergency symptoms require emergency care.", "critical"
    elif sys >= 160 or dia >= 100: label, detail, level = "High – Grade 2 range", "160–179 systolic or 100–119 diastolic. Arrange clinician assessment and confirm with repeat readings.", "high"
    elif sys >= 140 or dia >= 90: label, detail, level = "High – Grade 1 range", "140–159 systolic or 90–99 diastolic. Repeat correctly and discuss with a clinician.", "high"
    elif sys < 90 or dia < 60: label, detail, level = "Low reading", "Below 90 systolic or below 60 diastolic. Recheck and assess symptoms and clinical context.", "low"
    elif sys >= 130 or dia >= 85: label, detail, level = "High-normal range", "130–139 systolic or 85–89 diastolic. Monitor and interpret with the clinician.", "watch"
    else: label, detail, level = "Within usual adult reference range", "Below the high-normal band and not in the low range. A single reading does not establish health status.", "normal"
    return {"systolic_mmhg":sys,"diastolic_mmhg":dia,"label":label,"detail":detail,"level":level}

def assess_pulse(value):
    if value in (None, ""): return None
    bpm=int(value)
    if bpm < 20 or bpm > 250: raise ValueError("Pulse must be entered as beats per minute (bpm); please verify the value.")
    if bpm < 60: label,detail,level="Below usual adult resting range","Below 60 bpm. This may be normal for some people (for example, trained athletes) or related to medicines; interpret clinically.","low"
    elif bpm > 100: label,detail,level="Above usual adult resting range","Above 100 bpm at rest. Recheck after resting and assess symptoms and clinical context.","high"
    else: label,detail,level="Within usual adult resting range","60–100 beats per minute at rest. Individual context still matters.","normal"
    return {"bpm":bpm,"label":label,"detail":detail,"level":level}

def assess_temperature(value):
    if value in (None, ""): return None
    c=float(value)
    if not math.isfinite(c):
        raise ValueError("Enter a valid numeric temperature in °C.")
    if c < 35: label,detail,level="Low temperature","Below 35.0 °C. Recheck and seek prompt clinical assessment.","low"
    elif c < 37.5: label,detail,level="Usual range","Below 37.5 °C; interpret with measurement site and patient context.","normal"
    elif c < 38: label,detail,level="Elevated temperature","37.5–37.9 °C. Monitor and interpret clinically.","watch"
    elif c < 39: label,detail,level="Fever range","38.0–38.9 °C. Clinical assessment depends on age, symptoms and context.","high"
    else: label,detail,level="High fever range","39.0 °C or higher. Seek clinician assessment, especially with concerning symptoms.","critical"
    return {"celsius":round(c,1),"label":label,"detail":detail,"level":level}
