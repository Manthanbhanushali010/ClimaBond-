from fastapi import APIRouter

router = APIRouter()

@router.post("/api/predict-delay")
def predict_delay(milestone_id: int):
    """
    Predicts the delay for a given milestone.
    This is a mocked endpoint.
    """
    return {
        "milestone_id": milestone_id,
        "probability": 0.75,
        "predicted_duration": 10,
        "risk_drivers": [
            {"name": "Subcontractor X Performance", "impact": 0.3},
            {"name": "Material Delivery Latency", "impact": 0.2},
            {"name": "Design Complexity", "impact": 0.15},
            {"name": "Weather Conditions", "impact": 0.05},
            {"name": "Resource Availability", "impact": 0.05},
        ],
    }
