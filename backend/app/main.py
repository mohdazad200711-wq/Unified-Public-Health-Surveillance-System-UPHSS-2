"""
Main FastAPI Application Entry Point for Unified Public Health Surveillance System (UPHSS).
"""

import os
import pandas as pd
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.app.core.config import settings
from backend.app.db.session import engine, Base, SessionLocal
from backend.app.db.models import User, SurveillanceRecord, ModelRegistryEntry, Alert
from backend.app.core.security import get_password_hash
from backend.app.api import auth, dashboard, surveillance, outbreak, imaging, nlp, audit

# Initialize DB tables
Base.metadata.create_all(bind=engine)

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Seed default admin user, initial surveillance records, and demo alerts if database is fresh."""
    db = SessionLocal()
    try:
        # 1. Seed Admin User. Each seed stage has its own rollback so one
        # failure never leaves a fresh demo with an empty dashboard.
        admin_user = db.query(User).filter(User.email == settings.DEMO_ADMIN_EMAIL).first()
        if not admin_user:
            admin_user = User(
                name="Dr. Shiyan (Chief Epidemiologist)",
                email=settings.DEMO_ADMIN_EMAIL,
                password_hash=get_password_hash(settings.DEMO_ADMIN_PASSWORD),
                role="ADMIN"
            )
            db.add(admin_user)
            db.commit()
            print(f"[UPHSS] Seeded default administrator account: {settings.DEMO_ADMIN_EMAIL}")
    except Exception as e:
        db.rollback()
        print(f"[UPHSS] Admin seed warning: {e}")

    try:

        # 2. Seed Surveillance Records from CSV if table is empty
        rec_count = db.query(SurveillanceRecord).count()
        if rec_count == 0 and os.path.exists("data/raw/surveillance_data.csv"):
            df = pd.read_csv("data/raw/surveillance_data.csv")
            for _, row in df.iterrows():
                rec = SurveillanceRecord(
                    date=str(row["date"]),
                    area=str(row["area"]),
                    disease=str(row.get("disease", "Respiratory Infection (ILI)")),
                    hospital_admissions=int(row["hospital_admissions"]),
                    fever_count=int(row["fever_count"]),
                    cough_count=int(row["cough_count"]),
                    wastewater_signal=float(row["wastewater_signal"]),
                    temperature=float(row.get("temperature", 22.0)),
                    previous_cases=int(row.get("previous_cases", 0)),
                    outbreak_flag=int(row.get("outbreak", 0))
                )
                db.add(rec)
            db.commit()
            print(f"[UPHSS] Seeded {len(df)} initial surveillance records into SQL DB.")
            
        # 3. Seed Starter Active Alerts
        alert_count = db.query(Alert).count()
        if alert_count == 0:
            sample_alerts = [
                Alert(
                    area="Zone-A (North)",
                    disease="Respiratory Infection (ILI)",
                    severity="HIGH",
                    message="Admissions increased 64% over previous week. Wastewater viral load index reached 38.5 units. Human verification suggested.",
                    status="PENDING_REVIEW"
                ),
                Alert(
                    area="Zone-C (East)",
                    disease="Respiratory Infection (ILI)",
                    severity="CRITICAL",
                    message="Sudden convergence of acute fever reports (82 cases) and sharp wastewater spike. Priority field inspection recommended.",
                    status="PENDING_REVIEW"
                ),
                Alert(
                    area="Zone-B (Central)",
                    disease="Respiratory Infection (ILI)",
                    severity="MEDIUM",
                    message="Mild upward trend in pediatric cough admissions. Continue routine monitoring.",
                    status="ACKNOWLEDGED",
                    reviewer_notes="Monitored by Dr. Roy. Clinics notified to submit daily logs."
                )
            ]
            db.add_all(sample_alerts)
            db.commit()
            print("[UPHSS] Seeded baseline epidemiological review alerts.")
            
    except Exception as e:
        db.rollback()
        print(f"[UPHSS] Data seed warning: {e}")
    finally:
        db.close()

    yield  # Application runs here

app = FastAPI(
    title=settings.PROJECT_NAME,
    description="Centralized AI-Assisted Platform for Outbreak Prediction, X-Ray Model Integration & NLP Model Integration.",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
    lifespan=lifespan
)

# CORS middleware for frontend communication
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.BACKEND_CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include API routers
app.include_router(auth.router, prefix=settings.API_V1_STR)
app.include_router(dashboard.router, prefix=settings.API_V1_STR)
app.include_router(surveillance.router, prefix=settings.API_V1_STR)
app.include_router(outbreak.router, prefix=settings.API_V1_STR)
app.include_router(imaging.router, prefix=settings.API_V1_STR)
app.include_router(nlp.router, prefix=settings.API_V1_STR)
app.include_router(audit.router, prefix=settings.API_V1_STR)

@app.get("/")
def root():
    return {
        "system": "Unified Public Health Surveillance System (UPHSS)",
        "status": "ONLINE",
        "documentation": "/docs",
        "api_v1": settings.API_V1_STR
    }
