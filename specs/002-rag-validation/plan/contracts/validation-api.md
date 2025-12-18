# API Contracts: RAG Pipeline Validation

**Feature**: 002-rag-validation
**Created**: 2025-12-17
**Status**: Draft

## Internal Function Contracts

### 1. connect_to_qdrant()
**Purpose**: Establish connection to Qdrant using environment variables

**Input**: None (reads from environment variables)
- `QDRANT_URL` (string, optional): Qdrant server URL
- `QDRANT_API_KEY` (string, optional): API key for authentication
- `QDRANT_PORT` (string, optional): Port number

**Output**:
- Success: QdrantClient object
- Error: ValueError if required environment variables are missing

**Preconditions**:
- Environment variables must be set appropriately
- Qdrant server must be accessible

**Postconditions**:
- Returns a valid QdrantClient connection object
- Logs connection status

**Side Effects**: None

### 2. generate_query_embedding(query_text: str, model: str = "embed-multilingual-v2.0")
**Purpose**: Generate embedding for a query text using Cohere

**Input**:
- `query_text` (string): Text to generate embedding for
- `model` (string, optional): Cohere model to use (default: "embed-multilingual-v2.0")

**Output**:
- Success: List of float values representing the embedding vector
- Error: Exception if API call fails

**Preconditions**:
- `query_text` must not be empty
- Cohere API key must be available in environment

**Postconditions**:
- Returns embedding vector of appropriate dimension
- Validates embedding was generated successfully

**Side Effects**: Makes API call to Cohere service

### 3. perform_similarity_search(query_embedding: List[float], top_k: int = 5, collection_name: str = "rag_embedding")
**Purpose**: Execute vector similarity search in Qdrant

**Input**:
- `query_embedding` (List[float]): Query embedding vector
- `top_k` (int, optional): Number of results to return (default: 5)
- `collection_name` (string, optional): Qdrant collection name (default: "rag_embedding")

**Output**:
- Success: List of PointStruct objects with payload and similarity scores
- Error: Exception if search fails

**Preconditions**:
- Qdrant collection must exist
- Query embedding must have correct dimensions
- Connection to Qdrant must be established

**Postconditions**:
- Returns top-k most similar document chunks
- Each result includes payload with text, URL, title, module, etc.

**Side Effects**: None

### 4. validate_retrieval(query: str, expected_content: str = None, top_k: int = 5)
**Purpose**: Validate retrieval results against expected content

**Input**:
- `query` (string): Input query text
- `expected_content` (string, optional): Expected content for validation
- `top_k` (int, optional): Number of results to retrieve (default: 5)

**Output**:
- Success: ValidationResult object with retrieved chunks and validation status
- Error: Exception if validation fails

**Preconditions**:
- Qdrant connection must be established
- Cohere API must be accessible

**Postconditions**:
- Returns validation result with accuracy metrics
- Logs validation outcomes

**Side Effects**:
- Generates embeddings
- Performs Qdrant search
- Logs validation results

### 5. log_validation_results(results: ValidationResult)
**Purpose**: Log validation results for review

**Input**:
- `results` (ValidationResult): Object containing validation outcomes

**Output**:
- Success: Boolean indicating successful logging
- Error: Exception if logging fails

**Preconditions**:
- Results object must be properly formatted

**Postconditions**:
- Results are logged to file or console
- Timestamp is recorded

**Side Effects**: Creates log entries

### 6. execute_validation_suite(sample_queries: List[str])
**Purpose**: Execute a suite of validation queries

**Input**:
- `sample_queries` (List[str]): List of queries to validate

**Output**:
- Success: Summary of validation results for all queries
- Error: Exception if any validation fails

**Preconditions**:
- All individual validation functions must be available
- Qdrant and Cohere must be accessible

**Postconditions**:
- All queries are executed
- Summary report is generated

**Side Effects**:
- Multiple API calls to Cohere and Qdrant
- Multiple log entries created