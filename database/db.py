from contextlib import contextmanager
from sqlalchemy import create_engine, inspect, text
from sqlalchemy.orm import sessionmaker, scoped_session
from config import Config
from database.models import Base

# Engine configuration
engine_kwargs = {}
if Config.DB_TYPE == 'sqlite':
    engine_kwargs['connect_args'] = {'check_same_thread': False}
else:
    engine_kwargs['pool_recycle'] = 3600
    engine_kwargs['pool_pre_ping'] = True

engine = create_engine(Config.SQLALCHEMY_DATABASE_URI, **engine_kwargs)
session_factory = sessionmaker(bind=engine)
Session = scoped_session(session_factory)

@contextmanager
def get_db_session():
    """Context manager for handling database sessions cleanly."""
    session = Session()
    try:
        yield session
        session.commit()
    except Exception:
        session.rollback()
        raise
    finally:
        session.close()

def init_db():
    """Initializes tables and seeds initial demonstration data if empty."""
    from database.seed_data import seed_database
    Base.metadata.create_all(bind=engine)
    # Safe additive migration: keep the legacy Fahrenheit column and add Celsius.
    columns = {col['name'] for col in inspect(engine).get_columns('clinical_visits')}
    if 'temperature_c' not in columns:
        with engine.begin() as conn:
            conn.execute(text('ALTER TABLE clinical_visits ADD COLUMN temperature_c FLOAT'))
    seed_database()

