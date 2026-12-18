"""Professional PDF clinical visit report for the AYUSH EMR demo."""
from html import escape
from io import BytesIO
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_RIGHT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, KeepTogether, HRFlowable
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase import pdfmetrics
from reportlab.lib.colors import HexColor
from datetime import datetime

NAVY = HexColor('#12304A')
TEAL = HexColor('#079B91')
PALE = HexColor('#F1F6FA')
MUTED = HexColor('#5D6B78')


def _safe(value, fallback='Not recorded'):
    if value is None or str(value).strip() == '':
        return fallback
    return escape(str(value)).replace('\\n', '<br/>').replace('\n', '<br/>')


def _section(title, explanation, styles):
    return [Paragraph(escape(title), styles['section']),
            Paragraph(escape(explanation), styles['hint']), Spacer(1, 3)]


def build_visit_pdf(visit, mapping=None):
    """Return a PDF bytes buffer. Data is taken only from saved patient/visit/mapping records."""
    buf = BytesIO()
    doc = SimpleDocTemplate(buf, pagesize=A4, rightMargin=17*mm, leftMargin=17*mm,
                            topMargin=20*mm, bottomMargin=18*mm,
                            title=f'Clinical Report - {visit.patient.full_name}',
                            author='AYUSH EMR')
    styles = getSampleStyleSheet()
    styles.add(ParagraphStyle(name='Brand', parent=styles['Title'], fontName='Helvetica-Bold',
                              fontSize=19, leading=22, textColor=NAVY, alignment=TA_CENTER, spaceAfter=2))
    styles.add(ParagraphStyle(name='ReportTitle', parent=styles['Normal'], fontName='Helvetica-Bold',
                              fontSize=10, leading=14, textColor=TEAL, alignment=TA_CENTER, spaceAfter=10))
    styles.add(ParagraphStyle(name='section', parent=styles['Heading2'], fontName='Helvetica-Bold',
                              fontSize=11, leading=14, textColor=NAVY, spaceBefore=9, spaceAfter=2))
    styles.add(ParagraphStyle(name='hint', parent=styles['Normal'], fontSize=8, leading=10,
                              textColor=MUTED, spaceAfter=3))
    styles.add(ParagraphStyle(name='body2', parent=styles['BodyText'], fontSize=9, leading=13,
                              textColor=HexColor('#263746')))
    styles.add(ParagraphStyle(name='smallmuted', parent=styles['Normal'], fontSize=7.5, leading=10,
                              textColor=MUTED))
    styles.add(ParagraphStyle(name='foot', parent=styles['Normal'], fontSize=7.5, leading=10,
                              textColor=MUTED, alignment=TA_CENTER))

    story = [Paragraph('AYUSH EMR', styles['Brand']),
             Paragraph('PATIENT CLINICAL REPORT  |  Medical Terminology Mapping', styles['ReportTitle']),
             HRFlowable(width='100%', thickness=1.2, color=TEAL), Spacer(1, 8)]

    patient = visit.patient
    visit_date = visit.visit_date.strftime('%d %B %Y, %I:%M %p') if visit.visit_date else 'Not recorded'
    report_date = datetime.now().strftime('%d %B %Y, %I:%M %p')
    patient_rows = [
        [Paragraph('<b>Patient name</b>', styles['body2']), Paragraph(_safe(patient.full_name), styles['body2']),
         Paragraph('<b>Patient ID</b>', styles['body2']), Paragraph(_safe(patient.patient_code), styles['body2'])],
        [Paragraph('<b>Age / Gender</b>', styles['body2']), Paragraph(_safe(patient.age, 'Not recorded') + ' / ' + _safe(patient.gender), styles['body2']),
         Paragraph('<b>Date of birth</b>', styles['body2']), Paragraph(_safe(patient.date_of_birth), styles['body2'])],
        [Paragraph('<b>Doctor</b>', styles['body2']), Paragraph(_safe(visit.doctor_name), styles['body2']),
         Paragraph('<b>Appointment date</b>', styles['body2']), Paragraph(escape(visit_date), styles['body2'])],
    ]
    t=Table(patient_rows, colWidths=[27*mm, 55*mm, 27*mm, 64*mm])
    t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),PALE),('BOX',(0,0),(-1,-1),0.5,HexColor('#D7E2EA')),
                           ('INNERGRID',(0,0),(-1,-1),0.35,HexColor('#D7E2EA')),('VALIGN',(0,0),(-1,-1),'MIDDLE'),
                           ('LEFTPADDING',(0,0),(-1,-1),7),('RIGHTPADDING',(0,0),(-1,-1),7),
                           ('TOPPADDING',(0,0),(-1,-1),7),('BOTTOMPADDING',(0,0),(-1,-1),7)]))
    story += [Paragraph('1. Patient Information', styles['section']),
              Paragraph('Basic patient identity and appointment details associated with this saved clinical encounter.', styles['hint']), t]

    story += _section('2. Clinical Observations', 'Measurements recorded by the treating clinician during this visit.', styles)
    temp = visit.temperature_c
    if temp is None and visit.temperature_f is not None:
        temp = round((visit.temperature_f - 32) * 5 / 9, 1)
    vitals = [
        [Paragraph('<b>Measurement</b>', styles['body2']), Paragraph('<b>Recorded value</b>', styles['body2']), Paragraph('<b>Meaning</b>', styles['body2'])],
        [Paragraph('Blood pressure', styles['body2']), Paragraph(_safe(visit.blood_pressure) + (' mmHg' if visit.blood_pressure else ''), styles['body2']), Paragraph('Systolic / diastolic pressure, if recorded.', styles['smallmuted'])],
        [Paragraph('Pulse rate', styles['body2']), Paragraph(_safe(visit.pulse_bpm) + (' bpm' if visit.pulse_bpm is not None else ''), styles['body2']), Paragraph('Heartbeats per minute.', styles['smallmuted'])],
        [Paragraph('Body temperature', styles['body2']), Paragraph(_safe(temp) + (' °C' if temp is not None else ''), styles['body2']), Paragraph('Temperature shown in degrees Celsius.', styles['smallmuted'])],
    ]
    vt=Table(vitals, colWidths=[42*mm, 45*mm, 86*mm], repeatRows=1)
    vt.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),NAVY),('TEXTCOLOR',(0,0),(-1,0),colors.white),
                            ('BOX',(0,0),(-1,-1),0.5,HexColor('#D7E2EA')),('INNERGRID',(0,0),(-1,-1),0.35,HexColor('#D7E2EA')),
                            ('VALIGN',(0,0),(-1,-1),'MIDDLE'),('LEFTPADDING',(0,0),(-1,-1),7),('RIGHTPADDING',(0,0),(-1,-1),7),
                            ('TOPPADDING',(0,0),(-1,-1),6),('BOTTOMPADDING',(0,0),(-1,-1),6)]))
    story.append(vt)

    story += _section('3. Clinical History and Examination', 'Patient-reported concerns and clinician-entered findings. This section does not infer a diagnosis.', styles)
    for title, explanation, value in [
        ('Chief complaint', 'Main reason for the visit, as recorded by the clinician.', visit.chief_complaint),
        ('Symptoms', 'Symptoms reported by the patient.', visit.symptoms),
        ('Duration', 'How long the reported symptoms have been present.', visit.duration),
        ('Medical history', 'Relevant medical history entered for this encounter.', visit.medical_history),
        ('Examination findings', 'Clinical examination observations entered by the doctor.', visit.examination_findings),
        ('Investigations', 'Tests ordered or results recorded by the clinician.', visit.investigations),
    ]:
        story.append(KeepTogether([Paragraph('<b>'+escape(title)+'</b>', styles['body2']),
                                   Paragraph(escape(explanation), styles['smallmuted']),
                                   Paragraph(_safe(value), styles['body2']), Spacer(1,5)]))

    story += _section('4. Diagnosis and Terminology', 'The provisional and final diagnoses below are clinician-entered. Mapping is a terminology suggestion and must be reviewed by a qualified clinician.', styles)
    for title, explanation, value in [
        ('Provisional diagnosis', 'The initial suspected condition documented by the treating doctor; it is not automatically a confirmed diagnosis.', visit.provisional_diagnosis),
        ('Final diagnosis', 'The diagnosis confirmed and entered by the treating doctor after clinical evaluation.', visit.final_diagnosis),
    ]:
        story.append(KeepTogether([Paragraph('<b>'+escape(title)+'</b>', styles['body2']), Paragraph(escape(explanation), styles['smallmuted']), Paragraph(_safe(value), styles['body2']), Spacer(1,5)]))

    if mapping:
        term = mapping.suggested_term
        namaste = term.namaste_code if term else None
        icd = term.icd11_tm2_code if term else None
        biomedical = getattr(term, 'icd11_biomed_code', None) if term else None
        suggested = term.term if term else None
        pct = round((mapping.confidence_score or 0) * 100, 1)
        story.append(Paragraph('<b>Suggested matching terminology</b>', styles['body2']))
        story.append(Paragraph(_safe(suggested, 'No suitable terminology match found'), styles['body2']))
        story.append(Paragraph('The suggested term is a database terminology candidate, not a diagnosis generated from symptoms.', styles['smallmuted']))
        code_rows=[[Paragraph('<b>Code system</b>',styles['body2']),Paragraph('<b>Code</b>',styles['body2']),Paragraph('<b>Explanation</b>',styles['body2'])],
                   [Paragraph('NAMASTE',styles['body2']),Paragraph(_safe(namaste),styles['body2']),Paragraph('AYUSH terminology identifier.',styles['smallmuted'])],
                   [Paragraph('ICD-11 TM2',styles['body2']),Paragraph(_safe(icd),styles['body2']),Paragraph('WHO Traditional Medicine Module 2 identifier.',styles['smallmuted'])]]
        if biomedical:
            code_rows.append([Paragraph('ICD-11 Biomedicine',styles['body2']),Paragraph(_safe(biomedical),styles['body2']),Paragraph('Biomedical classification code, when available.',styles['smallmuted'])])
        ct=Table(code_rows,colWidths=[42*mm,48*mm,83*mm],repeatRows=1)
        ct.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),NAVY),('TEXTCOLOR',(0,0),(-1,0),colors.white),('BOX',(0,0),(-1,-1),0.5,HexColor('#D7E2EA')),('INNERGRID',(0,0),(-1,-1),0.35,HexColor('#D7E2EA')),('VALIGN',(0,0),(-1,-1),'MIDDLE'),('LEFTPADDING',(0,0),(-1,-1),7),('RIGHTPADDING',(0,0),(-1,-1),7),('TOPPADDING',(0,0),(-1,-1),6),('BOTTOMPADDING',(0,0),(-1,-1),6)]))
        story += [ct, Spacer(1,7), Paragraph(f'<b>Similarity percentage: {pct}%</b>', styles['body2']),
                  Paragraph('This score reflects algorithmic similarity between the entered term and the suggested terminology. It is not diagnostic accuracy or disease severity.', styles['smallmuted']),
                  Paragraph('<b>Mapping status:</b> '+_safe(mapping.mapping_status), styles['body2']),
                  Paragraph('<b>Review status:</b> '+_safe(mapping.review_status), styles['body2']),
                  Paragraph('<b>Explanation:</b> '+_safe(mapping.matching_explanation or mapping.simple_explanation_en), styles['body2'])]
    else:
        story.append(Paragraph('No terminology mapping has been linked to this clinical visit yet.', styles['body2']))

    story += _section('5. Treatment and Follow-up Plan', 'Treatment, advice, investigations and next-visit instructions entered by the treating doctor. The application does not prescribe treatment.', styles)
    story.append(Paragraph(_safe(visit.treatment_plan), styles['body2']))
    story += _section('6. Doctor Notes and Authentication', 'The report is generated from the saved encounter record. The treating doctor remains responsible for reviewing and signing the clinical information.', styles)
    signature = Table([[Paragraph('<b>Doctor name</b><br/>'+_safe(visit.doctor_name),styles['body2']),
                        Paragraph('<b>Doctor signature</b><br/><br/>____________________________',styles['body2']),
                        Paragraph('<b>Report generated</b><br/>'+escape(report_date),styles['body2'])]], colWidths=[58*mm,58*mm,57*mm])
    signature.setStyle(TableStyle([('BOX',(0,0),(-1,-1),0.5,HexColor('#D7E2EA')),('INNERGRID',(0,0),(-1,-1),0.35,HexColor('#D7E2EA')),('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),7),('RIGHTPADDING',(0,0),(-1,-1),7),('TOPPADDING',(0,0),(-1,-1),9),('BOTTOMPADDING',(0,0),(-1,-1),9)]))
    story += [signature, Spacer(1,10), Paragraph('CONFIDENTIAL PATIENT RECORD • Academic demonstration system • Use synthetic data for demonstrations.', styles['foot'])]

    def footer(canvas, document):
        canvas.saveState()
        canvas.setStrokeColor(HexColor('#D7E2EA'))
        canvas.line(17*mm, 13*mm, A4[0]-17*mm, 13*mm)
        canvas.setFont('Helvetica', 7)
        canvas.setFillColor(MUTED)
        canvas.drawString(17*mm, 8*mm, 'AYUSH EMR • Patient Clinical Report')
        canvas.drawRightString(A4[0]-17*mm, 8*mm, f'Page {document.page}')
        canvas.restoreState()
    doc.build(story, onFirstPage=footer, onLaterPages=footer)
    buf.seek(0)
    return buf
