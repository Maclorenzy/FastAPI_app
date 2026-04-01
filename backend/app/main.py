import os
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import engine, Base
from app.api.routes import health

# Mapping environnement → domaine
ENVIRONMENT = os.getenv("ENV", "development")
DOMAINS = {
    "development": "fastapi_dev.laurenthoarau.cloud-ip.cc",
    "staging":     "fastapi_staging.laurenthoarau.cloud-ip.cc",
    "production":  "fastapi_prod.laurenthoarau.cloud-ip.cc",
}

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Initialisation au démarrage de l'application."""
    # Créer les tables si elles n'existent pas
    Base.metadata.create_all(bind=engine)
    print(f"✅ FastAPI démarré — Environnement : {ENVIRONMENT}")
    yield
    # Nettoyage à l'arrêt (optionnel)
    print("🛑 FastAPI arrêté")

app = FastAPI(
    title=f"FastAPI Full-Stack [{ENVIRONMENT.upper()}]",
    description=f"API Backend · Déployée sur Kubernetes (K3s) · {ENVIRONMENT}",
    version="1.0.0",
    # root_path indispensable : Traefik retire /api avant d'envoyer à FastAPI
    # mais FastAPI doit savoir qu'il est sous /api pour les URLs Swagger
    root_path="/api",
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json",
    lifespan=lifespan,
)

# CORS — adapter selon l'environnement
allowed_origins = [
    f"https://{DOMAINS.get(ENVIRONMENT, '*')}",
    "http://localhost:3000",
    "http://localhost:5173",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"],
    allow_headers=["*"],
)

# Routes
app.include_router(health.router, prefix="/health", tags=["Health"])

@app.get("/", tags=["Root"])
def root():
    return {
        "message": "FastAPI Full-Stack opérationnel ✅",
        "environment": ENVIRONMENT,
        "domain": DOMAINS.get(ENVIRONMENT, "unknown"),
        "version": "1.0.0",
    }
