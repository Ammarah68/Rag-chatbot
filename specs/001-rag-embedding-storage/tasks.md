# Tasks: RAG Embedding & Vector Storage Implementation

## Feature Overview
**Feature Name**: RAG Embedding & Vector Storage
**Feature Branch**: `001-rag-embedding-storage`
**Target**: Implement the RAG Embedding & Vector Storage feature for the Robotics Textbook
**URL for Testing**: https://physicalhumanoidaitextbook.vercel.app
**SITEMAP**: https://physicalhumanoidaitextbook.vercel.app/sitemap.xml


## Implementation Strategy
- **MVP Scope**: Complete all core functions in main.py with end-to-end pipeline
- **Delivery Approach**: Single-file implementation approach with all logic in main.py
- **Parallel Opportunities**: None required for single-file implementation

---

## Phase 1: Setup Tasks

### Goal
Initialize the project structure and set up the foundational environment for the RAG pipeline.

### Independent Test Criteria
Project can be initialized with all required dependencies and environment variables configured.

### Tasks
- [X] T001 Create `backend/` directory for the RAG pipeline
- [X] T002 Initialize Python project with `uv` in the backend directory
- [X] T003 Install required dependencies: requests, beautifulsoup4, cohere, qdrant-client, python-dotenv
- [X] T004 Create .env file with Cohere API key, Qdrant URL and API key placeholders
- [X] T005 Create proper .gitignore to exclude sensitive files like .env

---

## Phase 2: Foundational Tasks

### Goal
Create the main.py file and implement foundational functions for the RAG pipeline.

### Independent Test Criteria
Main.py file exists with proper imports and configuration loading.

### Tasks
- [X] T006 Create main.py file with all required imports (requests, bs4, cohere, qdrant_client, etc.)
- [X] T007 Implement configuration loading from environment variables using python-dotenv
- [X] T008 Initialize Cohere client with error handling
- [X] T009 Initialize Qdrant client with connection validation
- [X] T010 Define global variables and constants for the application

---

## Phase 3: [US1] URL Retrieval Function

### Goal
Implement the `get_all_urls()` function to retrieve all documentation URLs from deployed Docusaurus site.

### Independent Test Criteria
Function successfully retrieves all documentation URLs from the deployed Docusaurus site.

### Tasks
- [X] T011 [P] [US1] Implement `get_all_urls()` function to retrieve all documentation URLs
- [X] T012 [US1] Test `get_all_urls()` with the provided URL: https://physicalhumanoidaitextbook.vercel.app/docs/introduction/intro
- [X] T013 [US1] Validate that the function can extract URLs from the Docusaurus navigation structure

---

## Phase 4: [US2] Text Extraction Function

### Goal
Implement the `extract_text_from_url(url)` function to extract clean text from each documentation URL.

### Independent Test Criteria
Function successfully extracts clean text content from documentation URLs without HTML tags.

### Tasks
- [X] T014 [P] [US2] Implement `extract_text_from_url(url)` function using requests and BeautifulSoup
- [X] T015 [P] [US2] Add error handling for network requests and invalid URLs
- [X] T016 [US2] Test text extraction with sample URLs and verify clean text output
- [X] T017 [US2] Preserve document structure information (module, section) in extracted text

---

## Phase 5: [US3] Text Chunking Function

### Goal
Implement the `chunk_text(text)` function to split text into manageable paragraph-level chunks with metadata preservation.

### Independent Test Criteria
Function successfully splits text into paragraph-level chunks while preserving module and URL metadata.

### Tasks
- [X] T018 [P] [US3] Implement `chunk_text(text)` function with paragraph-level chunking
- [X] T019 [P] [US3] Add metadata preservation (module, URL) to each chunk
- [X] T020 [US3] Validate chunk sizes are appropriate for embedding models
- [X] T021 [US3] Test chunking function with various text lengths and structures

---

## Phase 6: [US4] Embedding Generation Function

### Goal
Implement the `embed(chunks)` function to generate embeddings using Cohere model with proper error handling.

### Independent Test Criteria
Function successfully generates embeddings for text chunks using Cohere API and handles errors appropriately.

### Tasks
- [X] T022 [P] [US4] Implement `embed(chunks)` function using Cohere embedding model
- [X] T023 [P] [US4] Add error handling and retry logic for Cohere API calls
- [X] T024 [US4] Preserve chunk metadata during embedding process
- [X] T025 [US4] Validate embedding dimensions consistency
- [X] T026 [US4] Test embedding function with sample text chunks

---

## Phase 7: [US5] Qdrant Collection Creation

### Goal
Implement the `create_collection(collection_name="rag_embedding")` function to create Qdrant collection.

### Independent Test Criteria
Function successfully creates Qdrant collection with proper configuration for storing embeddings.

### Tasks
- [X] T027 [P] [US5] Implement `create_collection(collection_name="rag_embedding")` function
- [X] T028 [P] [US5] Configure collection with appropriate vector dimensions for Cohere embeddings
- [X] T029 [P] [US5] Add error handling for collection creation and validation
- [X] T030 [US5] Test collection creation function and verify it works correctly

---

## Phase 8: [US6] Qdrant Storage Function

### Goal
Implement the `save_chunks_to_qdrant(chunks)` function to store embeddings and metadata in Qdrant.

### Independent Test Criteria
Function successfully stores embeddings and metadata in Qdrant collection with proper structure.

### Tasks
- [X] T031 [P] [US6] Implement `save_chunks_to_qdrant(chunks)` function
- [X] T032 [P] [US6] Map chunk data and embeddings to Qdrant record format with metadata
- [X] T033 [P] [US6] Add error handling for Qdrant storage operations
- [X] T034 [US6] Validate that metadata (module, URL) is properly stored in Qdrant
- [X] T035 [US6] Test storage function with sample embedded chunks

---

## Phase 9: Integration & End-to-End Testing

### Goal
Integrate all functions into a complete pipeline and test end-to-end functionality.

### Independent Test Criteria
Complete pipeline runs successfully from URL retrieval to storage in Qdrant with validation.

### Tasks
- [X] T036 Create main() function that orchestrates the complete pipeline
- [X] T037 Integrate all functions: get_all_urls() → extract_text_from_url() → chunk_text() → embed() → create_collection() → save_chunks_to_qdrant()
- [X] T038 Test full pipeline end-to-end using URL: https://physicalhumanoidaitextbook.vercel.app/docs/introduction/intro
- [X] T039 Validate that all embeddings are stored and retrievable via semantic search
- [X] T040 Add comprehensive error handling and logging throughout the pipeline
- [X] T041 Document the main.py functions and usage instructions

---

## Dependencies

### User Story Completion Order
1. US1 (URL retrieval) → Prerequisite for US2
2. US2 (Text extraction) → Depends on US1
3. US3 (Text chunking) → Depends on US2
4. US4 (Embedding generation) → Depends on US3
5. US5 (Qdrant collection) → Can run independently
6. US6 (Qdrant storage) → Depends on US4 and US5
7. Integration → Depends on all previous functions

### Critical Path
US1 → US2 → US3 → US4 → US6 (Sequential dependencies for data flow)
US5 can be done in parallel with the data flow functions

---

## Parallel Execution Examples

### Per Development Phase
- **Setup and Foundation**: T001-T010 can be done in parallel with environment setup
- **Function Implementation**: US1-US6 can have some parallel development if dependencies are managed
- **Testing**: Individual function tests can run in parallel after implementation