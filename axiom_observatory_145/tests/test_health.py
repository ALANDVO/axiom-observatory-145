from fastapi.testclient import TestClient
from axiom_observatory_145.app import app


def test_health_endpoint():
    """Test the /health endpoint returns correct response."""
    with TestClient(app) as client:
        response = client.get("/health")
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "ok"
        assert data["service"] == "axiom-observatory-145"
