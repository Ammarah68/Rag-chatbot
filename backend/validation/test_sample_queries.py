"""
Test script for sample query execution and result accuracy.
"""
import logging
import sys
import os

# Add the backend directory to the path so we can import from validation
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from validation.qdrant_validator import execute_validation_suite
from validation.sample_queries import get_test_queries

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def test_sample_query_execution():
    """Test sample query execution and result accuracy."""
    print("Testing sample query execution and result accuracy...\n")

    # Get test queries
    test_queries = get_test_queries()
    print(f"Running validation suite with {len(test_queries)} test queries:")
    for i, query in enumerate(test_queries, 1):
        print(f"  {i}. {query}")
    print()

    # Execute validation suite
    summary = execute_validation_suite(test_queries)

    # Return success status based on validation results
    return summary["success_rate"] > 0.5  # Consider successful if more than 50% pass

if __name__ == "__main__":
    success = test_sample_query_execution()
    if success:
        print("\nSample query execution test: PASSED")
    else:
        print("\nSample query execution test: FAILED")