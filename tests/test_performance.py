import time
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + '/..')  # Add parent directory to path

# Set testing environment variable
os.environ["TESTING"] = "True"

from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_response_time_under_10_seconds():
    """Test that query responses are returned in under 10 seconds"""
    sample_request = {
        "query": "What is robot kinematics?",
        "top_k": 5,
        "min_score": 0.3,
        "include_sources": True,
        "temperature": 0.7
    }

    start_time = time.time()
    response = client.post("/query", json=sample_request)
    end_time = time.time()

    response_time = end_time - start_time

    assert response.status_code == 200
    assert response_time < 10.0, f"Response time {response_time:.3f}s exceeded 10 seconds"
    print(f"Response time: {response_time:.3f}s - under 10 second limit [PASS]")


def test_multiple_queries_response_time():
    """Test response time for multiple queries"""
    sample_request = {
        "query": "What is robot kinematics?",
        "top_k": 3,
        "min_score": 0.3,
        "include_sources": True
    }

    response_times = []
    for i in range(5):  # Test 5 queries
        start_time = time.time()
        response = client.post("/query", json=sample_request)
        end_time = time.time()

        response_time = end_time - start_time
        response_times.append(response_time)

        assert response.status_code == 200
        assert response_time < 10.0, f"Query {i+1} response time {response_time:.3f}s exceeded 10 seconds"

    avg_response_time = sum(response_times) / len(response_times)
    print(f"Average response time over {len(response_times)} queries: {avg_response_time:.3f}s [PASS]")


def test_response_time_with_different_parameters():
    """Test response time with different query parameters"""
    test_cases = [
        {"top_k": 1, "min_score": 0.1},
        {"top_k": 5, "min_score": 0.5},
        {"top_k": 10, "min_score": 0.8}
    ]

    base_request = {
        "query": "What is robot kinematics?",
        "include_sources": True,
        "temperature": 0.7
    }

    for i, params in enumerate(test_cases):
        request = base_request.copy()
        request.update(params)

        start_time = time.time()
        response = client.post("/query", json=request)
        end_time = time.time()

        response_time = end_time - start_time

        assert response.status_code == 200
        assert response_time < 10.0, f"Test case {i+1} response time {response_time:.3f}s exceeded 10 seconds"
        print(f"Test case {i+1} (top_k={params['top_k']}, min_score={params['min_score']}): {response_time:.3f}s [PASS]")


if __name__ == "__main__":
    print("Running performance tests...")
    test_response_time_under_10_seconds()
    test_multiple_queries_response_time()
    test_response_time_with_different_parameters()
    print("All performance tests passed!")