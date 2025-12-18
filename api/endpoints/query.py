from fastapi import APIRouter, HTTPException, Request
from typing import Optional
import time

from api.models import QueryRequest, QueryResponse, SourceChunk
from retrieval.service import RetrievalService
from generation.service import generate_response_from_context
from utils.sanitization import sanitize_input, validate_query_length
from utils.metrics import MetricsTracker

router = APIRouter()

@router.post("/query", response_model=QueryResponse)
async def query_endpoint(request: Request, query_request: QueryRequest):
    """
    Process a user query with RAG - retrieve relevant chunks and generate response
    """
    start_time = time.time()
    is_error = False

    try:
        # Sanitize and validate the query
        sanitized_query = sanitize_input(query_request.query)
        validated_query = validate_query_length(sanitized_query)

        # Retrieve relevant chunks from the vector database
        retrieval_service = RetrievalService()
        retrieved_chunks = retrieval_service.retrieve_and_rank_chunks(
            query=validated_query,
            top_k=query_request.top_k,
            min_score=query_request.min_score
        )

        # Generate response using the retrieved context
        answer = generate_response_from_context(
            query=validated_query,
            context_chunks=retrieved_chunks,
            temperature=query_request.temperature
        )

        # Create source chunks if include_sources is True
        sources = None
        if query_request.include_sources:
            sources = retrieved_chunks

        query_time = time.time() - start_time

        # Calculate confidence based on average score of retrieved chunks
        confidence = None
        if retrieved_chunks:
            avg_score = sum([chunk.score for chunk in retrieved_chunks]) / len(retrieved_chunks)
            confidence = min(1.0, avg_score)  # Ensure confidence is between 0 and 1

        return QueryResponse(
            answer=answer,
            sources=sources,
            confidence=confidence,
            query_time=query_time,
            model_used="gpt-3.5-turbo" if __import__('os').getenv("TESTING") != "True" else "mock-model"
        )
    except Exception as e:
        is_error = True
        raise HTTPException(status_code=500, detail=f"Error processing query: {str(e)}")
    finally:
        # Record metrics regardless of success or failure
        processing_time = time.time() - start_time
        MetricsTracker.record_request(processing_time, is_error=is_error)