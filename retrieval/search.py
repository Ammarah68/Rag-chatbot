from qdrant_client import QdrantClient
from qdrant_client.http.models import Filter, FieldCondition, Range, Match
from typing import List, Optional
from config.database import get_qdrant_client
from config.settings import settings
from api.models import SourceChunk


def search_in_qdrant(
    query_vector: List[float],
    top_k: int = 5,
    min_score: float = 0.5,
    filters: Optional[dict] = None
) -> List[SourceChunk]:
    """
    Perform vector similarity search in Qdrant and return relevant chunks
    """
    client = get_qdrant_client()

    # Ensure top_k is within valid range
    top_k = max(1, min(top_k, 20))  # Clamp between 1 and 20

    # Prepare filters if provided
    qdrant_filter = None
    if filters:
        conditions = []
        for key, value in filters.items():
            if isinstance(value, str):
                conditions.append(FieldCondition(key=key, match=Match(value=value)))
            elif isinstance(value, (int, float)):
                conditions.append(FieldCondition(key=key, range=Range(gte=value, lte=value)))

        if conditions:
            qdrant_filter = Filter(must=conditions)

    # Perform search
    search_results = client.search(
        collection_name=settings.qdrant_collection_name,
        query_vector=query_vector,
        limit=top_k,
        score_threshold=min_score,
        query_filter=qdrant_filter
    )

    # Convert results to SourceChunk objects
    source_chunks = []
    for result in search_results:
        payload = result.payload or {}
        source_chunks.append(SourceChunk(
            content=payload.get("content", ""),
            source=payload.get("source", "unknown"),
            score=result.score,
            metadata=payload.get("metadata"),
            chunk_id=str(result.id) if result.id else None
        ))

    return source_chunks


def retrieve_relevant_chunks(
    query: str,
    top_k: int = 5,
    min_score: float = 0.5
) -> List[SourceChunk]:
    """
    Main function to retrieve relevant chunks for a query
    Combines embedding generation and vector search
    """
    from retrieval.embedding import generate_embedding

    # Generate embedding for the query
    query_embedding = generate_embedding(query)

    # Search in Qdrant
    results = search_in_qdrant(
        query_vector=query_embedding,
        top_k=top_k,
        min_score=min_score
    )

    return results