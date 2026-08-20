from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_root():
    response = client.get("/")
    assert response.status_code == 200


def test_invalid_url():
    response = client.post(
        "/shorten",
        json={"url": "hello"}
    )

    assert response.status_code == 422