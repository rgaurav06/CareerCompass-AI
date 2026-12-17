import os
import secrets
from dotenv import load_dotenv

load_dotenv()
DATABASE_URL = os.getenv("DATABASE_URL") or "sqlite:///./career.db"
SECRET_KEY = os.getenv("SECRET_KEY")
if os.getenv("APP_ENV") == "production":
    if not os.getenv("DATABASE_URL") or len(SECRET_KEY or "") < 32 or not os.getenv("CORS_ORIGINS"):
        raise RuntimeError("Production requires DATABASE_URL, SECRET_KEY (32+ characters) and CORS_ORIGINS")
SECRET_KEY = SECRET_KEY or secrets.token_urlsafe(48)
ALGORITHM = os.getenv("ALGORITHM", "HS256")
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "1440"))
if ACCESS_TOKEN_EXPIRE_MINUTES <= 0:
    raise ValueError("Token lifetime must be positive")
YOUTUBE_API_KEY = os.getenv("YOUTUBE_API_KEY", "")
ORIGINS = [s.strip() for s in os.getenv(
    "CORS_ORIGINS", "http://localhost:5173,http://127.0.0.1:5173"
).split(",") if s.strip()]
