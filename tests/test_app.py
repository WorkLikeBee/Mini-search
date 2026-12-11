from fastapi.testclient import TestClient
from app import app

client = TestClient(app)

def test_search_returns_results():
    response = client.get("/search", params={"q": "python"})
    assert response.status_code == 200
    data =response.json()
    assert data["query"] == "python"
    assert data["original_query"] == "python"
    assert len(data["results"]) > 0


def test_search_respects_limit():
    response = client.get("/search", params={"q": "python", "limit": 2})
    assert response.status_code == 200
    assert len(response.json()["results"]) <= 2


def test_search_no_match_returns_empty():
    response = client.get("/search", params={"q": "zzzz"})
    assert response.status_code == 200
    assert response.json()["results"] == []


def test_search_corrects_typo():
    response = client.get("/search", params={"q": "pyhton"})
    assert response.status_code == 200
    data = response.json()
    assert data["query_is_changed"] is True
    assert data["query"] == "python"
    assert data["original_query"] == "pyhton"
    assert data["results"] != []


def test_suggest_corrects_typo():
    response = client.get("/suggest", params={"q": "pyhton"})
    assert response.status_code == 200
    data = response.json()
    assert "python" in data["suggestions"]


def test_search_missing_q_returns_422():
    response = client.get("/search")
    assert response.status_code == 422
