from sqlalchemy import func
from sqlalchemy.orm import Session
from src.modules.products.model import Product
from src.modules.purchase.model import Purchase
from src.infra.ai.predictor import predict


def analyse_product(db: Session, product_id: int) -> str:
    product = db.query(Product).filter(Product.id == product_id).first()

    sales = (
        db.query(func.coalesce(func.sum(Purchase.quantity), 0))
        .filter(Purchase.product_id == product_id)
        .scalar()
    )

    return predict(float(product.price), product.quantity, sales)
