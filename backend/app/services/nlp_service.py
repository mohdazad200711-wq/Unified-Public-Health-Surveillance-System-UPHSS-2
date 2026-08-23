"""
Pharmacovigilance NLP Service Implementation.
"""

from sqlalchemy.orm import Session
from backend.app.db.models import AuditLog
from backend.app.schemas.surveillance import (
    AdverseEventAnalyzeRequest,
    AdverseEventAnalyzeResponse
)
from ml.nlp.adverse_event_detector import analyze_adverse_event_text

def process_adverse_event_nlp(
    req: AdverseEventAnalyzeRequest,
    db: Session,
    user_email: str = "system"
) -> AdverseEventAnalyzeResponse:
    result = analyze_adverse_event_text(req.text, source=req.source)
    
    # Audit log
    audit = AuditLog(
        user_email=user_email,
        action="NLP_ADVERSE_EVENT_ANALYSIS",
        resource="NLP_MODULE",
        details=f"Analyzed text from {req.source}: Drugs={result['identified_drugs']}, Events={len(result['adverse_events'])}"
    )
    db.add(audit)
    db.commit()
    
    return AdverseEventAnalyzeResponse(**result)
