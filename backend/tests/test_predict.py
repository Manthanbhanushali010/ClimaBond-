import pytest
from fastapi.testclient import TestClient
from ..main import app

client = TestClient(app)

def test_predict_delay():
    response = client.post("/api/predict-delay", params={"milestone_id": 1})
    assert response.status_code == 200
    data = response.json()
    assert data["milestone_id"] == 1
    assert "probability" in data
    assert "predicted_duration" in data
    assert "risk_drivers" in data
