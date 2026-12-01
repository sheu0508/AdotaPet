from contextlib import asynccontextmanager
from pathlib import Path
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from sqlalchemy import text
from app.db.base import Base
from app.db.session import engine
from app.models import entities
from app.core.config import FRONTEND_URL, UPLOAD_DIR
from app.api.routes import auth, animals, favorites, adoptions, messages, users

@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield

app=FastAPI(title="AdotaPet API",version="2.0.0",description="API REST da Plataforma de Adoção de Animais - backend Python")
app.add_middleware(CORSMiddleware,allow_origins=[FRONTEND_URL,"http://localhost:5173"],allow_credentials=True,allow_methods=["*"],allow_headers=["*"])
app.mount("/uploads",StaticFiles(directory=str(UPLOAD_DIR)),name="uploads")

@app.get("/")
def root(): return {"message":"AdotaPet API funcionando","docs":"/docs"}
@app.get("/api/v1/health")
def health():
    with engine.connect() as conn: conn.execute(text("SELECT 1"))
    return {"success":True,"data":{"status":"ok","database":"connected"},"message":"API saudável"}

app.include_router(auth.router,prefix="/api/v1")
app.include_router(animals.router,prefix="/api/v1")
app.include_router(favorites.router,prefix="/api/v1")
app.include_router(adoptions.router,prefix="/api/v1")
app.include_router(messages.router,prefix="/api/v1")
app.include_router(users.router,prefix="/api/v1")
