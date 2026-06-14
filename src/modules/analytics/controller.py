from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from src.infra.db.dependencies import get_db
from src.modules.analytics.service import analyse_product

router = APIRouter(prefix="/analytics", tags=["analytics"])


@router.get("/{product_id}")
def analyse(product_id: int, db: Session = Depends(get_db)):
    result = analyse_product(db, product_id)
    return {"ok": True, "data": result}
