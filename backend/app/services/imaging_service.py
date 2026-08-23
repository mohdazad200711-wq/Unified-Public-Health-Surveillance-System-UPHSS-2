"""
Imaging Service Implementation.
"""

from sqlalchemy.orm import Session
from backend.app.db.models import AuditLog
from backend.app.schemas.surveillance import ImageScreeningResponse
from ml.imaging.xray_classifier import analyze_xray

def process_xray_screening(
    image_bytes: bytes,
    filename: str,
    db: Session,
    user_email: str = "system"
) -> ImageScreeningResponse:
    result = analyze_xray(image_bytes, filename=filename)
    
    # Audit log
    audit = AuditLog(
        user_email=user_email,
        action="XRAY_SCREENING",
        resource="IMAGING_MODULE",
        details=f"Analyzed {filename}: Predicted {result['predicted_condition']} ({result['confidence_percentage']}%)"
    )
    db.add(audit)
    db.commit()
    
    return ImageScreeningResponse(**result)

