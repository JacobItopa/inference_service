from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_predict_valid_request():
    response = client.post("/predict", json={"key": "value"})
    assert response.status_code == 200
    
    data = response.json()
    assert "prediction" in data
    assert data["prediction"] in [0, 1]

def test_predict_invalid_data():
    # Sending an array instead of a dictionary should fail validation (422)
    response = client.post("/predict", json=["not a dictionary"])
    assert response.status_code == 422
