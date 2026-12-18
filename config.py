import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY', 'medimap-ai-healthcare-secret-2026')
    
    # Database Configuration:
    # Supports MySQL or SQLite. Defaults to local SQLite file for zero-config demonstration.
    # Set DB_TYPE='mysql' and provide MySQL credentials in environment variables to connect MySQL.
    DB_TYPE = os.environ.get('DB_TYPE', 'sqlite').lower()
    
    if DB_TYPE == 'mysql':
        MYSQL_USER = os.environ.get('MYSQL_USER', 'root')
        MYSQL_PASSWORD = os.environ.get('MYSQL_PASSWORD', '')
        MYSQL_HOST = os.environ.get('MYSQL_HOST', 'localhost')
        MYSQL_PORT = os.environ.get('MYSQL_PORT', '3306')
        MYSQL_DB = os.environ.get('MYSQL_DB', 'medical_terminology_db')
        SQLALCHEMY_DATABASE_URI = f"mysql+pymysql://{MYSQL_USER}:{MYSQL_PASSWORD}@{MYSQL_HOST}:{MYSQL_PORT}/{MYSQL_DB}"
    else:
        DB_PATH = BASE_DIR / 'database' / 'medical_terms.db'
        SQLALCHEMY_DATABASE_URI = f"sqlite:///{DB_PATH}"

    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # Engine Matching Thresholds
    THRESHOLD_STRONG_MATCH = 0.80   # >= 80% is Strong Candidate Match (Green)
    THRESHOLD_REVIEW_REQUIRED = 0.45 # 45% - 79% requires Expert Review (Orange)
    # < 45% is Unmatched (Red)
    
    # Pagination
    ITEMS_PER_PAGE = 10

