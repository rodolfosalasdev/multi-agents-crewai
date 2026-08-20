from fastapi.testclient import TestClient

from multi_agents.api import app


def test_health_endpoint():
    client = TestClient(app)
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["service"] == "multi-agents-crewai"


def test_research_endpoint(mocker):
    mocker.patch("multi_agents.api.run_research_crew", return_value="# Brief\n\nMock")
    client = TestClient(app)
    response = client.post("/research", json={"topic": "AI agents"})
    assert response.status_code == 200
    body = response.json()
    assert body["topic"] == "AI agents"
    assert "Mock" in body["result"]
