"""
Results logger for RAG pipeline validation.

Implements validation result logging functionality.
"""
import json
import logging
from datetime import datetime
from pathlib import Path
from typing import Union, Dict, Any

from .data_models import ValidationResult


def setup_validation_logger(log_file_path: str = None) -> logging.Logger:
    """
    Set up a logger specifically for validation results.

    Args:
        log_file_path: Path to the log file (default: validation_results.log in logs directory)

    Returns:
        Configured logger instance
    """
    if log_file_path is None:
        # Create logs directory if it doesn't exist
        logs_dir = Path("validation_logs")
        logs_dir.mkdir(exist_ok=True)
        log_file_path = logs_dir / "validation_results.log"

    # Create logger
    logger = logging.getLogger("validation_results")
    logger.setLevel(logging.INFO)

    # Create file handler
    file_handler = logging.FileHandler(log_file_path)
    file_handler.setLevel(logging.INFO)

    # Create console handler
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)

    # Create formatter
    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
    file_handler.setFormatter(formatter)
    console_handler.setFormatter(formatter)

    # Add handlers to logger
    if not logger.handlers:
        logger.addHandler(file_handler)
        logger.addHandler(console_handler)

    return logger


def log_validation_results(results: Union[ValidationResult, list]) -> bool:
    """
    Log validation results to file and console.

    Args:
        results: Single ValidationResult or list of ValidationResult objects

    Returns:
        Boolean indicating successful logging
    """
    try:
        # Setup logger
        logger = setup_validation_logger()

        # Convert single result to list for consistent processing
        if not isinstance(results, list):
            results = [results]

        # Log each result
        for i, result in enumerate(results):
            # Log summary information
            logger.info(f"Validation Result {i+1}:")
            logger.info(f"  Query: {result.query_text}")
            logger.info(f"  Validation Passed: {result.validation_passed}")
            logger.info(f"  Execution Time: {result.execution_time:.2f}s")
            if result.accuracy_score:
                logger.info(f"  Accuracy Score: {result.accuracy_score:.3f}")
            if result.error_message:
                logger.info(f"  Error: {result.error_message}")

            # Log top results
            if result.retrieved_chunks:
                logger.info(f"  Top {len(result.retrieved_chunks)} retrieved chunks:")
                for j, chunk in enumerate(result.retrieved_chunks[:3]):  # Log top 3
                    logger.info(f"    {j+1}. Similarity: {chunk.similarity_score:.3f}")
                    logger.info(f"       Text: {chunk.text[:100]}...")
                    logger.info(f"       URL: {chunk.url}")

            logger.info("-" * 50)

        return True

    except Exception as e:
        logging.error(f"Error logging validation results: {e}")
        return False


def save_validation_results_json(results: Union[ValidationResult, list], output_file: str = None) -> bool:
    """
    Save validation results to a JSON file.

    Args:
        results: Single ValidationResult or list of ValidationResult objects
        output_file: Path to output JSON file (default: validation_results_YYYYMMDD.json)

    Returns:
        Boolean indicating successful saving
    """
    try:
        # Convert single result to list for consistent processing
        if not isinstance(results, list):
            results = [results]

        # Generate filename if not provided
        if output_file is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            output_file = f"validation_results_{timestamp}.json"

        # Convert results to JSON-serializable format
        results_data = []
        for result in results:
            result_dict = {
                "query_text": result.query_text,
                "validation_passed": result.validation_passed,
                "accuracy_score": result.accuracy_score,
                "execution_time": result.execution_time,
                "timestamp": result.timestamp.isoformat() if result.timestamp else None,
                "error_message": result.error_message,
                "retrieved_chunks": [
                    {
                        "id": chunk.id,
                        "text": chunk.text,
                        "url": chunk.url,
                        "title": chunk.title,
                        "module": chunk.module,
                        "section": chunk.section,
                        "token_count": chunk.token_count,
                        "similarity_score": chunk.similarity_score
                    }
                    for chunk in result.retrieved_chunks
                ]
            }
            results_data.append(result_dict)

        # Write to file
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(results_data, f, indent=2, ensure_ascii=False)

        logging.info(f"Validation results saved to {output_file}")
        return True

    except Exception as e:
        logging.error(f"Error saving validation results to JSON: {e}")
        return False


def log_validation_summary(results: list) -> None:
    """
    Log a summary of validation results.

    Args:
        results: List of ValidationResult objects
    """
    logger = setup_validation_logger()

    if not results:
        logger.info("No validation results to summarize")
        return

    total_queries = len(results)
    successful_queries = sum(1 for r in results if r.validation_passed)
    success_rate = successful_queries / total_queries if total_queries > 0 else 0

    # Calculate average similarity
    total_similarity = 0
    valid_results = 0
    for result in results:
        if result.top_chunk:
            total_similarity += result.top_chunk.similarity_score
            valid_results += 1
    avg_similarity = total_similarity / valid_results if valid_results > 0 else 0

    logger.info("=" * 60)
    logger.info("VALIDATION SUMMARY")
    logger.info("=" * 60)
    logger.info(f"Total Queries: {total_queries}")
    logger.info(f"Successful: {successful_queries}")
    logger.info(f"Failed: {total_queries - successful_queries}")
    logger.info(f"Success Rate: {success_rate:.1%}")
    logger.info(f"Average Similarity: {avg_similarity:.3f}")
    logger.info("=" * 60)