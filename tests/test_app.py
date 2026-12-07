from fastapi.testclient import TestClient
from app import app

client = TestClient(app)

def test_search_returns_results():
    response = client.get("/search", params={"q": "python"})
    assert response.status_code == 200
    data =response.json()
    assert data["query"] == "python"
    assert len(data["results"]) > 0
