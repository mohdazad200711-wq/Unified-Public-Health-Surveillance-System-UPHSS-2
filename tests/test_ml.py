"""
Unit & Integration Tests for AI / ML Surveillance Modules.
"""

import pytest
from ml.outbreak.preprocess import engineer_features, validate_and_clean_data
from ml.outbreak.predict import predict_outbreak_risk, calculate_risk_level
from ml.imaging.xray_classifier import analyze_xray, is_cnn_available
from ml.nlp.adverse_event_detector import analyze_adverse_event_text, is_nlp_available


def test_risk_level_calibration():
    assert calculate_risk_level(0.90) == "CRITICAL"
    assert calculate_risk_level(0.60) == "HIGH"
    assert calculate_risk_level(0.35) == "MEDIUM"
    assert calculate_risk_level(0.10) == "LOW"


def test_outbreak_prediction_pipeline():
    res = predict_outbreak_risk(
        hospital_admissions=85,
        fever_count=70,
        cough_count=65,
        wastewater_signal=42.0,
        temperature=21.0,
        previous_cases=25,
        area="Zone-A",
        disease="Respiratory Infection"
    )
    assert "risk_score" in res
    assert "risk_level" in res
    assert "top_contributing_signals" in res
    assert res["risk_level"] in ["HIGH", "CRITICAL"]
    assert len(res["top_contributing_signals"]) > 0


def test_imaging_xray_slot_is_disabled_until_replacement_is_integrated():
    assert is_cnn_available() is False
    with pytest.raises(RuntimeError, match="temporarily disabled"):
        analyze_xray(b"placeholder image content", filename="test_xray.png")


# ── NLP Module Tests (NOW ACTIVE) ────────────────────────────────────────

def test_nlp_is_available():
    """NLP module should now be active since the engine is integrated."""
    assert is_nlp_available() is True


def test_nlp_simple_positive_detection():
    """Drug and adverse event should be detected from a simple clinical note."""
    result = analyze_adverse_event_text(
        "Patient was prescribed Amoxicillin 500 mg. After two days, patient developed rash and facial swelling.",
        source="Clinical Note",
    )
    assert "Amoxicillin" in result["identified_drugs"]
    assert result["total_adverse_events_count"] >= 1
    assert result["overall_severity"] in ["MILD", "MODERATE", "SEVERE", "CRITICAL"]
    assert isinstance(result["confidence_score"], float)
    assert 0.0 <= result["confidence_score"] <= 1.0
    assert isinstance(result["summary"], str)
    assert len(result["summary"]) > 0


def test_nlp_negated_event_is_excluded():
    """Negated symptoms should NOT appear in active adverse events."""
    result = analyze_adverse_event_text(
        "Patient denies nausea after taking Paracetamol 650 mg.",
        source="Patient Feedback",
    )
    assert "Paracetamol" in result["identified_drugs"]
    # Nausea is negated so should not be in active events
    active_reactions = [e["reaction"] for e in result["adverse_events"]]
    assert "nausea" not in active_reactions
    assert result["total_adverse_events_count"] == 0


def test_nlp_historical_event_is_excluded():
    """Historical/past symptoms should NOT appear in active adverse events."""
    result = analyze_adverse_event_text(
        "Patient has a history of rash last year. Currently started Metformin 500 mg. No new complaints.",
        source="Clinical Note",
    )
    assert "Metformin" in result["identified_drugs"]
    active_reactions = [e["reaction"] for e in result["adverse_events"]]
    assert "rash" not in active_reactions


def test_nlp_multi_drug_detection():
    """Multiple drugs and events should be detected from complex notes."""
    result = analyze_adverse_event_text(
        "Patient is on Ciprofloxacin 500 mg and Ibuprofen 400 mg. After three days, developed dizziness and nausea.",
        source="Clinical Note",
    )
    assert len(result["identified_drugs"]) >= 2
    assert result["total_adverse_events_count"] >= 1


def test_nlp_severe_event_triggers_signal_and_review():
    """Severe adverse events should flag a safety signal and require expert review."""
    result = analyze_adverse_event_text(
        "Patient received Ciprofloxacin 500 mg. Within 48 hours, patient experienced seizure and syncope.",
        source="Clinical Note",
    )
    assert result["overall_severity"] in ["SEVERE", "CRITICAL"]
    assert result["signal_flag"] is True
    assert result["expert_review_required"] is True


def test_nlp_no_adverse_events_in_normal_note():
    """A normal clinical note with no adverse events should return clean result."""
    result = analyze_adverse_event_text(
        "Patient started Omeprazole 20 mg for gastroesophageal reflux. Follow-up after one week. Tolerating well, no side effects reported.",
        source="Clinical Note",
    )
    assert "Omeprazole" in result["identified_drugs"]
    assert result["total_adverse_events_count"] == 0
    assert result["signal_flag"] is False


def test_nlp_empty_text_raises_error():
    """Empty text should raise ValueError."""
    with pytest.raises(ValueError, match="must not be empty"):
        analyze_adverse_event_text("")


def test_nlp_response_schema_compliance():
    """Response should match the AdverseEventAnalyzeResponse schema fields."""
    result = analyze_adverse_event_text(
        "Patient was prescribed Metformin 500 mg. After one day, patient developed nausea.",
        source="Clinical Note",
    )
    required_fields = [
        "source", "identified_drugs", "adverse_events",
        "total_adverse_events_count", "overall_severity", "signal_flag",
        "confidence_score", "expert_review_required", "summary",
    ]
    for field in required_fields:
        assert field in result, f"Missing field: {field}"
    assert isinstance(result["identified_drugs"], list)
    assert isinstance(result["adverse_events"], list)
    assert isinstance(result["signal_flag"], bool)
    assert isinstance(result["expert_review_required"], bool)
