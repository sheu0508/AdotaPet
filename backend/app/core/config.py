import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]
UPLOAD_DIR = BASE_DIR / "uploads"
ANIMAL_UPLOAD_DIR = UPLOAD_DIR / "animals"
AVATAR_UPLOAD_DIR = UPLOAD_DIR / "avatars"
ANIMAL_UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
AVATAR_UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

DATABASE_URL = os.getenv("DATABASE_URL", "postgresql+psycopg://postgres:postgres@localhost:5432/adotapet")
JWT_SECRET = os.getenv("JWT_SECRET", "dev-secret-change-me")
JWT_EXPIRE_MINUTES = int(os.getenv("JWT_EXPIRE_MINUTES", "120"))
PORT = int(os.getenv("PORT", "3333"))
FRONTEND_URL = os.getenv("FRONTEND_URL", "http://localhost:5173")
