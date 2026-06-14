import numpy as np
from sqlalchemy import func
from sqlalchemy.orm import Session
from numpy.typing import NDArray
from src.modules.products.model import Product
from src.modules.purchase.model import Purchase
from typing import Tuple


def build_dataset(db: Session) -> Tuple[NDArray[np.float32], NDArray[np.int32]]:
    rows = (
        db.query(
            Product.id,
            Product.price,
            Product.quantity,
            func.coalesce(func.sum(Purchase.quantity), 0).label("sales"),
        )
        .outerjoin(Purchase, Purchase.product_id == Product.id)
        .group_by(Product.id, Product.price, Product.quantity)
        .all()
    )

    X = []
    y = []

    for _, price, stock, sales in rows:
        X.append(
            [
                float(price),
                float(stock),
                float(sales),
            ]
        )

        if sales < 10:
            y.append(0)
        elif sales < 50:
            y.append(1)
        else:
            y.append(2)

        return (
            np.array(X, dtype=np.float32),
            np.array(y, dtype=np.int32),
        )
