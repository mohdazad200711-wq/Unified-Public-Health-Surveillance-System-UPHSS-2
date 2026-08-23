"""
Pharmacovigilance NLP model adapter.

Loads the NLP engine and exposes the public interface consumed by the
backend service layer. The module is now ACTIVE — the NLP engine is fully
integrated and ready for clinical-text analysis.
"""

from typing import Any, Dict

from ml.nlp.nlp_engine import run_pipeline


MODEL_VERSION = "1.0.0-pharmacovigilance-nlp"
_ENGINE_LOADED = True  # Engine loads at import time via dictionaries


def is_nlp_available() -> bool:
    """Return True — the NLP engine is integrated and operational."""
    return _ENGINE_LOADED


def get_nlp_model_status() -> str:
    """Expose an honest status for the dashboard and governance views."""
    if _ENGINE_LOADED:
        return "ACTIVE"
    return "PENDING_FRIEND_MODEL_INTEGRATION"


def analyze_adverse_event_text(
    text: str, source: str = "Clinical Report"
) -> Dict[str, Any]:
    """
    Run the full pharmacovigilance NLP pipeline on de-identified clinical text.

    Returns a dict matching the AdverseEventAnalyzeResponse schema.
    """
    if not _ENGINE_LOADED:
        raise RuntimeError(
            "Pharmacovigilance NLP analysis is temporarily unavailable."
        )

    if not text or not text.strip():
        raise ValueError("Clinical text must not be empty.")

    return run_pipeline(text, source=source)
