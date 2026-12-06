from fastapi.testclient import TestClient

from main import APP_NAME, app

# TestClient calls the API in memory (no server or port needed)
client = TestClient(app)


def test_health():
    res = client.get("/api/health")
    assert res.status_code == 200
    assert res.json()["status"] == "healthy"


def test_greet():
    res = client.get("/api/greet")
    assert res.status_code == 200
    body = res.json()
    assert body["app_name"] == APP_NAME
    assert "message" in body
    assert "version" in body


def test_info():
    res = client.get("/api/info")
    assert res.status_code == 200
    body = res.json()
    assert body["status"] == "ok"
    assert "version" in body


def test_unknown_route_returns_404():
    res = client.get("/api/does-not-exist")
    assert res.status_code == 404
