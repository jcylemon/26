from sqlalchemy import func
from sqlalchemy.orm import Session
from src.modules.products.model import Product
from src.modules.purchase.model import Purchase
from src.infra.ai.client import ai_client


def get_statistics(db: Session):
    result = (
        db.query(Product.category, func.sum(Product.price * Purchase.quantity))
        .join(Purchase, Purchase.product_id == Product.id)
        .group_by(Product.category)
        .all()
    )

    total = 0
    by_category = []

    for category, amount in result:
        amount = float(amount)
        total += amount
        by_category.append(
            {
                "category": category,
                "total": amount,
            }
        )

    ai_analysis = ai_client.analyze_expenses(total)

    return {
        "by_category": by_category,
        "total": total,
        "ai_analysis": ai_analysis,
    }
