from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from src.infra.db.dependencies import get_db
from src.modules.products.schemas import ProductCreate, ProductResponse
from src.modules.products.service import create_product, get_product

router = APIRouter(prefix="/products", tags=["products"])


@router.post("/", response_model=ProductResponse)
def create(data: ProductCreate, db: Session = Depends(get_db)):
    return create_product(db, data)


@router.get("/", response_model=list[ProductResponse])
def list_all(db: Session = Depends(get_db)):
    return get_product(db)
