"""
Pharmacovigilance NLP Model Integration API Routes.
"""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from backend.app.db.session import get_db
from backend.app.db.models import User
from backend.app.api.auth import require_roles
from backend.app.schemas.surveillance import AdverseEventAnalyzeRequest, AdverseEventAnalyzeResponse
from backend.app.services.nlp_service import process_adverse_event_nlp

router = APIRouter(prefix="/nlp", tags=["Pharmacovigilance NLP"])

@router.post("/adverse-event", response_model=AdverseEventAnalyzeResponse)
def analyze_adverse_event(
    req: AdverseEventAnalyzeRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles("ADMIN", "ANALYST", "CLINICIAN", "RESEARCHER")),
):
    try:
        return process_adverse_event_nlp(req, db, user_email=current_user.email)
    except RuntimeError as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc
    except Exception as e:
        raise HTTPException(status_code=500, detail="NLP analysis failed unexpectedly.") from e
