from fastapi.testclient import TestClient
from app import app

client = TestClient(app)

def test_read_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["estado"] == "activo"

def test_sumar():
    response = client.get("/suma/4/6")
    assert response.status_code == 200
    assert response.json() == {"resultado": 10}
    