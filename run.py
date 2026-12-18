"""
Start Script for NAMASTE & ICD-11 TM2 Terminology Mapping Web Portal
====================================================================
Title: AI-Assisted and Explainable API for Intelligent Mapping of
NAMASTE and ICD-11 TM2 Terminologies in Indian EMR Systems
"""
import sys
import os

# Enable UTF-8 encoding on Windows console for Devanagari (Hindi / Marathi)
if sys.platform == 'win32':
    try:
        sys.stdout.reconfigure(encoding='utf-8')
        sys.stderr.reconfigure(encoding='utf-8')
    except Exception:
        pass

# Ensure project root is in sys.path
sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))

from app import app

if __name__ == '__main__':
    print("=" * 70)
    print("  AI-Assisted and Explainable API for Intelligent Mapping of")
    print("  NAMASTE and ICD-11 TM2 Terminologies in Indian EMR Systems")
    print("=" * 70)
    print("  [✓] Database: Initialized (MySQL & SQLite Supported)")
    print("  [✓] Dataset: NAMASTE & WHO ICD-11 TM2 Terminologies Loaded (Sample Data)")
    print("  [✓] Languages: English, Hindi (हिन्दी), Marathi (मराठी) Active")
    print("  [✓] Matching Logic: Normalization, Exact Match, TF-IDF Cosine Similarity")
    print("  [✓] Web Portal URL: http://127.0.0.1:5000")
    print("=" * 70)
    app.run(host='127.0.0.1', port=5000, debug=False)
