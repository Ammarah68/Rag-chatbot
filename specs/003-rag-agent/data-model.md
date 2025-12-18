# Data Model: RAG Agent API

## Entities

### QueryRequest
**Description**: Input from client to the RAG system

**Fields**:
- `query`: string (required) - The user's question or input text
- `top_k`: integer (optional, default: 5) - Number of most similar chunks to retrieve
- `min_score`: float (optional, default: 0.5) - Minimum similarity threshold for results
- `include_sources`: boolean (optional, default: true) - Whether to include source references in response
- `temperature`: float (optional, default: 0.7) - AI response creativity parameter

**Validation Rules**:
- `query` must be non-empty and less than 2000 characters
- `top_k` must be between 1 and 20
- `min_score` must be between 0.0 and 1.0
- `temperature` must be between 0.0 and 2.0

### QueryResponse
**Description**: Output from the RAG system to the client

**Fields**:
- `answer`: string (required) - The AI-generated response to the query
- `sources`: array of SourceChunk (optional) - List of retrieved chunks that informed the response
- `confidence`: float (optional) - Overall confidence score between 0.0 and 1.0
- `query_time`: float (optional) - Time taken to process the query in seconds
- `model_used`: string (optional) - Name of the AI model used for generation

**Validation Rules**:
- `answer` must be non-empty
- `confidence` must be between 0.0 and 1.0 if provided
- `query_time` must be positive if provided

### SourceChunk
**Description**: A retrieved text chunk that contributed to the response

**Fields**:
- `content`: string (required) - The text content of the chunk
- `source`: string (required) - Identifier for the original document/source
- `score`: float (required) - Similarity score between 0.0 and 1.0
- `metadata`: object (optional) - Additional document metadata
- `chunk_id`: string (optional) - Unique identifier for this chunk

**Validation Rules**:
- `content` must be non-empty
- `source` must be non-empty
- `score` must be between 0.0 and 1.0

### EmbeddingRequest
**Description**: Internal representation of a text to be embedded

**Fields**:
- `input`: string (required) - The text to generate embedding for
- `model`: string (required) - The embedding model to use

**Validation Rules**:
- `input` must be non-empty
- `model` must be a valid embedding model identifier

### SearchResult
**Description**: Result from vector database search

**Fields**:
- `chunks`: array of SourceChunk (required) - Retrieved text chunks
- `query_embedding`: array of float - The embedding vector of the query
- `search_time`: float - Time taken for the search operation

**Validation Rules**:
- `chunks` array must not exceed `top_k` limit
- All scores must be between 0.0 and 1.0

## Relationships

```
QueryRequest 1 → * SourceChunk (via retrieval process)
QueryRequest 1 → 1 QueryResponse (via generation process)
QueryResponse 1 → * SourceChunk (sources used in response)
SearchResult 1 → * SourceChunk (retrieved results)
```

## State Transitions

### Query Processing Flow
1. **Received**: QueryRequest is validated and accepted
2. **Embedding**: Query text is converted to embedding vector
3. **Retrieved**: Relevant chunks are fetched from vector database
4. **Generated**: AI model creates response using chunks as context
5. **Responded**: QueryResponse is formatted and returned to client

## Constraints

- All text fields should be sanitized to prevent injection attacks
- Embedding vectors must match the dimensionality of the configured model
- API responses should be limited to 1MB to prevent excessive data transfer
- Query processing should timeout after 30 seconds to prevent hanging requests