"""Test isolation and common authenticated FastAPI client fixtures."""

import os

# Configure the database before importing application modules. The shared
# in-memory URI keeps all TestClient connections inside an isolated test DB.
os.environ["DATABASE_URL"] = "sqlite+pysqlite:///file:uphss_pytest?mode=memory&cache=shared&uri=true"

import pytest
from fastapi.testclient import TestClient

from backend.app.main import app


@pytest.fixture(scope="session")
def client():
    with TestClient(app) as test_client:
        yield test_client


@pytest.fixture(scope="session")
def auth_headers(client):
    response = client.post(
        "/api/auth/login",
        json={"email": "admin@uphss.gov", "password": "admin123"},
    )
    assert response.status_code == 200
    return {"Authorization": f"Bearer {response.json()['access_token']}"}
