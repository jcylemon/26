from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from src.constants import DB_CONN

DBEngine = create_engine(
    DB_CONN,
    pool_pre_ping=True,
    pool_size=10,
    max_overflow=20,
)

DBSession = sessionmaker(bind=DBEngine, autoflush=False, autocommit=False)
