#!/usr/bin/env python3
"""
Verification script to test the RAG Agent API implementation
"""
import os
import sys
from fastapi.testclient import TestClient
from main import app

# Set testing environment
os.environ["TESTING"] = "True"

def test_api_functionality():
    """Test the complete API functionality"""
    print("Testing RAG Agent API implementation...")

    client = TestClient(app)

    # Test 1: Basic query endpoint
    print("\n1. Testing basic query endpoint...")
    response = client.post("/query", json={
        "query": "What is robot kinematics?",
        "top_k": 3,
        "min_score": 0.5,
        "include_sources": True,
        "temperature": 0.7
    })

    assert response.status_code == 200, f"Expected 200, got {response.status_code}"
    data = response.json()
    print(f"   [PASS] Status: {response.status_code}")
    print(f"   [PASS] Response keys: {list(data.keys())}")
    print(f"   [PASS] Answer: {data['answer'][:50]}...")

    # Test 2: Query endpoint without sources
    print("\n2. Testing query endpoint without sources...")
    response = client.post("/query", json={
        "query": "What is robot kinematics?",
        "top_k": 2,
        "min_score": 0.3,
        "include_sources": False
    })

    assert response.status_code == 200
    data = response.json()
    assert data["sources"] is None
    print("   [PASS] Sources correctly disabled")

    # Test 3: Health endpoint
    print("\n3. Testing health endpoint...")
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"
    print(f"   [PASS] Health status: {data['status']}")

    # Test 4: Root endpoint
    print("\n4. Testing root endpoint...")
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert data["message"] == "RAG Agent API is running"
    print(f"   [PASS] Root message: {data['message']}")

    # Test 5: Large top_k clamping
    print("\n5. Testing top_k clamping...")
    response = client.post("/query", json={
        "query": "What is robot kinematics?",
        "top_k": 30,  # Above max of 20, should be clamped
        "min_score": 0.3
    })

    assert response.status_code == 200
    print("   [PASS] Large top_k value properly handled")

    # Test 6: Validation error
    print("\n6. Testing validation error...")
    response = client.post("/query", json={
        "query": "",  # Invalid - empty query
        "top_k": 2
    })

    assert response.status_code == 422
    print("   [PASS] Validation error correctly returned for empty query")

    print("\n[SUCCESS] All tests passed! RAG Agent API implementation is working correctly.")

    return True

if __name__ == "__main__":
    success = test_api_functionality()
    if success:
        print("\n[SUCCESS] Implementation verification successful!")
        sys.exit(0)
    else:
        print("\n[ERROR] Implementation verification failed!")
        sys.exit(1)