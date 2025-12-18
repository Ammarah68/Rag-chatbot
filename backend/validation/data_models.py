"""
Data models for RAG pipeline validation.

Defines entity structures for Query, DocumentChunk, and ValidationResult.
"""
from dataclasses import dataclass
from typing import List, Dict, Any, Optional
from datetime import datetime


@dataclass
class Query:
    """
    Represents a validation query to be executed against the RAG pipeline.
    """
    query_text: str
    expected_content: Optional[str] = None
    embedding: Optional[List[float]] = None
    query_metadata: Optional[Dict[str, Any]] = None

    def __post_init__(self):
        if self.query_metadata is None:
            self.query_metadata = {}


@dataclass
class DocumentChunk:
    """
    Represents a retrieved document chunk from Qdrant.
    """
    id: str
    text: str
    url: str
    title: str
    module: str
    section: str
    token_count: int
    similarity_score: float

    @classmethod
    def from_qdrant_payload(cls, point) -> 'DocumentChunk':
        """
        Create a DocumentChunk from a Qdrant search result point.

        Args:
            point: Qdrant search result point object

        Returns:
            DocumentChunk instance
        """
        payload = point.payload
        return cls(
            id=point.id,
            text=payload.get('text', ''),
            url=payload.get('url', ''),
            title=payload.get('title', ''),
            module=payload.get('module', ''),
            section=payload.get('section', ''),
            token_count=payload.get('token_count', 0),
            similarity_score=point.score
        )


@dataclass
class ValidationResult:
    """
    Represents the outcome of a validation operation.
    """
    query_text: str
    retrieved_chunks: List[DocumentChunk]
    query_embedding: Optional[List[float]] = None
    validation_passed: bool = False
    accuracy_score: Optional[float] = None
    timestamp: datetime = None
    execution_time: Optional[float] = None
    error_message: Optional[str] = None

    def __post_init__(self):
        if self.timestamp is None:
            self.timestamp = datetime.now()

    @property
    def top_chunk(self) -> Optional[DocumentChunk]:
        """Get the top retrieved chunk (highest similarity score)."""
        if self.retrieved_chunks:
            return max(self.retrieved_chunks, key=lambda x: x.similarity_score)
        return None

    @property
    def has_relevant_results(self) -> bool:
        """Check if any retrieved chunks meet the similarity threshold."""
        if not self.retrieved_chunks:
            return False
        return any(chunk.similarity_score >= 0.7 for chunk in self.retrieved_chunks)


@dataclass
class ValidationConfigEntity:
    """
    Configuration parameters for the validation process.
    """
    qdrant_collection: str = "rag_embedding"
    cohere_model: str = "embed-multilingual-v2.0"
    top_k: int = 5
    similarity_threshold: float = 0.7
    validation_queries: List[str] = None

    def __post_init__(self):
        if self.validation_queries is None:
            self.validation_queries = []