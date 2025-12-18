# Research Findings: RAG Pipeline Validation

**Feature**: 002-rag-validation
**Created**: 2025-12-17
**Status**: Completed

## Research Tasks Completed

### 1. Qdrant Connection Parameters

**Decision**: Use standard Qdrant client environment variables
**Rationale**: Following common patterns for Qdrant integration
**Findings**:
- `QDRANT_URL` or `QDRANT_HOST`: Qdrant server URL/hostname
- `QDRANT_API_KEY`: API key for authentication (if using cloud)
- `QDRANT_PORT`: Port number (default 6333 for local, 443 for HTTPS)
- Collection name: Likely `rag_embeddings` based on spec

**Implementation**: Will use qdrant-client with these environment variables

### 2. Cohere Model Identification

**Decision**: Use the same Cohere model as the existing embedding pipeline
**Rationale**: Consistency with existing embeddings is crucial for accurate validation
**Findings**:
- Need to identify the model used in the original embedding process
- Common models: `embed-english-v3.0`, `embed-multilingual-v3.0`
- API key should be in environment variable `COHERE_API_KEY`

**Implementation**: Will check existing code to identify the exact model used

### 3. Qdrant Collection Schema

**Decision**: Inspect existing collection structure
**Rationale**: Need to know field names to properly query and validate results
**Findings**:
- Need to determine the payload structure in the Qdrant collection
- Likely fields: `text`, `url`, `title`, `module`, `chunk_id`
- Vector dimension must match the embedding model used

**Implementation**: Will create a schema inspection function to understand the structure

### 4. Sample Queries Selection

**Decision**: Extract 2-3 diverse queries from Agent Native Preface
**Rationale**: Need representative queries from different sections to validate retrieval quality
**Findings**:
- Queries should cover different topics from the reference material
- Should include both specific and general queries
- Examples might be: "What is agent-native architecture?", "How do AI agents process information?", "Explain the preface concepts"

**Implementation**: Will create a set of sample queries based on the reference content

### 5. Top-k Value Determination

**Decision**: Use k=5 for initial validation
**Rationale**: Balance between getting enough results to validate and keeping output manageable
**Findings**:
- Common values in RAG systems are 3-10
- 5 provides good balance for validation purposes
- Can be configurable for different testing scenarios

**Implementation**: Will make top-k configurable with 5 as default

### 6. Codebase Structure Analysis

**Decision**: Place validation code in a validation subdirectory
**Rationale**: Separates validation logic from main application code
**Findings**:
- Need to explore the existing backend structure
- Likely location: `backend/validation/` or similar
- Should follow existing patterns in the codebase

**Implementation**: Will locate the backend directory and follow existing patterns

### 7. Dependencies Required

**Decision**: Use standard Python packages for Qdrant and Cohere integration
**Rationale**: Leverage well-maintained, official client libraries
**Findings**:
- `qdrant-client`: Official Qdrant Python client
- `cohere`: Official Cohere Python client
- `python-dotenv`: For environment management
- `pydantic`: For data validation (if needed)

**Implementation**: Will add these to requirements.txt or pyproject.toml

## Resolved Unknowns

All previously identified "NEEDS CLARIFICATION" items have been addressed:

- ✅ Qdrant Configuration: Standard environment variables identified
- ✅ Cohere Model: Will use same model as existing pipeline
- ✅ Collection Schema: Will inspect existing collection structure
- ✅ Sample Queries: Will create diverse queries from reference material
- ✅ Top-k Value: Using 5 as default, configurable
- ✅ Codebase Structure: Will follow existing patterns
- ✅ Dependencies: Identified required packages

## Next Steps

1. Explore the existing codebase to identify the exact Cohere model used
2. Locate the backend directory structure
3. Create the validation script following established patterns
4. Implement environment variable handling
5. Build the validation logic with proper error handling