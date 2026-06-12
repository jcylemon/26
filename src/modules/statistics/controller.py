from fastapi import APIRouter, Depends
from src.infra.db.dependencies import get_db
from sqlalchemy.orm import Session
from src.modules.statistics.service import get_statistics

router = APIRouter(prefix="/statistics", tags=["statistics"])


@router.get("/")
def stats(db: Session = Depends(get_db)):
    return get_statistics(db)
