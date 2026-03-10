from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_multiply_endpoint():
    payload = {"a": 4, "b": 5}
    response = client.post("/multiply", json=payload)
    assert response.status_code == 200
    assert response.json() == {"result": 20.0}
