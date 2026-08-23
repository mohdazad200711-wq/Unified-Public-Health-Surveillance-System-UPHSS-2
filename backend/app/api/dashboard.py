"""
Dashboard Summary and Analytical Metrics Endpoint.
"""

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import Dict, Any, List
from backend.app.db.session import get_db
from backend.app.db.models import SurveillanceRecord, Prediction, Alert, ModelRegistryEntry, User
from backend.app.api.auth import get_current_user
from ml.imaging.xray_classifier import is_cnn_available
from ml.nlp.adverse_event_detector import is_nlp_available

router = APIRouter(prefix="/dashboard", tags=["Dashboard"])

@router.get("/summary")
def get_dashboard_summary(
    db: Session = Depends(get_db),
    _: User = Depends(get_current_user),
) -> Dict[str, Any]:
    # Active alerts
    total_alerts = db.query(Alert).count()
    pending_alerts = db.query(Alert).filter(Alert.status == "PENDING_REVIEW").count()
    critical_alerts = db.query(Alert).filter(Alert.severity == "CRITICAL", Alert.status == "PENDING_REVIEW").count()
    high_alerts = db.query(Alert).filter(Alert.severity == "HIGH", Alert.status == "PENDING_REVIEW").count()
    
    # Total surveillance data points
    total_records = db.query(SurveillanceRecord).count()
    
    # Unique zones
    zones = db.query(SurveillanceRecord.area).distinct().all()
    zone_list = [z[0] for z in zones] if zones else ["Zone-A (North)", "Zone-B (Central)", "Zone-C (East)", "Zone-D (South)", "Zone-E (West)"]
    
    # Recent predictions
    recent_preds = db.query(Prediction).order_by(Prediction.created_at.desc()).limit(6).all()
    recent_preds_data = [
        {
            "id": p.id,
            "area": p.area,
            "disease": p.disease,
            "risk_score": p.risk_score,
            "risk_level": p.risk_level,
            "model_version": p.model_version,
            "created_at": p.created_at.strftime("%Y-%m-%d %H:%M")
        }
        for p in recent_preds
    ]
    
    # Recent alerts
    recent_alerts = db.query(Alert).order_by(Alert.created_at.desc()).limit(5).all()
    recent_alerts_data = [
        {
            "id": a.id,
            "area": a.area,
            "disease": a.disease,
            "severity": a.severity,
            "message": a.message,
            "status": a.status,
            "created_at": a.created_at.strftime("%Y-%m-%d %H:%M")
        }
        for a in recent_alerts
    ]
    
    xray_ready = is_cnn_available()
    nlp_ready = is_nlp_available()
    active_models = 1 + int(xray_ready) + int(nlp_ready)
    return {
        "kpi": {
            "monitored_zones_count": len(zone_list),
            "pending_alerts_count": pending_alerts,
            "critical_risk_count": critical_alerts,
            "high_risk_count": high_alerts,
            "total_surveillance_records": total_records,
            "system_status": "OPERATIONAL" if xray_ready and nlp_ready else "PARTIALLY_OPERATIONAL",
            "active_ai_models": active_models,
            "xray_model_status": "READY" if xray_ready else "PENDING_INTEGRATION",
            "nlp_model_status": "READY" if nlp_ready else "PENDING_INTEGRATION",
        },
        "monitored_zones": zone_list,
        "recent_predictions": recent_preds_data,
        "recent_alerts": recent_alerts_data
    }
