from pydantic import BaseModel, Field, validator
from typing import List, Optional, Dict, Any
from datetime import datetime

class SourceChunk(BaseModel):
    """A retrieved text chunk that contributed to the response"""
    content: str = Field(..., description="The text content of the chunk")
    source: str = Field(..., description="Identifier for the original document/source")
    score: float = Field(..., ge=0.0, le=1.0, description="Similarity score between 0.0 and 1.0")
    metadata: Optional[Dict[str, Any]] = Field(None, description="Additional document metadata")
    chunk_id: Optional[str] = Field(None, description="Unique identifier for this chunk")

    @validator('content')
    def validate_content(cls, v):
        if not v or len(v.strip()) == 0:
            raise ValueError('content must be non-empty')
        return v

    @validator('source')
    def validate_source(cls, v):
        if not v or len(v.strip()) == 0:
            raise ValueError('source must be non-empty')
        return v


class QueryRequest(BaseModel):
    """Input from client to the RAG system"""
    query: str = Field(..., description="The user's question or input text")
    top_k: int = Field(5, ge=1, le=100, description="Number of most similar chunks to retrieve")
    min_score: float = Field(0.5, ge=0.0, le=1.0, description="Minimum similarity threshold for results")
    include_sources: bool = Field(True, description="Whether to include source references in response")
    temperature: float = Field(0.7, ge=0.0, le=2.0, description="AI response creativity parameter")

    @validator('query')
    def validate_query(cls, v):
        if not v or len(v.strip()) == 0:
            raise ValueError('query must be non-empty')
        if len(v) > 2000:
            raise ValueError('query must be less than 2000 characters')
        return v


class QueryResponse(BaseModel):
    """Output from the RAG system to the client"""
    answer: str = Field(..., description="The AI-generated response to the query")
    sources: Optional[List[SourceChunk]] = Field(None, description="List of retrieved chunks that informed the response")
    confidence: Optional[float] = Field(None, ge=0.0, le=1.0, description="Overall confidence score between 0.0 and 1.0")
    query_time: Optional[float] = Field(None, gt=0, description="Time taken to process the query in seconds")
    model_used: Optional[str] = Field(None, description="Name of the AI model used for generation")

    @validator('answer')
    def validate_answer(cls, v):
        if not v or len(v.strip()) == 0:
            raise ValueError('answer must be non-empty')
        return v