"""
Outbreak Prediction & Alerts Management API Routes.
"""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional
from backend.app.db.session import get_db
from backend.app.db.models import Prediction, Alert, AuditLog, User
from backend.app.api.auth import get_current_user, require_roles
from backend.app.schemas.surveillance import (
    OutbreakPredictRequest,
    OutbreakPredictResponse,
    AlertResponse,
    AlertUpdateStatus
)
from backend.app.services.outbreak_service import process_outbreak_prediction

router = APIRouter(prefix="/outbreak", tags=["Outbreak AI Engine"])

@router.post("/predict", response_model=OutbreakPredictResponse)
def predict_outbreak(
    req: OutbreakPredictRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles("ADMIN", "ANALYST", "CLINICIAN")),
):
    try:
        return process_outbreak_prediction(req, db, user_email=current_user.email)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Outbreak inference error: {str(e)}")

@router.get("/alerts", response_model=List[AlertResponse])
def get_alerts(
    status: Optional[str] = None,
    severity: Optional[str] = None,
    db: Session = Depends(get_db),
    _: User = Depends(get_current_user),
):
    query = db.query(Alert)
    if status and status != "ALL":
        query = query.filter(Alert.status == status)
    if severity and severity != "ALL":
        query = query.filter(Alert.severity == severity)
    return query.order_by(Alert.created_at.desc()).all()

@router.put("/alerts/{alert_id}/status", response_model=AlertResponse)
def update_alert_status(
    alert_id: int,
    status_update: AlertUpdateStatus,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles("ADMIN", "ANALYST")),
):
    alert = db.query(Alert).filter(Alert.id == alert_id).first()
    if not alert:
        raise HTTPException(status_code=404, detail="Alert not found")
        
    alert.status = status_update.status
    if status_update.reviewer_notes:
        alert.reviewer_notes = status_update.reviewer_notes
    db.commit()
    db.refresh(alert)
    
    # Audit log
    audit = AuditLog(
        user_email=current_user.email,
        action="UPDATE_ALERT_STATUS",
        resource="ALERTS",
        details=f"Alert #{alert_id} for {alert.area} changed to {status_update.status}"
    )
    db.add(audit)
    db.commit()
    
    return alert
