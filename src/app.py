from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from src.routes.v1.index import router as apiv1

app = FastAPI(
    title="Marketplace 1.0.0",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
    allow_credentials=True,
)

app.include_router(apiv1)
