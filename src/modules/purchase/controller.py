from fastapi import APIRouter, Depends, HTTPException
from src.infra.db.dependencies import get_db
from sqlalchemy.orm import Session
from src.modules.products.model import Product
from src.modules.purchase.model import Purchase

router = APIRouter(prefix="/purchase", tags=["purchase"])


@router.post("/buy")
def buy_product(product_id: int, quantity: int, db: Session = Depends(get_db)):
    product = db.query(Product).filter(Product.id == product_id).first()

    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    if product.quantity < quantity:
        raise HTTPException(status_code=400, detail="Not enough found")

    product.quantity -= quantity

    purchase = Purchase(
        product_id=product_id,
        quantity=quantity,
    )

    db.add(purchase)
    db.commit()

    return {"ok": True}
