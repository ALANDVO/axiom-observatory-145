from fastapi.testclient import TestClient
from axiom_observatory_145.app import app


def test_info_endpoint():
    """Test the /info endpoint returns correct response."""
    with TestClient(app) as client:
        response = client.get("/info")
        assert response.status_code == 200
        data = response.json()
        assert data["service"] == "axiom-observatory-145"
        assert data["version"] == "0.1.0"
        assert "description" in data
