from fastapi.testclient import TestClient
import os

# Set testing environment variable
os.environ["TESTING"] = "True"

from main import app

client = TestClient(app)


def test_full_rag_flow():
    """Test the complete RAG flow from query to response"""
    sample_request = {
        "query": "What is robot kinematics?",
        "top_k": 3,
        "min_score": 0.3,
        "include_sources": True,
        "temperature": 0.7
    }

    response = client.post("/query", json=sample_request)

    assert response.status_code == 200
    data = response.json()

    # Check that all expected fields are present
    assert "answer" in data
    assert "sources" in data
    assert "query_time" in data
    assert "model_used" in data

    # Check that sources are included as requested
    assert data["sources"] is not None
    assert len(data["sources"]) <= 3  # Should respect top_k limit

    # Check that sources have expected structure
    if data["sources"]:
        source = data["sources"][0]
        assert "content" in source
        assert "source" in source
        assert "score" in source

    # Check that query time is reasonable
    assert data["query_time"] > 0

    # Check that model used is appropriate for test mode
    assert data["model_used"] == "mock-model"


def test_different_query_types():
    """Test different types of queries"""
    queries = [
        "What is robot kinematics?",
        "Explain forward kinematics",
        "How do PID controllers work in robotics?",
        "What are the principles of inverse kinematics?"
    ]

    for query in queries:
        sample_request = {
            "query": query,
            "top_k": 2,
            "min_score": 0.5,
            "include_sources": True
        }

        response = client.post("/query", json=sample_request)
        assert response.status_code == 200

        data = response.json()
        assert "answer" in data
        assert len(data["answer"]) > 0


def test_different_top_k_values():
    """Test different top_k values"""
    base_request = {
        "query": "What is robot kinematics?",
        "min_score": 0.3,
        "include_sources": True
    }

    for top_k in [1, 3, 5]:
        request = base_request.copy()
        request["top_k"] = top_k

        response = client.post("/query", json=request)
        assert response.status_code == 200

        data = response.json()
        if data["sources"]:
            # Should respect the top_k limit
            assert len(data["sources"]) <= top_k


def test_different_min_score_thresholds():
    """Test different minimum score thresholds"""
    base_request = {
        "query": "What is robot kinematics?",
        "top_k": 5,
        "include_sources": True
    }

    for min_score in [0.1, 0.5, 0.9]:
        request = base_request.copy()
        request["min_score"] = min_score

        response = client.post("/query", json=request)
        assert response.status_code == 200

        data = response.json()
        # All returned sources should meet the minimum score threshold
        if data["sources"]:
            for source in data["sources"]:
                assert source["score"] >= min_score


def test_response_quality_parameters():
    """Test that different temperature values work"""
    sample_request = {
        "query": "What is robot kinematics?",
        "top_k": 2,
        "min_score": 0.3,
        "include_sources": True,
        "temperature": 0.3  # Lower temperature for more deterministic output
    }

    response = client.post("/query", json=sample_request)
    assert response.status_code == 200

    data = response.json()
    assert "answer" in data


def test_edge_cases():
    """Test edge cases and error conditions"""
    # Test with minimum values
    min_request = {
        "query": "AI",
        "top_k": 1,
        "min_score": 0.0,
        "include_sources": False,
        "temperature": 0.0
    }

    response = client.post("/query", json=min_request)
    assert response.status_code == 200

    # Test with maximum values
    max_request = {
        "query": "What are the principles of robotics?",
        "top_k": 20,  # Maximum allowed
        "min_score": 1.0,  # Very restrictive
        "include_sources": True,
        "temperature": 2.0  # Maximum temperature
    }

    response = client.post("/query", json=max_request)
    assert response.status_code == 200


def test_api_consistency():
    """Test that API responses are consistent in structure"""
    sample_request = {
        "query": "What is robot kinematics?",
        "top_k": 2,
        "min_score": 0.3,
        "include_sources": True,
        "temperature": 0.7
    }

    # Make multiple requests and check consistency
    for _ in range(3):
        response = client.post("/query", json=sample_request)
        assert response.status_code == 200

        data = response.json()

        # Check required fields exist
        assert "answer" in data
        assert "sources" in data
        assert "query_time" in data
        assert "model_used" in data
        assert "confidence" in data

        # Check field types
        assert isinstance(data["answer"], str)
        assert isinstance(data["query_time"], float)
        assert isinstance(data["model_used"], str)

        if data["sources"] is not None:
            assert isinstance(data["sources"], list)