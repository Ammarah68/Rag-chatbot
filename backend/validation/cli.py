"""
Command-line interface for RAG pipeline validation.

Provides CLI commands for executing validation queries and managing the validation process.
"""
import argparse
import sys
import os
from typing import List

# Add the backend directory to the path so we can import from validation
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from validation.qdrant_validator import execute_validation_suite, run_validation_query, print_validation_result
from validation.sample_queries import get_sample_queries, get_test_queries
from validation.results_logger import log_validation_results, save_validation_results_json, log_validation_summary


def main():
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(description="RAG Pipeline Validation Tool")
    parser.add_argument("--queries", nargs="*", help="Specific queries to test (default: predefined sample queries)")
    parser.add_argument("--test-queries", action="store_true", help="Use predefined test queries (3 queries)")
    parser.add_argument("--all-queries", action="store_true", help="Use all predefined sample queries")
    parser.add_argument("--top-k", type=int, default=5, help="Number of results to retrieve (default: 5)")
    parser.add_argument("--collection", type=str, default="rag_embedding", help="Qdrant collection name (default: rag_embedding)")
    parser.add_argument("--log-results", action="store_true", help="Log results to file")
    parser.add_argument("--save-json", action="store_true", help="Save results to JSON file")
    parser.add_argument("--single-query", type=str, help="Run a single query and print results")

    args = parser.parse_args()

    # Handle single query mode
    if args.single_query:
        print(f"Running single query: '{args.single_query}'")
        result = run_validation_query(args.single_query, top_k=args.top_k)
        print_validation_result(result)

        if args.log_results:
            log_validation_results(result)
        if args.save_json:
            save_validation_results_json(result)
        return

    # Determine which queries to use
    if args.queries:
        queries = args.queries
    elif args.test_queries:
        queries = get_test_queries()
    elif args.all_queries:
        queries = get_sample_queries()
    else:
        # Default to test queries if no specific option is provided
        queries = get_test_queries()

    print(f"Running validation with {len(queries)} queries:")
    for i, query in enumerate(queries, 1):
        print(f"  {i}. {query}")
    print()

    # Execute validation suite
    summary = execute_validation_suite(queries)

    # Log results if requested
    if args.log_results:
        log_validation_results(summary["results"])
        log_validation_summary(summary["results"])
    if args.save_json:
        save_validation_results_json(summary["results"])

    # Exit with appropriate code based on success rate
    success_rate = summary["success_rate"]
    if success_rate < 0.5:  # Less than 50% success rate is considered failure
        sys.exit(1)
    else:
        sys.exit(0)


if __name__ == "__main__":
    main()