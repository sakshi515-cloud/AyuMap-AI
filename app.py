"""
AI-Assisted and Explainable API for Intelligent Mapping of
NAMASTE and ICD-11 TM2 Terminologies in Indian EMR Systems
==========================================================
Flask Application Entry Point and Web UI Routing.
"""
from flask import Flask, render_template, request, redirect, url_for, send_file, abort
from config import Config
from database.db import init_db, get_db_session
from database.models import MappingRecord, Patient, ClinicalVisit
from reports.pdf_report import build_visit_pdf
from api.routes import api_bp

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # Initialize Database and Seed NAMASTE & ICD-11 TM2 Demonstration Data
    with app.app_context():
        init_db()

    # Register API Blueprint
    app.register_blueprint(api_bp)

    # Single-Page Web UI Portal Route
    @app.route('/')
    def index():
        return redirect(url_for('doctor_dashboard'))

    @app.route('/dashboard')
    def doctor_dashboard():
        with get_db_session() as session:
            stats = {
                'patients': session.query(Patient).count(),
                'visits': session.query(ClinicalVisit).count(),
                'mappings': session.query(MappingRecord).count(),
                'pending': session.query(MappingRecord).filter(MappingRecord.review_status.in_(['PENDING', 'FURTHER_REVIEW'])).count()
            }
            recent_patients = [p.to_dict() for p in session.query(Patient).order_by(Patient.created_at.desc()).limit(6).all()]
            recent_visits = [v.to_dict() for v in session.query(ClinicalVisit).order_by(ClinicalVisit.visit_date.desc()).limit(6).all()]
        return render_template('doctor_dashboard.html', stats=stats, patients=recent_patients, visits=recent_visits)

    @app.route('/reports/visit/<int:visit_id>.pdf')
    def download_visit_report(visit_id):
        # Report is built from the saved patient, clinical visit and linked mapping.
        with get_db_session() as session:
            visit = session.query(ClinicalVisit).filter(ClinicalVisit.id == visit_id).first()
            if not visit:
                abort(404, description='Clinical visit not found.')
            # Access related objects while the database session is active.
            _ = visit.patient.full_name if visit.patient else None
            mapping = session.query(MappingRecord).filter(MappingRecord.id == visit.mapping_record_id).first() if visit.mapping_record_id else None
            pdf_buffer = build_visit_pdf(visit, mapping)
            patient_code = visit.patient.patient_code if visit.patient else f'visit-{visit.id}'
            filename = f'Clinical_Report_{patient_code}_Visit_{visit.id}.pdf'
        return send_file(pdf_buffer, mimetype='application/pdf', as_attachment=True, download_name=filename)

    @app.route('/portal')
    def portal():
        initial_term = request.args.get('term', '')
        return render_template('portal.html', initial_term=initial_term)

    # Friendly redirects for legacy or direct URL navigation
    @app.route('/history')
    @app.route('/review')
    @app.route('/mapping')
    def legacy_redirects():
        return redirect(url_for('index'))

    # Single record direct view / certificate
    @app.route('/result/<int:record_id>')
    def result_page(record_id):
        with get_db_session() as session:
            record = session.query(MappingRecord).filter(MappingRecord.id == record_id).first()
            if not record:
                return redirect(url_for('index'))
            return render_template('portal.html', direct_record_id=record_id)

    return app

app = create_app()

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000, debug=True)
