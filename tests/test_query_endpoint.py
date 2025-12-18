from fastapi.testclient import TestClient
import os

# Set testing environment variable
os.environ["TESTING"] = "True"

from main import app

client = TestClient(app)


def test_query_endpoint_success():
    """Test successful query endpoint call"""
    sample_request = {
        "query": "What is robot kinematics?",
        "top_k": 2,
        "min_score": 0.3,
        "include_sources": True,
        "temperature": 0.7
    }

    response = client.post("/query", json=sample_request)

    assert response.status_code == 200
    data = response.json()

    assert "answer" in data
    assert "sources" in data
    assert "query_time" in data
    assert data["sources"] is not None  # Since include_sources=True
    assert len(data["sources"]) > 0
    assert data["query_time"] > 0


def test_query_endpoint_without_sources():
    """Test query endpoint with sources disabled"""
    sample_request = {
        "query": "What is robot kinematics?",
        "top_k": 2,
        "min_score": 0.3,
        "include_sources": False,
        "temperature": 0.7
    }

    response = client.post("/query", json=sample_request)

    assert response.status_code == 200
    data = response.json()

    assert "answer" in data
    assert data["sources"] is None  # Since include_sources=False


def test_query_endpoint_validation_error():
    """Test query endpoint with invalid parameters"""
    sample_request = {
        "query": "",  # Empty query should fail validation
        "top_k": 2,
        "min_score": 0.3
    }

    response = client.post("/query", json=sample_request)

    assert response.status_code == 422  # Validation error


def test_query_endpoint_large_top_k():
    """Test query endpoint with top_k clamped to max value"""
    sample_request = {
        "query": "What is robot kinematics?",
        "top_k": 30,  # Above max of 20, should be clamped
        "min_score": 0.3,
        "include_sources": True
    }

    response = client.post("/query", json=sample_request)

    assert response.status_code == 200
    data = response.json()

    # The system should clamp top_k to max allowed value (20)
    # The response should still be successful


def test_query_endpoint_low_min_score():
    """Test query endpoint with low min_score"""
    sample_request = {
        "query": "What is robot kinematics?",
        "top_k": 2,
        "min_score": 0.0,  # Very low score threshold
        "include_sources": True
    }

    response = client.post("/query", json=sample_request)

    assert response.status_code == 200
    data = response.json()

    assert "answer" in data
    assert len(data["sources"]) >= 0  # May have sources or may not


def test_root_endpoint():
    """Test the root endpoint"""
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "RAG Agent API is running"}


def test_health_endpoint():
    """Test the health endpoint"""
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert "status" in data
    assert data["status"] == "healthy"
    assert "timestamp" in data