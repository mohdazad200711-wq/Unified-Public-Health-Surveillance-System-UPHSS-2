"""
Surveillance, Outbreak, Imaging, NLP and Alert Pydantic Schemas.
"""

from pydantic import BaseModel, Field, ConfigDict
from typing import List, Optional, Dict, Any
from datetime import datetime

# Surveillance Schemas
class SurveillanceRecordCreate(BaseModel):
    date: str
    area: str
    disease: str = "Respiratory Infection (ILI)"
    hospital_admissions: int = Field(..., ge=0)
    fever_count: int = Field(..., ge=0)
    cough_count: int = Field(..., ge=0)
    wastewater_signal: float = Field(..., ge=0.0)
    temperature: float = 22.0
    previous_cases: int = Field(0, ge=0)
    outbreak_flag: int = 0

class SurveillanceRecordResponse(SurveillanceRecordCreate):
    model_config = ConfigDict(from_attributes=True)

    id: int
    created_at: datetime

# Outbreak Prediction Schemas
class OutbreakPredictRequest(BaseModel):
    area: str = "Zone-A (North)"
    disease: str = "Respiratory Infection"
    hospital_admissions: int = Field(..., ge=0)
    fever_count: int = Field(..., ge=0)
    cough_count: int = Field(..., ge=0)
    wastewater_signal: float = Field(..., ge=0.0)
    temperature: float = 24.0
    previous_cases: int = Field(20, ge=0)

class OutbreakPredictResponse(BaseModel):
    area: str
    disease: str
    risk_score: float
    risk_percentage: float
    risk_level: str
    top_contributing_signals: List[str]
    model_version: str
    requires_human_review: bool
    prediction_id: Optional[int] = None
    created_at: Optional[str] = None

# Alert Schemas
class AlertResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    prediction_id: Optional[int]
    area: str
    disease: str
    severity: str
    message: str
    status: str
    reviewer_notes: Optional[str]
    created_at: datetime

class AlertUpdateStatus(BaseModel):
    status: str # ACKNOWLEDGED, RESOLVED, DISMISSED
    reviewer_notes: Optional[str] = None

# Imaging Schemas
class ImageScreeningResponse(BaseModel):
    filename: str
    predicted_condition: str
    confidence_percentage: float
    probabilities: Dict[str, float]
    uncertainty_index: float
    triage_category: str
    review_urgency: str
    inference_method: str
    radiological_findings: List[str]
    safety_disclaimer: str

# NLP Schemas
class AdverseEventAnalyzeRequest(BaseModel):
    text: str = Field(..., min_length=5)
    source: Optional[str] = "Clinical Note"

class AdverseEventReaction(BaseModel):
    reaction: str
    severity: str

class AdverseEventAnalyzeResponse(BaseModel):
    source: str
    identified_drugs: List[str]
    adverse_events: List[AdverseEventReaction]
    total_adverse_events_count: int
    overall_severity: str
    signal_flag: bool
    confidence_score: float
    expert_review_required: bool
    summary: str
