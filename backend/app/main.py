from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from app.config import settings
from app.routers import auth
import os

app = FastAPI(
    title="PlugPrazer API",
    description="Marketplace de Produtos Eróticos - Somente para maiores de 18 anos",
    version="1.0.0"
)

# CORS
origins = settings.BACKEND_CORS_ORIGINS.split(",")
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Static files
os.makedirs("/app/uploads", exist_ok=True)
app.mount("/uploads", StaticFiles(directory="/app/uploads"), name="uploads")

# Routers
app.include_router(auth.router)

@app.get("/")
def root():
    return {"message": "PlugPrazer API - 18+ Only", "docs": "/docs"}

@app.get("/health")
def health():
    return {"status": "ok"}
