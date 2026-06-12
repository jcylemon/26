from fastapi import FastAPI
from src.routes.v1.index import router as apiv1

app = FastAPI(
    title="Marketplace 1.0.0",
    version="1.0.0",
)
app.include_router(apiv1)
