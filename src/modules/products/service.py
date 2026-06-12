from sqlalchemy.orm import Session
from src.modules.products.model import Product
from src.modules.products.schemas import ProductCreate


def create_product(db: Session, data: ProductCreate) -> Product:
    product = Product(**data.model_dump())
    db.add(product)
    db.commit()
    db.refresh(product)
    return product


def get_product(db: Session) -> list[Product]:
    return db.query(Product).all()
