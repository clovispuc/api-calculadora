from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_sum_endpoint():
    payload = {"a": 2, "b": 3}
    response = client.post("/sum", json=payload)
    assert response.status_code == 200
    assert response.json() == {"result": 5.0}
