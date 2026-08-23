"""
Model Registry & Audit Log Governance API Routes.
"""

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
import json
import os
from typing import List, Dict, Any
from backend.app.db.session import get_db
from backend.app.db.models import AuditLog, ModelRegistryEntry, User
from backend.app.api.auth import require_roles
from ml.imaging.xray_classifier import is_cnn_available
from ml.nlp.adverse_event_detector import is_nlp_available

router = APIRouter(prefix="/governance", tags=["Model Governance & Audit Logs"])

@router.get("/audit-logs")
def get_audit_logs(
    limit: int = 50,
    db: Session = Depends(get_db),
    _: User = Depends(require_roles("ADMIN", "ANALYST")),
) -> List[Dict[str, Any]]:
    logs = db.query(AuditLog).order_by(AuditLog.created_at.desc()).limit(limit).all()
    return [
        {
            "id": log.id,
            "user_email": log.user_email,
            "action": log.action,
            "resource": log.resource,
            "details": log.details,
            "created_at": log.created_at.strftime("%Y-%m-%d %H:%M:%S")
        }
        for log in logs
    ]

@router.get("/models")
def get_registered_models(
    _: User = Depends(require_roles("ADMIN", "ANALYST", "CLINICIAN", "RESEARCHER")),
) -> List[Dict[str, Any]]:
    def load_metadata(path: str) -> dict:
        if not os.path.exists(path):
            return {}
        try:
            with open(path, "r", encoding="utf-8") as file:
                return json.load(file)
        except (OSError, json.JSONDecodeError):
            return {}

    outbreak_meta = load_metadata("backend/ml_models/model_metadata.json")
            
    models = [
        {
            "name": "Outbreak Early-Warning Predictor",
            "version": outbreak_meta.get("version", "outbreak_rf_v1.0.0"),
            "category": "Time-Series Tabular ML",
            "algorithm": outbreak_meta.get("algorithm", "RandomForestClassifier(n_estimators=150, max_depth=6)"),
            "status": "DEMO_VALIDATION_ONLY",
            "metrics": outbreak_meta.get(
                "metrics",
                {"validation_status": "Metrics unavailable; retrain the model."},
            ),
            "feature_importance": outbreak_meta.get("feature_importances", {
                "hospital_admissions": 0.28,
                "wastewater_signal": 0.24,
                "fever_count": 0.18,
                "cough_count": 0.14
            })
        },
        {
            "name": "Chest X-Ray Model Integration Slot",
            "version": "pending-friend-model",
            "category": "Computer Vision Adapter",
            "algorithm": "No active X-ray model configured",
            "status": "MODEL_READY" if is_cnn_available() else "MODEL_PENDING_INTEGRATION",
            "metrics": {
                "validation_status": "No active X-ray model. Awaiting approved friend-model integration."
            },
            "integration_path": "backend/ml_models/friend_xray_model/"
        },
        {
            "name": "Pharmacovigilance NLP Model Integration Slot",
            "version": "pending-friend-model",
            "category": "Clinical NLP Adapter",
            "algorithm": "No active NLP model configured",
            "status": "MODEL_READY" if is_nlp_available() else "MODEL_PENDING_INTEGRATION",
            "metrics": {
                "validation_status": "No active NLP model. Awaiting approved friend-model integration."
            },
            "integration_path": "backend/ml_models/friend_nlp_model/"
        }
    ]
    return models
