import logging
from typing import List
from api.models import SourceChunk
from .search import retrieve_relevant_chunks


# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class RetrievalService:
    """
    High-level retrieval service class that orchestrates the retrieval process
    """

    @staticmethod
    def retrieve_chunks(query: str, top_k: int = 5, min_score: float = 0.5) -> List[SourceChunk]:
        """
        Retrieve relevant chunks for a given query
        """
        # Clamp top_k to the maximum allowed value (20) as per data model
        top_k = min(top_k, 20)
        logger.info(f"Retrieving chunks for query: '{query[:50]}...' with top_k={top_k}, min_score={min_score}")
        return retrieve_relevant_chunks(query, top_k, min_score)

    @staticmethod
    def retrieve_and_rank_chunks(query: str, top_k: int = 5, min_score: float = 0.5) -> List[SourceChunk]:
        """
        Retrieve and rank chunks by relevance score
        """
        # Clamp top_k to the maximum allowed value (20) as per data model
        top_k = min(top_k, 20)
        import time
        start_time = time.time()

        chunks = retrieve_relevant_chunks(query, top_k, min_score)

        # Sort by score in descending order (highest score first)
        sorted_chunks = sorted(chunks, key=lambda x: x.score, reverse=True)

        retrieval_time = time.time() - start_time
        logger.info(f"Retrieved {len(sorted_chunks)} chunks in {retrieval_time:.3f}s for query: '{query[:50]}...'")

        # Log performance metrics
        if sorted_chunks:
            avg_score = sum(chunk.score for chunk in sorted_chunks) / len(sorted_chunks)
            logger.info(f"Retrieval metrics - Avg score: {avg_score:.3f}, Top score: {sorted_chunks[0].score:.3f}")

        return sorted_chunks