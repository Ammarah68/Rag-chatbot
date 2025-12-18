# Data Model: RAG Pipeline Validation

**Feature**: 002-rag-validation
**Created**: 2025-12-17
**Status**: Draft

## Entity Definitions

### Query Entity
Represents a validation query to be executed against the RAG pipeline.

**Fields**:
- `query_text` (string): The input text for the query
- `expected_content` (string, optional): Expected content to validate against
- `embedding` (list[float]): Vector representation of the query text
- `query_metadata` (dict): Additional metadata for the query

### Document Chunk Entity
Represents a retrieved document chunk from Qdrant.

**Fields**:
- `id` (string): Unique identifier for the chunk
- `text` (string): The retrieved text content
- `url` (string): Source URL of the document
- `title` (string): Document title
- `module` (string): Module identifier
- `section` (string): Section identifier
- `token_count` (int): Number of tokens in the chunk
- `similarity_score` (float): Similarity score from the search

### Validation Result Entity
Represents the outcome of a validation operation.

**Fields**:
- `query_text` (string): The original query text
- `retrieved_chunks` (list[DocumentChunk]): List of retrieved chunks
- `query_embedding` (list[float]): The query embedding used
- `validation_passed` (bool): Whether validation was successful
- `accuracy_score` (float): Accuracy measure of retrieved content
- `timestamp` (datetime): When validation was performed
- `execution_time` (float): Time taken to execute the validation

### Validation Configuration Entity
Configuration parameters for the validation process.

**Fields**:
- `qdrant_collection` (string): Name of the Qdrant collection (default: "rag_embedding")
- `cohere_model` (string): Cohere model for embeddings (default: "embed-multilingual-v2.0")
- `top_k` (int): Number of results to retrieve (default: 5)
- `similarity_threshold` (float): Minimum similarity score for relevance (default: 0.7)
- `validation_queries` (list[string]): List of predefined validation queries

## Relationships

- One `Validation Result` contains multiple `Document Chunk` entities (one-to-many)
- One `Validation Configuration` is used for multiple `Validation Result` entities (one-to-many)
- One `Query` generates one `Validation Result` (one-to-one for each execution)

## Validation Rules

1. **Query Validation**:
   - `query_text` must not be empty
   - `query_text` length should be between 10 and 1000 characters

2. **Document Chunk Validation**:
   - `text` must not be empty
   - `similarity_score` must be between 0 and 1
   - `url` must be a valid URL format

3. **Validation Result Validation**:
   - `validation_passed` is true if at least one chunk has similarity score above threshold
   - `accuracy_score` must be between 0 and 1
   - `execution_time` must be positive

## State Transitions

### Validation Result States
- `PENDING` → `PROCESSING` → `COMPLETED` | `FAILED`
  - PENDING: Validation task created
  - PROCESSING: Query embedding and retrieval in progress
  - COMPLETED: Validation successful with results
  - FAILED: Error occurred during validation

## Data Flow

1. **Query Input**: User provides validation query text
2. **Embedding Generation**: Query text is converted to embedding using Cohere
3. **Vector Search**: Embedding is used to search Qdrant collection
4. **Result Retrieval**: Top-k chunks are retrieved with metadata
5. **Validation**: Retrieved content is compared with expected results
6. **Logging**: Validation results are stored with metadata