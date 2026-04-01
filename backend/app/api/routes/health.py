import os
from fastapi import APIRouter
from sqlalchemy import text
from app.database import engine

router = APIRouter()

@router.get(
    "/",
    summary="Health check",
    description="Vérifie l'état de l'API et de la base de données. Utilisé par K8s."
)
def health_check():
    # Tester la connexion PostgreSQL
    try:
        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))
        db_status = "ok"
    except Exception as e:
        db_status = f"error: {str(e)}"

    overall = "ok" if db_status == "ok" else "degraded"

    return {
        "status": overall,
        "database": db_status,
        "environment": os.getenv("ENV", "unknown"),
        "version": "1.0.0",
    }
