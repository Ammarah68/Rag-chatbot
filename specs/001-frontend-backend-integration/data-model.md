# Data Model: Frontend-Backend Integration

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

## Relationships

```
QueryRequest 1 → * SourceChunk (via retrieval process)
QueryRequest 1 → 1 QueryResponse (via generation process)
QueryResponse 1 → * SourceChunk (sources used in response)
```

## State Transitions

### Query Processing Flow
1. **Received**: QueryRequest is validated and accepted
2. **Processing**: Query text is converted to embedding vector and searched in database
3. **Generated**: AI model creates response using retrieved context
4. **Responded**: QueryResponse is formatted and returned to client
5. **Displayed**: Response is rendered in frontend UI

## Constraints

- All text fields should be sanitized to prevent injection attacks
- API responses should be limited to 1MB to prevent excessive data transfer
- Query processing should timeout after 30 seconds to prevent hanging requests
- Frontend should handle partial responses gracefully if backend times out