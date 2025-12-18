"""
Core validation logic for RAG pipeline validation.

Implements the main validation functionality connecting to Qdrant and executing queries.
"""
import logging
from typing import List, Optional
import time

from qdrant_client import QdrantClient

from .config import config
from .qdrant_connector import connect_to_qdrant, verify_collection_exists, perform_similarity_search
from .cohere_embedder import generate_query_embedding
from .data_models import Query, DocumentChunk, ValidationResult

logger = logging.getLogger(__name__)


def validate_retrieval(
    query: str,
    expected_content: Optional[str] = None,
    top_k: Optional[int] = None
) -> ValidationResult:
    """
    Validate retrieval results against expected content.

    Args:
        query: Input query text
        expected_content: Expected content for validation (optional)
        top_k: Number of results to retrieve (uses config default if None)

    Returns:
        ValidationResult object with retrieved chunks and validation status
    """
    start_time = time.time()

    # Handle empty or invalid queries gracefully
    if not query or not query.strip():
        execution_time = time.time() - start_time
        logger.warning("Empty query provided, returning empty results")
        return ValidationResult(
            query_text=query,
            retrieved_chunks=[],
            validation_passed=False,
            error_message="Query cannot be empty",
            execution_time=execution_time
        )

    try:
        # Connect to Qdrant
        client = connect_to_qdrant()

        # Verify collection exists
        if not verify_collection_exists(client):
            return ValidationResult(
                query_text=query,
                retrieved_chunks=[],
                validation_passed=False,
                error_message=f"Collection '{config.collection_name}' does not exist"
            )

        # Generate query embedding
        query_embedding = generate_query_embedding(query)

        # Perform similarity search
        search_results = perform_similarity_search(
            client=client,
            query_embedding=query_embedding,
            top_k=top_k
        )

        # Convert search results to DocumentChunk objects
        retrieved_chunks = [
            DocumentChunk.from_qdrant_payload(point)
            for point in search_results
        ]

        # Calculate if validation passes (at least one result with sufficient similarity)
        validation_passed = len(retrieved_chunks) > 0 and any(
            chunk.similarity_score >= config.similarity_threshold
            for chunk in retrieved_chunks
        )

        # Calculate accuracy score (simple approach based on top result similarity)
        accuracy_score = None
        if retrieved_chunks:
            top_chunk = max(retrieved_chunks, key=lambda x: x.similarity_score)
            accuracy_score = top_chunk.similarity_score

        execution_time = time.time() - start_time

        return ValidationResult(
            query_text=query,
            retrieved_chunks=retrieved_chunks,
            query_embedding=query_embedding,
            validation_passed=validation_passed,
            accuracy_score=accuracy_score,
            execution_time=execution_time
        )

    except Exception as e:
        execution_time = time.time() - start_time
        logger.error(f"Error during validation for query '{query}': {e}")
        return ValidationResult(
            query_text=query,
            retrieved_chunks=[],
            validation_passed=False,
            error_message=str(e),
            execution_time=execution_time
        )


def run_validation_query(query: str, top_k: Optional[int] = None) -> ValidationResult:
    """
    Run a single validation query and return results.

    Args:
        query: Query text to validate
        top_k: Number of results to retrieve (uses config default if None)

    Returns:
        ValidationResult with query results
    """
    logger.info(f"Running validation query: '{query}'")
    result = validate_retrieval(query, top_k=top_k)

    if result.error_message:
        logger.error(f"Validation ERROR for query '{query}': {result.error_message}")
    elif result.validation_passed:
        logger.info(f"Validation PASSED for query: '{query}'")
    else:
        logger.info(f"Validation COMPLETED with no relevant results for query: '{query}'")

    return result


def print_validation_result(result: ValidationResult) -> None:
    """
    Print validation results in a structured format.

    Args:
        result: ValidationResult to print
    """
    print(f"\n{'='*60}")
    print(f"Query: {result.query_text}")
    print(f"Validation Status: {'PASSED' if result.validation_passed else 'FAILED'}")

    if result.error_message:
        print(f"Error: {result.error_message}")

    if result.execution_time:
        print(f"Execution Time: {result.execution_time:.2f} seconds")

    if result.accuracy_score:
        print(f"Accuracy Score: {result.accuracy_score:.3f}")

    print(f"Top-{len(result.retrieved_chunks)} Results:")

    for i, chunk in enumerate(result.retrieved_chunks, 1):
        print(f"{i}. Similarity: {chunk.similarity_score:.3f}")
        print(f"   Text: {chunk.text[:200]}{'...' if len(chunk.text) > 200 else ''}")
        print(f"   URL: {chunk.url}")
        print(f"   Module: {chunk.module}")
        print(f"   Section: {chunk.section}")
        print()

    print(f"{'='*60}\n")


def execute_validation_suite(sample_queries: List[str]) -> dict:
    """
    Execute a suite of validation queries.

    Args:
        sample_queries: List of queries to validate

    Returns:
        Summary of validation results for all queries
    """
    results = []

    for i, query in enumerate(sample_queries, 1):
        try:
            logger.info(f"Processing query {i}/{len(sample_queries)}: '{query[:50]}{'...' if len(query) > 50 else ''}'")
            result = run_validation_query(query)
            print_validation_result(result)
            results.append(result)
        except Exception as e:
            logger.error(f"Failed to process query {i}: {e}")
            # Create a failed result for this query
            error_result = ValidationResult(
                query_text=query,
                retrieved_chunks=[],
                validation_passed=False,
                error_message=str(e)
            )
            print_validation_result(error_result)
            results.append(error_result)

    # Generate summary
    total_queries = len(results)
    successful_queries = sum(1 for r in results if r.validation_passed)
    success_rate = successful_queries / total_queries if total_queries > 0 else 0

    # Calculate average similarity score
    avg_similarity = 0
    if results:
        total_similarity = 0
        valid_results = 0
        for result in results:
            if result.top_chunk:
                total_similarity += result.top_chunk.similarity_score
                valid_results += 1
        avg_similarity = total_similarity / valid_results if valid_results > 0 else 0

    summary = {
        "total_queries": total_queries,
        "successful_queries": successful_queries,
        "success_rate": success_rate,
        "average_similarity": avg_similarity,
        "results": results
    }

    print(f"VALIDATION SUITE SUMMARY:")
    print(f"Total Queries: {summary['total_queries']}")
    print(f"Successful: {summary['successful_queries']}")
    print(f"Success Rate: {summary['success_rate']:.1%}")
    print(f"Average Similarity: {summary['average_similarity']:.3f}")

    return summary


def validate_rag_pipeline(queries: List[str], top_k: Optional[int] = None) -> List[ValidationResult]:
    """
    Validate the RAG pipeline with multiple queries.

    Args:
        queries: List of query strings to validate
        top_k: Number of results to retrieve (uses config default if None)

    Returns:
        List of ValidationResult objects
    """
    results = []

    for query in queries:
        result = run_validation_query(query, top_k=top_k)
        print_validation_result(result)
        results.append(result)

    # Print summary
    total_queries = len(results)
    successful_queries = sum(1 for r in results if r.validation_passed)
    success_rate = successful_queries / total_queries if total_queries > 0 else 0

    print(f"SUMMARY: {successful_queries}/{total_queries} queries passed ({success_rate:.1%})")

    return results