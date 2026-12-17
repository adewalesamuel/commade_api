from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, registry

from . import config

hostname = config.db.get('HOSTNAME')
username = config.db.get('USERNAME')
password = config.db.get('PASSWORD')
database = config.db.get('DATABASE')
engine = create_engine(
    pool_size=100, 
    max_overflow=0,
    url = f'mysql+pymysql://{username}:{password}@{hostname}/{database}', 
    echo = True
)
mapper_registry = registry()
Base = mapper_registry.generate_base()
SessionLocal = sessionmaker(bind=engine, autocommit=False)

def get_session():
    session = SessionLocal()
    try:
        yield session
    finally:
        session.close()
