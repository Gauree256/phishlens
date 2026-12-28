from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_scan_url_ok():
    response = client.post("/api/v1/scan/url", json={"url": "http://example.com"})
    assert response.status_code == 200
    assert "score" in response.json()
