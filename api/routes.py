"""
API Blueprint for NAMASTE & ICD-11 TM2 Terminology Mapping Portal
=================================================================
REST endpoints for terminology matching, expert review decisions,
audit history, and CSV/JSON data export.
"""
import json
import csv
import io
from datetime import datetime
from flask import Blueprint, request, jsonify, Response
from sqlalchemy import or_, desc, asc

from database.db import get_db_session
from database.models import TerminologyRecord, MappingRecord, ExpertReview
from engine.matcher import matcher_engine

api_bp = Blueprint('api', __name__, url_prefix='/api')

# -------------------------------------------------------------
# 1. Terminology Mapping Endpoint (POST /api/mapping)
# -------------------------------------------------------------
@api_bp.route('/mapping', methods=['POST'])
def process_mapping():
    """
    Submits a medical term in English, Hindi, or Marathi.
    Executes AI matching against NAMASTE and ICD-11 TM2 records,
    computes confidence score, generates simple explanations,
    records audit trail, and returns response.
    """
    data = request.get_json(force=True, silent=True) or {}
    source_term = (data.get('term') or '').strip()
    language = (data.get('language') or 'en').strip().lower()
    category = (data.get('category') or '').strip()
    user_description = (data.get('description') or '').strip()

    if not source_term:
        return jsonify({
            "status": "error",
            "message": "Medical term is required."
        }), 400

    with get_db_session() as session:
        try:
            match_res = matcher_engine.match(
                source_term=source_term,
                category=category if category != 'All' else None,
                language=language,
                user_description=user_description,
                session=session
            )
        except Exception as e:
            return jsonify({
                "status": "error",
                "message": f"Matching engine computation error: {str(e)}"
            }), 500

        # Review status: auto-queue if requires expert review
        review_status = 'PENDING' if match_res['mapping_status'] == 'REQUIRES_EXPERT_REVIEW' else 'NONE'

        best_cand = match_res.get('best_candidate')
        suggested_id = best_cand['id'] if best_cand else None
        expl = match_res.get('explanation', {})

        record = MappingRecord(
            original_term=source_term,
            language=language,
            category=category or (best_cand['category'] if best_cand else 'General AYUSH Morbidity'),
            user_description=user_description,
            suggested_term_id=suggested_id,
            confidence_score=match_res['confidence_score'],
            confidence_category=expl.get('confidence_category', 'Moderate Similarity'),
            matching_method=match_res['matching_method'],
            simple_explanation_en=expl.get('simple_explanation_en'),
            simple_explanation_hi=expl.get('simple_explanation_hi'),
            simple_explanation_mr=expl.get('simple_explanation_mr'),
            matching_explanation=expl.get('summary'),
            expert_review_pct=match_res.get('expert_review_pct', 0.0),
            mapping_status=match_res['mapping_status'],
            review_status=review_status,
            alternatives_json=json.dumps(match_res.get('alternatives', []))
        )
        session.add(record)
        session.flush()

        res_dict = record.to_dict()
        res_dict['explanation_details'] = expl
        res_dict['alternatives'] = match_res.get('alternatives', [])

        return jsonify({
            "status": "success",
            "message": f"Medical term processed: {record.mapping_status}",
            "data": res_dict
        }), 201


# -------------------------------------------------------------
# 2. Submit Expert Review Decision (POST /api/review/<record_id>)
# -------------------------------------------------------------
@api_bp.route('/review/<int:record_id>', methods=['POST'])
def submit_expert_review(record_id):
    """
    Submits a clinician / expert review decision: APPROVE, REJECT, or FURTHER_REVIEW.
    Updates MappingRecord review_status and records expert notes.
    """
    data = request.get_json(force=True, silent=True) or {}
    decision = (data.get('decision') or '').strip().upper()
    comments = (data.get('comments') or '').strip()
    reviewer_name = (data.get('reviewer_name') or 'Medical Officer / Clinical Specialist').strip()

    valid_decisions = ['APPROVE', 'REJECT', 'FURTHER_REVIEW']
    if decision not in valid_decisions:
        return jsonify({
            "status": "error",
            "message": f"Invalid decision. Choose from: {', '.join(valid_decisions)}"
        }), 400

    with get_db_session() as session:
        record = session.query(MappingRecord).filter(MappingRecord.id == record_id).first()
        if not record:
            return jsonify({"status": "error", "message": "Record not found."}), 404

        status_map = {
            'APPROVE': 'APPROVED',
            'REJECT': 'REJECTED',
            'FURTHER_REVIEW': 'FURTHER_REVIEW'
        }
        record.review_status = status_map[decision]

        review = ExpertReview(
            mapping_record_id=record.id,
            reviewer_name=reviewer_name,
            reviewer_decision=decision,
            reviewer_comments=comments or f"Decision {decision} recorded by {reviewer_name}."
        )
        session.add(review)
        session.flush()

        return jsonify({
            "status": "success",
            "message": f"Expert review decision '{decision}' recorded successfully.",
            "data": {
                "record_id": record.id,
                "review_status": record.review_status,
                "review": review.to_dict()
            }
        })


# -------------------------------------------------------------
# 3. Mapping History & Audit Trail (GET /api/mapping/history)
# -------------------------------------------------------------
@api_bp.route('/mapping/history', methods=['GET'])
def get_mapping_history():
    """Returns stored mapping records for the live portal history table."""
    page = max(1, int(request.args.get('page', 1)))
    per_page = max(1, min(100, int(request.args.get('per_page', 10))))

    with get_db_session() as session:
        query = session.query(MappingRecord).order_by(desc(MappingRecord.created_date))
        total_records = query.count()
        records = query.offset((page - 1) * per_page).limit(per_page).all()

        return jsonify({
            "status": "success",
            "data": [r.to_dict() for r in records],
            "pagination": {
                "page": page,
                "per_page": per_page,
                "total_records": total_records,
                "total_pages": (total_records + per_page - 1) // per_page
            }
        })


# -------------------------------------------------------------
# 4. Single Mapping Record Details (GET /api/mapping/<record_id>)
# -------------------------------------------------------------
@api_bp.route('/mapping/<int:record_id>', methods=['GET'])
def get_mapping_details(record_id):
    """Retrieves full details of a specific record."""
    with get_db_session() as session:
        record = session.query(MappingRecord).filter(MappingRecord.id == record_id).first()
        if not record:
            return jsonify({"status": "error", "message": "Record not found"}), 404
        return jsonify({"status": "success", "data": record.to_dict()})


# -------------------------------------------------------------
# 5. Export APIs (JSON and CSV)
# -------------------------------------------------------------
@api_bp.route('/export/json/<int:record_id>', methods=['GET'])
def export_mapping_json(record_id):
    """Downloads a single mapping result as a clean, structured JSON file."""
    with get_db_session() as session:
        record = session.query(MappingRecord).filter(MappingRecord.id == record_id).first()
        if not record:
            return jsonify({"status": "error", "message": "Record not found"}), 404

        data = record.to_dict()
        data['reviews'] = [r.to_dict() for r in record.reviews]
        json_output = json.dumps(data, indent=2, ensure_ascii=False)

        return Response(
            json_output,
            mimetype="application/json; charset=utf-8",
            headers={"Content-Disposition": f"attachment;filename=namaste_mapping_{record_id}.json"}
        )


@api_bp.route('/export/csv/<int:record_id>', methods=['GET'])
def export_mapping_csv(record_id):
    """Downloads a single mapping result as CSV."""
    with get_db_session() as session:
        record = session.query(MappingRecord).filter(MappingRecord.id == record_id).first()
        if not record:
            return jsonify({"status": "error", "message": "Record not found"}), 404

        output = io.StringIO()
        writer = csv.writer(output)
        writer.writerow([
            "ID", "Original Term", "Input Language", "Suggested Matching Term",
            "NAMASTE Code", "ICD-11 TM2 Code", "Confidence Score", "Confidence Category",
            "Mapping Status", "Expert Review (%)", "Simple Explanation (EN)",
            "Simple Explanation (HI)", "Simple Explanation (MR)", "Created Date"
        ])
        writer.writerow([
            record.id,
            record.original_term,
            record.language,
            record.suggested_term.term if record.suggested_term else "N/A",
            record.suggested_term.namaste_code if record.suggested_term else "N/A",
            record.suggested_term.icd11_tm2_code if record.suggested_term else "N/A",
            f"{round(record.confidence_score * 100, 1)}%",
            record.confidence_category or "N/A",
            record.mapping_status,
            f"{round(record.expert_review_pct, 1)}%",
            record.simple_explanation_en or record.matching_explanation or "",
            record.simple_explanation_hi or "",
            record.simple_explanation_mr or "",
            record.created_date.strftime('%Y-%m-%d %H:%M:%S') if record.created_date else ""
        ])

        return Response(
            output.getvalue().encode('utf-8-sig'),
            mimetype="text/csv; charset=utf-8",
            headers={"Content-Disposition": f"attachment;filename=namaste_mapping_{record_id}.csv"}
        )


@api_bp.route('/export/history/<string:file_format>', methods=['GET'])
def export_history(file_format):
    """Exports entire mapping history to JSON or CSV."""
    with get_db_session() as session:
        records = session.query(MappingRecord).order_by(desc(MappingRecord.created_date)).all()

        if file_format.lower() == 'json':
            data = [r.to_dict() for r in records]
            return Response(
                json.dumps(data, indent=2, ensure_ascii=False),
                mimetype="application/json; charset=utf-8",
                headers={"Content-Disposition": "attachment;filename=namaste_mapping_history.json"}
            )
        elif file_format.lower() == 'csv':
            output = io.StringIO()
            writer = csv.writer(output)
            writer.writerow([
                "ID", "Original Term", "Language", "Suggested Term", "NAMASTE Code",
                "ICD-11 TM2 Code", "Confidence", "Status", "Expert Review (%)", "Created Date"
            ])
            for r in records:
                writer.writerow([
                    r.id,
                    r.original_term,
                    r.language,
                    r.suggested_term.term if r.suggested_term else "N/A",
                    r.suggested_term.namaste_code if r.suggested_term else "N/A",
                    r.suggested_term.icd11_tm2_code if r.suggested_term else "N/A",
                    f"{round(r.confidence_score * 100, 1)}%",
                    r.mapping_status,
                    f"{round(r.expert_review_pct, 1)}%",
                    r.created_date.strftime('%Y-%m-%d %H:%M:%S') if r.created_date else ""
                ])

            return Response(
                output.getvalue().encode('utf-8-sig'),
                mimetype="text/csv; charset=utf-8",
                headers={"Content-Disposition": "attachment;filename=namaste_mapping_history.csv"}
            )
        else:
            return jsonify({"status": "error", "message": "Use 'json' or 'csv'."}), 400


# -------------------------------------------------------------
# 6. Terminology Catalog List (GET /api/terminology)
# -------------------------------------------------------------
@api_bp.route('/terminology', methods=['GET'])
def get_terminology_catalog():
    """Lists standard NAMASTE & ICD-11 TM2 terminologies."""
    search_query = request.args.get('q', '').strip()
    with get_db_session() as session:
        query = session.query(TerminologyRecord)
        if search_query:
            p = f"%{search_query}%"
            query = query.filter(
                or_(
                    TerminologyRecord.term.ilike(p),
                    TerminologyRecord.term_hi.ilike(p),
                    TerminologyRecord.term_mr.ilike(p),
                    TerminologyRecord.namaste_code.ilike(p),
                    TerminologyRecord.icd11_tm2_code.ilike(p),
                    TerminologyRecord.synonyms.ilike(p)
                )
            )
        records = query.order_by(TerminologyRecord.term).all()
        return jsonify({
            "status": "success",
            "count": len(records),
            "data": [r.to_dict() for r in records]
        })


# -------------------------------------------------------------
# Doctor-assisted EMR demonstration endpoints
# -------------------------------------------------------------
@api_bp.route('/patients', methods=['GET', 'POST'])
def patients_collection():
    from database.models import Patient
    if request.method == 'POST':
        data = request.get_json(silent=True) or {}
        name = (data.get('full_name') or '').strip()
        if not name:
            return jsonify({'status': 'error', 'message': 'Patient name is required.'}), 400
        with get_db_session() as session:
            code = (data.get('patient_code') or '').strip() or f"DEMO-{datetime.utcnow().strftime('%y%m%d%H%M%S%f')[-10:]}"
            if session.query(Patient).filter_by(patient_code=code).first():
                return jsonify({'status': 'error', 'message': 'Patient ID already exists.'}), 409
            patient = Patient(patient_code=code, full_name=name,
                date_of_birth=(data.get('date_of_birth') or '').strip() or None,
                age=int(data['age']) if str(data.get('age', '')).isdigit() else None,
                gender=(data.get('gender') or '').strip() or None,
                phone=(data.get('phone') or '').strip() or None)
            session.add(patient); session.flush()
            return jsonify({'status': 'success', 'data': patient.to_dict()}), 201
    with get_db_session() as session:
        rows = session.query(Patient).order_by(Patient.created_at.desc()).limit(300).all()
        return jsonify({'status': 'success', 'data': [p.to_dict() for p in rows]})


@api_bp.route('/patients/<int:patient_id>', methods=['GET'])
def patient_detail(patient_id):
    from database.models import Patient
    with get_db_session() as session:
        patient = session.query(Patient).filter_by(id=patient_id).first()
        if not patient:
            return jsonify({'status': 'error', 'message': 'Patient not found.'}), 404
        return jsonify({'status': 'success', 'data': patient.to_dict(),
                        'visits': [v.to_dict() for v in sorted(patient.visits, key=lambda x: x.visit_date or datetime.min, reverse=True)]})


@api_bp.route('/visits', methods=['GET', 'POST'])
def visits_collection():
    from database.models import Patient, ClinicalVisit
    if request.method == 'POST':
        data = request.get_json(silent=True) or {}
        try:
            patient_id = int(data.get('patient_id'))
        except (TypeError, ValueError):
            return jsonify({'status': 'error', 'message': 'Select a patient.'}), 400
        doctor = (data.get('doctor_name') or '').strip()
        if not doctor:
            return jsonify({'status': 'error', 'message': 'Doctor name is required.'}), 400
        with get_db_session() as session:
            patient = session.query(Patient).filter_by(id=patient_id).first()
            if not patient:
                return jsonify({'status': 'error', 'message': 'Patient not found.'}), 404
            from engine.vitals import assess_blood_pressure, assess_pulse, assess_temperature
            temp = data.get('temperature_c')
            pulse = data.get('pulse_bpm')
            bp = (data.get('blood_pressure') or '').strip()
            try: temp = float(temp) if temp not in (None, '') else None
            except (TypeError, ValueError): return jsonify({'status':'error','message':'Temperature must be numeric in °C.'}), 400
            try: pulse = int(pulse) if pulse not in (None, '') else None
            except (TypeError, ValueError): return jsonify({'status':'error','message':'Pulse must be a whole number in bpm.'}), 400
            try:
                bp_assessment = assess_blood_pressure(bp)
                pulse_assessment = assess_pulse(pulse)
                temp_assessment = assess_temperature(temp)
            except ValueError as exc:
                return jsonify({'status':'error','message':str(exc)}), 400
            visit = ClinicalVisit(patient_id=patient_id, doctor_name=doctor,
                chief_complaint=(data.get('chief_complaint') or '').strip(),
                symptoms=(data.get('symptoms') or '').strip(), duration=(data.get('duration') or '').strip(),
                temperature_c=temp, blood_pressure=bp, pulse_bpm=pulse,
                medical_history=(data.get('medical_history') or '').strip(),
                examination_findings=(data.get('examination_findings') or '').strip(),
                investigations=(data.get('investigations') or '').strip(),
                provisional_diagnosis=(data.get('provisional_diagnosis') or '').strip(),
                final_diagnosis=(data.get('final_diagnosis') or '').strip(),
                treatment_plan=(data.get('treatment_plan') or '').strip())
            session.add(visit); session.flush()
            visit_data = visit.to_dict()
            visit_data['vitals_assessment'] = {'blood_pressure': bp_assessment, 'pulse': pulse_assessment, 'temperature': temp_assessment}
            return jsonify({'status': 'success', 'data': visit_data}), 201
    with get_db_session() as session:
        rows = session.query(ClinicalVisit).order_by(ClinicalVisit.visit_date.desc()).limit(300).all()
        return jsonify({'status': 'success', 'data': [v.to_dict() for v in rows]})


@api_bp.route('/visits/<int:visit_id>/map', methods=['POST'])
def map_visit_diagnosis(visit_id):
    """Map only the clinician-entered diagnosis; never infer a diagnosis from symptoms."""
    from database.models import ClinicalVisit
    data = request.get_json(silent=True) or {}
    language = (data.get('language') or 'en').strip().lower()
    with get_db_session() as session:
        visit = session.query(ClinicalVisit).filter_by(id=visit_id).first()
        if not visit:
            return jsonify({'status': 'error', 'message': 'Visit not found.'}), 404
        diagnosis = (visit.final_diagnosis or visit.provisional_diagnosis or '').strip()
        if not diagnosis:
            return jsonify({'status': 'error', 'message': 'Enter a provisional or final diagnosis before mapping.'}), 400
        result = matcher_engine.match(source_term=diagnosis, language=language,
            user_description='Doctor-entered diagnosis. Symptoms are context only; they are not used to infer a diagnosis.', session=session)
        best = result.get('best_candidate'); expl = result.get('explanation', {})
        record = MappingRecord(original_term=diagnosis, language=language,
            category=best['category'] if best else 'General AYUSH Morbidity',
            user_description=f"Visit #{visit.id}; patient {visit.patient.patient_code}. Doctor-entered diagnosis only.",
            suggested_term_id=best['id'] if best else None,
            confidence_score=result['confidence_score'],
            confidence_category=expl.get('confidence_category', 'Moderate Similarity'),
            matching_method=result['matching_method'],
            simple_explanation_en=expl.get('simple_explanation_en'),
            simple_explanation_hi=expl.get('simple_explanation_hi'),
            simple_explanation_mr=expl.get('simple_explanation_mr'),
            matching_explanation=expl.get('summary'), expert_review_pct=result.get('expert_review_pct', 0.0),
            mapping_status=result['mapping_status'],
            review_status='PENDING' if result['mapping_status'] != 'NO_SUITABLE_MATCH' else 'NONE',
            alternatives_json=json.dumps(result.get('alternatives', [])))
        session.add(record); session.flush(); visit.mapping_record_id = record.id
        return jsonify({'status': 'success', 'visit': visit.to_dict(), 'mapping': record.to_dict()})
