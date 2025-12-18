# Data Model: RAG Embedding and Vector Storage

## Entities

### TextbookContent
- **Description**: Represents the raw content from Docusaurus modules, including text, metadata, and source references
- **Fields**:
  - `url` (string): The source URL of the content
  - `module_id` (string): Identifier for the module this content belongs to
  - `section` (string): Section or chapter name within the module
  - `raw_text` (string): The original text content before processing
  - `last_updated` (datetime): Timestamp of when this content was last updated
- **Validation**: URL must be valid and accessible, module_id must be in the range of expected modules (1-4)
- **Relationships**: One-to-many with TextChunk (one content page can produce multiple text chunks)

### TextChunk
- **Description**: Represents a processed segment of textbook content with overlap information and sequence position
- **Fields**:
  - `id` (string): Unique identifier for this chunk
  - `content` (string): The actual text content of the chunk
  - `source_url` (string): Reference to the source URL
  - `module_id` (string): Module identifier this chunk belongs to
  - `section` (string): Section or chapter name
  - `chunk_index` (integer): Sequential index of this chunk within the source
  - `overlap_with_next` (string): Overlapping text with the next chunk (if applicable)
  - `token_count` (integer): Number of tokens in the chunk
- **Validation**: Content length must be within API limits (typically < 4000 tokens)
- **Relationships**: One-to-one with EmbeddingVector (one chunk has one embedding vector)

### EmbeddingVector
- **Description**: Contains the semantic vector representation plus metadata (module, section, source URL)
- **Fields**:
  - `chunk_id` (string): Reference to the source TextChunk
  - `vector` (array of floats): The actual embedding vector
  - `model_used` (string): Name of the embedding model used (e.g., "embed-multilingual-v2.0")
  - `dimensionality` (integer): Number of dimensions in the vector
  - `created_at` (datetime): Timestamp when the embedding was generated
  - `metadata` (object): Contains module, section, source URL, and other contextual data
- **Validation**: Vector must have consistent dimensionality across all embeddings
- **Relationships**: One-to-one with TextChunk (one embedding vector for one chunk), one-to-one with QdrantRecord (one embedding becomes one record)

### QdrantRecord
- **Description**: Represents a stored entry in Qdrant containing the embedding vector and associated metadata
- **Fields**:
  - `id` (string): Unique identifier in Qdrant (matches chunk_id)
  - `payload` (object): Contains metadata like module_id, section, source_url, chunk_index
  - `vector` (array of floats): The embedding vector
  - `collection_name` (string): Name of the Qdrant collection
- **Validation**: Must include all required metadata fields
- **Relationships**: One-to-one with EmbeddingVector (one record per embedding)

## State Transitions

### Content Processing Pipeline
1. **Content Discovery**: TextbookContent is identified from Docusaurus site
2. **Text Extraction**: TextbookContent → TextChunk (via extraction and chunking process)
3. **Embedding Generation**: TextChunk → EmbeddingVector (via Cohere API)
4. **Storage**: EmbeddingVector → QdrantRecord (via Qdrant client)

## Validation Rules from Requirements

- Text chunks must include overlap as specified (FR-003)
- Each chunk must include module, section, and source URL metadata (FR-006)
- All processed content must be stored in Qdrant with 99% availability (SC-004)
- System must support re-runnable processing without duplicating vectors (FR-010)
- Chunks must be generated deterministically with consistent overlap patterns (SC-002)