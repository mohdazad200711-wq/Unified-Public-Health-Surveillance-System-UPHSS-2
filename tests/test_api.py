"""
FastAPI Backend Integration and Endpoint Tests.
"""

def test_root_endpoint(client):
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "ONLINE"

def test_dashboard_summary(client, auth_headers):
    response = client.get("/api/dashboard/summary", headers=auth_headers)
    assert response.status_code == 200
    data = response.json()
    assert "kpi" in data
    assert "monitored_zones" in data
    assert data["kpi"]["active_ai_models"] >= 1
    assert data["kpi"]["xray_model_status"] == "PENDING_INTEGRATION"
    # NLP model is now active
    assert data["kpi"]["nlp_model_status"] == "READY"

def test_surveillance_trends(client, auth_headers):
    response = client.get("/api/surveillance/trends?area=All", headers=auth_headers)
    assert response.status_code == 200
    data = response.json()
    assert "data" in data

def test_outbreak_prediction_api(client, auth_headers):
    payload = {
        "area": "Zone-A (North)",
        "disease": "Respiratory Infection",
        "hospital_admissions": 80,
        "fever_count": 65,
        "cough_count": 55,
        "wastewater_signal": 35.0,
        "temperature": 22.5,
        "previous_cases": 30
    }
    response = client.post("/api/outbreak/predict", json=payload, headers=auth_headers)
    assert response.status_code == 200
    data = response.json()
    assert data["risk_level"] in ["LOW", "MEDIUM", "HIGH", "CRITICAL"]
    assert "top_contributing_signals" in data

def test_nlp_adverse_event_api_is_active(client, auth_headers):
    """NLP endpoint should now return 200 with valid analysis results."""
    payload = {
        "text": "Following Metformin 500 mg treatment, patient exhibited nausea and dizziness after two days.",
        "source": "Hospital Log"
    }
    response = client.post("/api/nlp/adverse-event", json=payload, headers=auth_headers)
    assert response.status_code == 200, response.text
    data = response.json()
    assert "identified_drugs" in data
    assert "adverse_events" in data
    assert "summary" in data

def test_governance_models_api(client, auth_headers):
    response = client.get("/api/governance/models", headers=auth_headers)
    assert response.status_code == 200
    data = response.json()
    assert len(data) >= 3
    xray_entry = next(model for model in data if model["name"] == "Chest X-Ray Model Integration Slot")
    assert xray_entry["status"] == "MODEL_PENDING_INTEGRATION"
    nlp_entry = next(model for model in data if model["name"] == "Pharmacovigilance NLP Model Integration Slot")
    assert nlp_entry["status"] == "MODEL_READY"


def test_xray_screening_api_is_disabled_pending_friend_model(client, auth_headers):
    response = client.post(
        "/api/imaging/xray",
        headers=auth_headers,
        files={"file": ("screening.png", b"placeholder image content", "image/png")},
    )

    assert response.status_code == 503, response.text
    assert "temporarily disabled" in response.json()["detail"]


def test_protected_api_rejects_anonymous_requests(client):
    response = client.get("/api/dashboard/summary")
    assert response.status_code == 401
