from datetime import datetime
from sqlalchemy import Column, Integer, String, Text, Float, DateTime, ForeignKey
from sqlalchemy.orm import declarative_base, relationship

Base = declarative_base()

class TerminologyRecord(Base):
    """
    Standard Medical Terminology Master Database for NAMASTE & ICD-11 TM2.
    Stores standardized AYUSH and WHO Traditional Medicine Module 2 concepts,
    codes, dual biomedicine codes, multilingual names, and clinical scopes.
    Clearly labelled as demonstration dataset for academic and research evaluation.
    """
    __tablename__ = 'terminology_records'

    id = Column(Integer, primary_key=True, autoincrement=True)
    term = Column(String(255), nullable=False, index=True)          # Standard English / transliterated name
    term_hi = Column(String(255), nullable=True)                    # Hindi Name (Devanagari)
    term_mr = Column(String(255), nullable=True)                    # Marathi Name (Devanagari)
    
    # Official Standard Codes
    namaste_code = Column(String(100), nullable=True, index=True)   # e.g., NAM-AYU-0104
    icd11_tm2_code = Column(String(100), nullable=True, index=True) # e.g., TM2-DD50
    icd11_biomed_code = Column(String(100), nullable=True)          # e.g., 5A11 (Biomedical dual code)
    code = Column(String(150), nullable=True, index=True)           # Combined display code string
    system = Column(String(100), default='NAMASTE & ICD-11 TM2')    # Standard terminology system
    
    category = Column(String(100), nullable=False, index=True)      # Clinical Morbidity Category
    category_hi = Column(String(100), nullable=True)                # Category in Hindi
    category_mr = Column(String(100), nullable=True)                # Category in Marathi
    
    language = Column(String(20), default='en')
    description = Column(Text, nullable=True)                       # English clinical scope
    description_hi = Column(Text, nullable=True)                    # Simple Hindi description
    description_mr = Column(Text, nullable=True)                    # Simple Marathi description
    synonyms = Column(Text, nullable=True)                          # Multilingual comma/semicolon list
    created_at = Column(DateTime, default=datetime.utcnow)

    # Relationships
    mapping_records = relationship('MappingRecord', back_populates='suggested_term')

    def to_dict(self):
        return {
            'id': self.id,
            'term': self.term,
            'term_hi': self.term_hi or self.term,
            'term_mr': self.term_mr or self.term,
            'namaste_code': self.namaste_code,
            'icd11_tm2_code': self.icd11_tm2_code,
            'icd11_biomed_code': self.icd11_biomed_code,
            'code': self.code or f"{self.namaste_code or ''} | {self.icd11_tm2_code or ''}".strip(' |'),
            'system': self.system,
            'category': self.category,
            'category_hi': self.category_hi or self.category,
            'category_mr': self.category_mr or self.category,
            'description': self.description,
            'description_hi': self.description_hi or self.description,
            'description_mr': self.description_mr or self.description,
            'language': self.language,
            'synonyms': [s.strip() for s in self.synonyms.split(';')] if self.synonyms else []
        }


class MappingRecord(Base):
    """
    Audit Trail of All Medical Terminology Mapping Requests in Indian EMR Systems.
    Stores source term, language, confidence, multilingual explanations,
    and human-in-the-loop expert review status.
    """
    __tablename__ = 'mapping_records'

    id = Column(Integer, primary_key=True, autoincrement=True)
    original_term = Column(String(255), nullable=False, index=True)
    language = Column(String(20), default='en')                     # Input language: en, hi, mr
    category = Column(String(100), nullable=True)
    user_description = Column(Text, nullable=True)
    
    # Suggested Match Details
    suggested_term_id = Column(Integer, ForeignKey('terminology_records.id'), nullable=True)
    confidence_score = Column(Float, nullable=False, default=0.0)
    confidence_category = Column(String(50), default='Moderate Similarity') # High, Moderate, Low
    matching_method = Column(String(150), default='TF-IDF Cosine Similarity & Cross-Lingual Match')
    
    # Simple Multilingual Explanations for ordinary people and doctors
    simple_explanation_en = Column(Text, nullable=True)
    simple_explanation_hi = Column(Text, nullable=True)
    simple_explanation_mr = Column(Text, nullable=True)
    matching_explanation = Column(Text, nullable=True)             # Technical summary
    
    # Expert Review Percentage Metric
    expert_review_pct = Column(Float, nullable=False, default=0.0)
    
    # Mapping Status: 'POSSIBLE_MATCH_FOUND' (Green), 'REQUIRES_EXPERT_REVIEW' (Orange), 'NO_SUITABLE_MATCH' (Red)
    mapping_status = Column(String(50), nullable=False, default='NO_SUITABLE_MATCH', index=True)
    
    # Review Status
    review_status = Column(String(50), default='PENDING', index=True)
    
    # Top alternatives stored as JSON
    alternatives_json = Column(Text, nullable=True)
    created_date = Column(DateTime, default=datetime.utcnow, index=True)

    # Relationships
    suggested_term = relationship('TerminologyRecord', back_populates='mapping_records')
    reviews = relationship('ExpertReview', back_populates='mapping_record', cascade='all, delete-orphan')

    def to_dict(self, include_reviews=True):
        latest_review = self.reviews[-1].to_dict() if (self.reviews and len(self.reviews) > 0) else None
        
        return {
            'id': self.id,
            'original_term': self.original_term,
            'language': self.language,
            'category': self.category,
            'user_description': self.user_description,
            'suggested_term_id': self.suggested_term_id,
            'suggested_term': self.suggested_term.to_dict() if self.suggested_term else None,
            'confidence_score': round(self.confidence_score, 4),
            'confidence_percentage': f"{round(self.confidence_score * 100, 1)}%",
            'confidence_category': self.confidence_category or ('High Similarity' if self.confidence_score >= 0.8 else ('Moderate Similarity' if self.confidence_score >= 0.45 else 'Low Similarity')),
            'expert_review_percentage': f"{round(self.expert_review_pct, 1)}%",
            'expert_review_pct_raw': round(self.expert_review_pct, 1),
            'matching_method': self.matching_method,
            'matching_explanation': self.matching_explanation,
            'simple_explanation_en': self.simple_explanation_en or self.matching_explanation,
            'simple_explanation_hi': self.simple_explanation_hi,
            'simple_explanation_mr': self.simple_explanation_mr,
            'mapping_status': self.mapping_status,
            'review_status': self.review_status,
            'alternatives': self.get_alternatives(),
            'created_date': self.created_date.strftime('%Y-%m-%d %H:%M:%S') if self.created_date else None,
            'latest_review': latest_review if include_reviews else None,
            'reviews_count': len(self.reviews) if self.reviews else 0
        }

    def get_alternatives(self):
        import json
        if not self.alternatives_json:
            return []
        try:
            return json.loads(self.alternatives_json)
        except Exception:
            return []


class ExpertReview(Base):
    """
    Expert Human-in-the-Loop Clinical Review Log
    Records decisions, notes, and reviewer credentials.
    """
    __tablename__ = 'expert_reviews'

    id = Column(Integer, primary_key=True, autoincrement=True)
    mapping_record_id = Column(Integer, ForeignKey('mapping_records.id'), nullable=False, index=True)
    reviewer_name = Column(String(100), default='Clinical Specialist')
    # Decision: 'APPROVE', 'REJECT', 'FURTHER_REVIEW'
    reviewer_decision = Column(String(50), nullable=False)
    reviewer_comments = Column(Text, nullable=True)
    review_date = Column(DateTime, default=datetime.utcnow, index=True)

    # Relationships
    mapping_record = relationship('MappingRecord', back_populates='reviews')

    def to_dict(self):
        return {
            'id': self.id,
            'mapping_record_id': self.mapping_record_id,
            'reviewer_name': self.reviewer_name,
            'reviewer_decision': self.reviewer_decision,
            'reviewer_comments': self.reviewer_comments,
            'review_date': self.review_date.strftime('%Y-%m-%d %H:%M:%S') if self.review_date else None
        }


class Patient(Base):
    """Minimal patient registry for academic demonstration; use synthetic data only."""
    __tablename__ = 'patients'
    id = Column(Integer, primary_key=True, autoincrement=True)
    patient_code = Column(String(40), unique=True, nullable=False, index=True)
    full_name = Column(String(160), nullable=False)
    date_of_birth = Column(String(20), nullable=True)
    age = Column(Integer, nullable=True)
    gender = Column(String(30), nullable=True)
    phone = Column(String(30), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow, index=True)
    visits = relationship('ClinicalVisit', back_populates='patient', cascade='all, delete-orphan')

    def to_dict(self):
        return {'id': self.id, 'patient_code': self.patient_code, 'full_name': self.full_name,
                'date_of_birth': self.date_of_birth, 'age': self.age, 'gender': self.gender,
                'phone': self.phone, 'created_at': self.created_at.strftime('%Y-%m-%d %H:%M') if self.created_at else None}


class ClinicalVisit(Base):
    """Doctor-entered encounter details; this app does not diagnose or prescribe."""
    __tablename__ = 'clinical_visits'
    id = Column(Integer, primary_key=True, autoincrement=True)
    patient_id = Column(Integer, ForeignKey('patients.id'), nullable=False, index=True)
    doctor_name = Column(String(120), nullable=False)
    visit_date = Column(DateTime, default=datetime.utcnow, index=True)
    chief_complaint = Column(Text, nullable=True)
    symptoms = Column(Text, nullable=True)
    duration = Column(String(100), nullable=True)
    temperature_f = Column(Float, nullable=True)  # legacy field retained for existing database compatibility
    temperature_c = Column(Float, nullable=True)
    blood_pressure = Column(String(40), nullable=True)
    pulse_bpm = Column(Integer, nullable=True)
    medical_history = Column(Text, nullable=True)
    examination_findings = Column(Text, nullable=True)
    investigations = Column(Text, nullable=True)
    provisional_diagnosis = Column(String(255), nullable=True)
    final_diagnosis = Column(String(255), nullable=True)
    treatment_plan = Column(Text, nullable=True)
    mapping_record_id = Column(Integer, ForeignKey('mapping_records.id'), nullable=True)
    patient = relationship('Patient', back_populates='visits')

    def to_dict(self):
        temp_c = self.temperature_c if self.temperature_c is not None else ((self.temperature_f - 32) * 5 / 9 if self.temperature_f is not None else None)
        return {'id': self.id, 'patient_id': self.patient_id,
                'patient_name': self.patient.full_name if self.patient else None,
                'patient_code': self.patient.patient_code if self.patient else None,
                'doctor_name': self.doctor_name,
                'visit_date': self.visit_date.strftime('%Y-%m-%d %H:%M') if self.visit_date else None,
                'chief_complaint': self.chief_complaint, 'symptoms': self.symptoms,
                'duration': self.duration, 'temperature_c': round(temp_c, 1) if temp_c is not None else None,
                'blood_pressure': self.blood_pressure, 'pulse_bpm': self.pulse_bpm,
                'medical_history': self.medical_history, 'examination_findings': self.examination_findings,
                'investigations': self.investigations, 'provisional_diagnosis': self.provisional_diagnosis,
                'final_diagnosis': self.final_diagnosis, 'treatment_plan': self.treatment_plan,
                'mapping_record_id': self.mapping_record_id}
