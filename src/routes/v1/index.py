from fastapi import APIRouter
from src.modules.products.controller import router as product_router
from src.modules.purchase.controller import router as purchase_router
from src.modules.statistics.controller import router as statistics_router

router = APIRouter(prefix="/api/v1")
router.include_router(product_router)
router.include_router(purchase_router)
router.include_router(statistics_router)
