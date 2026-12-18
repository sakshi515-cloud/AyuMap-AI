import sys
import os

# Enable UTF-8 encoding for Windows console to handle Hindi & Marathi Devanagari
if sys.platform == 'win32':
    try:
        sys.stdout.reconfigure(encoding='utf-8')
        sys.stderr.reconfigure(encoding='utf-8')
    except Exception:
        pass

# Add root directory to sys.path
sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))

from app import app
from database.db import get_db_session
from database.models import TerminologyRecord, MappingRecord

def run_tests():
    print("=" * 65)
    print("  RUNNING NAMASTE & ICD-11 TM2 PORTAL VERIFICATION SUITE")
    print("=" * 65)
    client = app.test_client()

    # 1. Test Portal HTML Home Route
    res = client.get('/portal')
    assert res.status_code == 200, f"Portal failed: {res.status_code}"
    html = res.get_data(as_text=True)
    assert "AI-Assisted and Explainable API for Intelligent Mapping of NAMASTE and ICD-11 TM2" in html
    assert "NAMASTE" in html
    assert 'id="input-language-select"' in html
    assert all(f'value="{code}"' in html for code in ['hi','mr','pa','gu','ta','or'])
    assert 'lang-selector-btn' not in html
    assert 'Temperature (°C)' in client.get('/dashboard').get_data(as_text=True)
    print("[PASS] 1. Main Portal HTML Route: OK (200) - Single multilingual selector verified")

    # 2. Test Master Terminology Catalog in Database
    with get_db_session() as session:
        term_count = session.query(TerminologyRecord).count()
        assert term_count >= 25, f"Expected at least 25 terms, found {term_count}"
        sample = session.query(TerminologyRecord).filter(TerminologyRecord.namaste_code == 'NAM-AYU-0104').first()
        assert sample is not None, "NAM-AYU-0104 (Madhumeha) missing!"
        assert sample.icd11_tm2_code == 'TM2-DD50'
        print(f"[PASS] 2. Master Database: OK - {term_count} NAMASTE & ICD-11 TM2 Records Verified")

    # 3. Test Mapping API with English Input: "Madhumeha"
    res = client.post('/api/mapping', json={'term': 'Madhumeha', 'language': 'en'})
    assert res.status_code == 201
    data_en = res.get_json()['data']
    assert data_en['mapping_status'] == 'POSSIBLE_MATCH_FOUND'
    assert data_en['suggested_term']['namaste_code'] == 'NAM-AYU-0104'
    assert data_en['suggested_term']['icd11_tm2_code'] == 'TM2-DD50'
    assert data_en['confidence_score'] >= 0.85
    rec_id = data_en['id']
    print(f"[PASS] 3. English Input Mapping: OK - 'Madhumeha' -> NAMASTE: {data_en['suggested_term']['namaste_code']} (Score: {data_en['confidence_percentage']})")

    # 4. Test Multilingual Mapping with Hindi Devanagari Input: "मधुमेह"
    res_hi = client.post('/api/mapping', json={'term': 'मधुमेह', 'language': 'hi'})
    assert res_hi.status_code == 201
    data_hi = res_hi.get_json()['data']
    assert data_hi['mapping_status'] == 'POSSIBLE_MATCH_FOUND'
    assert data_hi['suggested_term']['namaste_code'] == 'NAM-AYU-0104'
    assert data_hi['simple_explanation_hi'] is not None
    print(f"[PASS] 4. Hindi Input Mapping: OK - 'मधुमेह' -> NAMASTE: {data_hi['suggested_term']['namaste_code']} (Hindi Expl: {data_hi['simple_explanation_hi'][:40]}...)")

    # 5. Test Multilingual Mapping with Marathi Devanagari Input: "ताप"
    res_mr = client.post('/api/mapping', json={'term': 'ताप', 'language': 'mr'})
    assert res_mr.status_code == 201
    data_mr = res_mr.get_json()['data']
    assert data_mr['mapping_status'] == 'POSSIBLE_MATCH_FOUND'
    assert data_mr['suggested_term']['namaste_code'] == 'NAM-AYU-0012' # Jvara
    assert data_mr['simple_explanation_mr'] is not None
    print(f"[PASS] 5. Marathi Input Mapping: OK - 'ताप' -> Jvara (NAM-AYU-0012 / TM2-AA10) (Marathi Expl: {data_mr['simple_explanation_mr'][:40]}...)")

    # 6. Test Mapping API with Ambiguous Term (Requires Expert Review - Orange)
    res_rev = client.post('/api/mapping', json={'term': 'सांधेदुखी', 'language': 'mr'})
    assert res_rev.status_code == 201
    data_rev = res_rev.get_json()['data']
    assert data_rev['mapping_status'] == 'REQUIRES_EXPERT_REVIEW'
    assert 'expert_review_percentage' in data_rev
    rev_id = data_rev['id']
    print(f"[PASS] 6. Review Required Flagging: OK - 'सांधेदुखी' -> Status: {data_rev['mapping_status']} (Expert Review: {data_rev['expert_review_percentage']})")

    # 7. Test Mapping API with Unmatched Term (Red)
    res_un = client.post('/api/mapping', json={'term': 'Zyxorid-99 non-existent disease', 'language': 'en'})
    assert res_un.status_code == 201
    data_un = res_un.get_json()['data']
    assert data_un['mapping_status'] == 'NO_SUITABLE_MATCH'
    assert data_un['suggested_term'] is None
    assert data_un['confidence_score'] < 0.50
    assert 'expert_review_percentage' in data_un
    print(f"[PASS] 7. Unmatched Term Handling: OK - Status: {data_un['mapping_status']} (Expert Review: {data_un['expert_review_percentage']})")

    # 8. Test Expert Review Metric in Percentages
    assert 'expert_review_percentage' in data_en
    en_rev_val = float(data_en['expert_review_percentage'].replace('%', ''))
    rev_val = float(data_rev['expert_review_percentage'].replace('%', ''))
    assert en_rev_val < 20.0, f"Expected low review requirement for strong match, got {en_rev_val}%"
    assert rev_val >= 70.0, f"Expected high review requirement for ambiguous term, got {rev_val}%"
    print(f"[PASS] 8. Expert Review Metric: OK - Automated Percentage Verified (Strong: {en_rev_val}%, Ambiguous: {rev_val}%)")

    # 9. Test Result Export Endpoints (JSON & CSV)
    res_json = client.get(f'/api/export/json/{rec_id}')
    assert res_json.status_code == 200
    assert 'NAM-AYU-0104' in res_json.get_data(as_text=True)

    res_csv = client.get(f'/api/export/csv/{rec_id}')
    assert res_csv.status_code == 200
    assert 'NAM-AYU-0104' in res_csv.get_data(as_text=True)
    print(f"[PASS] 9. Export Verification: OK - JSON & CSV downloads validated for Record #{rec_id}")

    # 10. Test Audit History API
    res_hist = client.get('/api/mapping/history?page=1&per_page=5')
    assert res_hist.status_code == 200
    hist_json = res_hist.get_json()
    assert hist_json['pagination']['total_records'] >= 5
    print(f"[PASS] 10. Audit Trail History: OK - {hist_json['pagination']['total_records']} audit records actively tracked")

    print("=" * 65)
    print("  ALL 10 VERIFICATION TESTS PASSED SUCCESSFULLY!")
    print("=" * 65)

if __name__ == '__main__':
    run_tests()
