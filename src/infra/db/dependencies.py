from collections.abc import Generator
from sqlalchemy.orm import Session
from src.infra.db.session import DBSession


def get_db() -> Generator[Session, None, None]:
    db = DBSession()
    try:
        yield db
    finally:
        db.close()
