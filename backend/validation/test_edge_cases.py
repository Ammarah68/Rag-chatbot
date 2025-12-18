"""
Test script for edge case handling functionality.
"""
import logging
import sys
import os

# Add the backend directory to the path so we can import from validation
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from validation.qdrant_validator import validate_retrieval, print_validation_result

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def test_edge_cases():
    """Test edge case handling functionality."""
    print("Testing edge case handling functionality...\n")

    # Test cases
    test_cases = [
        ("Empty query", ""),
        ("Whitespace query", "   "),
        ("Very short query", "AI"),
        ("Very long query", "This is a very long query that might test the limits of the embedding model and see how it handles longer text inputs that could potentially cause issues with the Cohere API or Qdrant search functionality"),
        ("Normal query", "What is Agent-Native AI?")
    ]

    results = []
    for test_name, query in test_cases:
        print(f"Testing {test_name}: '{query[:30]}{'...' if len(query) > 30 else ''}'")
        result = validate_retrieval(query, top_k=2)
        print(f"  Status: {'PASSED' if result.validation_passed else 'FAILED'}")
        if result.error_message:
            print(f"  Error: {result.error_message}")
        print()
        results.append((test_name, result))

    # Summary
    successful_tests = sum(1 for _, result in results if not result.error_message or "cannot be empty" in result.error_message)
    print(f"Edge case tests: {successful_tests}/{len(test_cases)} handled gracefully")

    return successful_tests == len(test_cases)

if __name__ == "__main__":
    success = test_edge_cases()
    if success:
        print("\nEdge case handling test: PASSED")
    else:
        print("\nEdge case handling test: FAILED (but this might be expected for some cases)")