"""
Medical Imaging Screening API Routes.
"""

from fastapi import APIRouter, Depends, UploadFile, File, HTTPException, status
from sqlalchemy.orm import Session
from backend.app.db.session import get_db
from backend.app.db.models import User
from backend.app.core.config import settings
from backend.app.api.auth import require_roles
from backend.app.schemas.surveillance import ImageScreeningResponse
from backend.app.services.imaging_service import process_xray_screening

router = APIRouter(prefix="/imaging", tags=["Medical Image AI Screening"])

@router.post("/xray", response_model=ImageScreeningResponse)
async def upload_and_screen_xray(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles("ADMIN", "CLINICIAN")),
):
    # Validate filename, size and decodability. MIME headers are client supplied,
    # so decoding is the final validation performed by the screening service.
    valid_exts = (".png", ".jpg", ".jpeg", ".dcm")
    if not file.filename or not file.filename.lower().endswith(valid_exts):
        raise HTTPException(status_code=400, detail="Only PNG, JPG, or DICOM radiograph image files are accepted.")
        
    try:
        content = await file.read()
        if not content:
            raise HTTPException(status_code=400, detail="The uploaded image file is empty.")
        if len(content) > settings.MAX_UPLOAD_SIZE_BYTES:
            raise HTTPException(
                status_code=status.HTTP_413_REQUEST_ENTITY_TOO_LARGE,
                detail="Radiograph exceeds the 15 MB upload limit.",
            )
        return process_xray_screening(content, file.filename, db, user_email=current_user.email)
    except HTTPException:
        raise
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    except RuntimeError as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc
    except Exception as e:
        raise HTTPException(status_code=500, detail="Image processing failed unexpectedly.") from e
