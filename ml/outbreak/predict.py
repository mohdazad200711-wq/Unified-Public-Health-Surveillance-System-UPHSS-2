"""
Outbreak Inference & Explainable Risk Scoring Service.
Computes risk probabilities, determines alert severities, and extracts top contributing drivers.
"""

import os
import joblib
import pandas as pd
import numpy as np
from typing import Dict, Any, List
from ml.outbreak.preprocess import FEATURE_COLUMNS

def load_outbreak_artifact(model_path: str = "backend/ml_models/outbreak_model.joblib"):
    if not os.path.exists(model_path):
        raise FileNotFoundError(f"Model artifact not found at {model_path}. Run train.py first.")
    return joblib.load(model_path)

def calculate_risk_level(probability: float) -> str:
    """Categorize probability score into actionable health risk tiers."""
    if probability >= 0.75:
        return "CRITICAL"
    elif probability >= 0.50:
        return "HIGH"
    elif probability >= 0.25:
        return "MEDIUM"
    return "LOW"

def predict_outbreak_risk(
    hospital_admissions: int,
    fever_count: int,
    cough_count: int,
    wastewater_signal: float,
    temperature: float = 24.0,
    previous_cases: int = 20,
    area: str = "Zone-A",
    disease: str = "Respiratory Infection",
    model_artifact: dict = None
) -> Dict[str, Any]:
    """Calculate single-point outbreak risk with top contributing explainability signals."""
    if model_artifact is None:
        model_artifact = load_outbreak_artifact()
        
    model = model_artifact["model"]
    
    # Feature engineering for this instance
    prev = max(1, previous_cases)
    growth_rate = ((hospital_admissions - previous_cases) / prev)
    symptom_total = fever_count + cough_count
    symptom_ratio = symptom_total / max(1, hospital_admissions)
    fever_cough = fever_count / max(1, cough_count)
    ww_adm_ratio = wastewater_signal / max(1, hospital_admissions)
    
    row_data = {
        "hospital_admissions": [hospital_admissions],
        "fever_count": [fever_count],
        "cough_count": [cough_count],
        "wastewater_signal": [wastewater_signal],
        "temperature": [temperature],
        "previous_cases": [previous_cases],
        "admissions_growth_rate": [np.clip(growth_rate, -2.0, 5.0)],
        "symptom_total": [symptom_total],
        "symptom_to_admission_ratio": [np.clip(symptom_ratio, 0.0, 10.0)],
        "fever_cough_ratio": [np.clip(fever_cough, 0.0, 5.0)],
        "wastewater_to_admission_ratio": [np.clip(ww_adm_ratio, 0.0, 5.0)]
    }
    
    df_instance = pd.DataFrame(row_data)[FEATURE_COLUMNS]
    
    # Probabilities
    probs = model.predict_proba(df_instance)[0]
    outbreak_prob = float(probs[1]) if len(probs) > 1 else float(probs[0])
    risk_level = calculate_risk_level(outbreak_prob)
    
    # Explainable drivers
    top_signals = []
    if growth_rate > 0.3:
        top_signals.append(f"Admissions increased by {growth_rate*100:.1f}% compared to prior period")
    if wastewater_signal > 20:
        top_signals.append(f"Wastewater viral load elevated ({wastewater_signal} units)")
    if fever_count > 35:
        top_signals.append(f"High localized fever symptom velocity ({fever_count} cases)")
    if cough_count > 30:
        top_signals.append(f"High cough symptom reports ({cough_count} cases)")
        
    if not top_signals:
        top_signals.append("Epidemiological indicators within baseline normal thresholds")
        
    return {
        "area": area,
        "disease": disease,
        "risk_score": round(outbreak_prob, 4),
        "risk_percentage": round(outbreak_prob * 100, 1),
        "risk_level": risk_level,
        "top_contributing_signals": top_signals,
        "model_version": model_artifact.get("model_version", "outbreak_v1"),
        "requires_human_review": risk_level in ["HIGH", "CRITICAL"]
    }
