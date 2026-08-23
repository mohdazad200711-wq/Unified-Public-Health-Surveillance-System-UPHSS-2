"""
Outbreak Prediction Business Logic Service.
Handles DB persistence, alert triggering, and model inference invocation.
"""

import json
from sqlalchemy.orm import Session
from datetime import datetime, timezone
from backend.app.db.models import Prediction, Alert, AuditLog
from backend.app.schemas.surveillance import OutbreakPredictRequest, OutbreakPredictResponse
from ml.outbreak.predict import predict_outbreak_risk

def process_outbreak_prediction(
    req: OutbreakPredictRequest,
    db: Session,
    user_email: str = "system"
) -> OutbreakPredictResponse:
    # 1. Run ML inference
    result = predict_outbreak_risk(
        hospital_admissions=req.hospital_admissions,
        fever_count=req.fever_count,
        cough_count=req.cough_count,
        wastewater_signal=req.wastewater_signal,
        temperature=req.temperature,
        previous_cases=req.previous_cases,
        area=req.area,
        disease=req.disease
    )
    
    # 2. Persist prediction in DB
    db_pred = Prediction(
        area=result["area"],
        disease=result["disease"],
        risk_score=result["risk_score"],
        risk_level=result["risk_level"],
        top_signals=json.dumps(result["top_signals"] if "top_signals" in result else result["top_contributing_signals"]),
        model_version=result["model_version"],
        created_at=datetime.now(timezone.utc)
    )
    db.add(db_pred)
    db.commit()
    db.refresh(db_pred)
    
    # 3. Create Alert if risk exceeds threshold
    if result["risk_level"] in ["HIGH", "CRITICAL"]:
        severity = result["risk_level"]
        signals_text = " | ".join(result.get("top_contributing_signals", []))
        alert_msg = f"Outbreak warning for {result['area']} ({result['disease']}) - Risk: {result['risk_percentage']}%. Factors: {signals_text}"
        
        db_alert = Alert(
            prediction_id=db_pred.id,
            area=result["area"],
            disease=result["disease"],
            severity=severity,
            message=alert_msg,
            status="PENDING_REVIEW",
            created_at=datetime.now(timezone.utc)
        )
        db.add(db_alert)
        db.commit()
        
    # 4. Record Audit Log
    db_audit = AuditLog(
        user_email=user_email,
        action="PREDICT_OUTBREAK",
        resource="OUTBREAK_ENGINE",
        details=f"Prediction generated for area={req.area}, risk_level={result['risk_level']}, score={result['risk_score']}"
    )
    db.add(db_audit)
    db.commit()
    
    return OutbreakPredictResponse(
        area=result["area"],
        disease=result["disease"],
        risk_score=result["risk_score"],
        risk_percentage=result["risk_percentage"],
        risk_level=result["risk_level"],
        top_contributing_signals=result.get("top_contributing_signals", []),
        model_version=result["model_version"],
        requires_human_review=result["requires_human_review"],
        prediction_id=db_pred.id,
        created_at=db_pred.created_at.isoformat()
    )
