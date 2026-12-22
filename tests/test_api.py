from fastapi.testclient import TestClient
from app.api import api

client = TestClient(api)


def test_health():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_get_incidents():
    response = client.get("/incidents")

    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_get_incident():
    response = client.get("/incidents/INC001")

    assert response.status_code == 200
    assert response.json()["Incident_ID"] == "INC001"


def test_get_metrics():
    response = client.get("/metrics/INC001")

    assert response.status_code == 200
    assert response.json()["Incident_ID"] == "INC001"


def test_get_logs():
    response = client.get("/logs/INC001")

    assert response.status_code == 200
    assert "logs" in response.json()


def test_get_runbooks():
    response = client.get("/runbooks")

    assert response.status_code == 200
    assert "runbooks" in response.json()