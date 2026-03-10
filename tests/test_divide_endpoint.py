from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_divide_endpoint():
    payload = {"a": 10, "b": 2}
    response = client.post("/divide", json=payload)
    assert response.status_code == 200
    assert response.json() == {"result": 5.0}
