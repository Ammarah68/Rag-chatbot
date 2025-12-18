"""
Test script for basic connection and retrieval functionality.
"""
import logging
import sys
import os

# Add the backend directory to the path so we can import from validation
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from validation.qdrant_validator import validate_retrieval, print_validation_result

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def test_basic_functionality():
    """Test basic connection and retrieval functionality."""
    print("Testing basic RAG pipeline validation functionality...\n")

    # Test query
    test_query = "What is Agent-Native AI?"

    # Run validation
    result = validate_retrieval(test_query, top_k=3)

    # Print results
    print_validation_result(result)

    # Return success status
    return result.validation_passed

if __name__ == "__main__":
    success = test_basic_functionality()
    if success:
        print("Basic functionality test: PASSED")
    else:
        print("Basic functionality test: FAILED")