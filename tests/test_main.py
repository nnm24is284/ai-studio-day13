
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

API_KEY = "dev-secret-key"


def test_health():

    response = client.get("/health")

    assert response.status_code == 200

    assert response.json() == {
        "status": "healthy"
    }


def test_ask():

    response = client.post(
        "/ask",
        headers={"X-API-Key": API_KEY},
        json={"question": "What is FastAPI?"}
    )

    assert response.status_code == 200


def test_invalid_api_key():

    response = client.post(
        "/ask",
        headers={"X-API-Key": "wrong-key"},
        json={"question": "What is FastAPI?"}
    )

    assert response.status_code == 401
