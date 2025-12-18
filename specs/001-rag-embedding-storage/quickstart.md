# Quickstart: RAG Embedding and Vector Storage

## Prerequisites

- Python 3.11 or higher
- `uv` package manager installed
- Cohere API key
- Qdrant Cloud account or local instance

## Setup

1. **Create the backend directory:**
   ```bash
   mkdir backend
   cd backend
   ```

2. **Initialize the project with uv:**
   ```bash
   uv init
   # Or if starting fresh:
   mkdir backend && cd backend
   uv init .
   ```

3. **Install required dependencies:**
   ```bash
   uv pip install requests beautifulsoup4 cohere qdrant-client python-dotenv
   ```

4. **Create environment file:**
   ```bash
   touch .env
   ```

5. **Add environment variables to `.env`:**
   ```
   COHERE_API_KEY=your_cohere_api_key_here
   QDRANT_URL=your_qdrant_cluster_url
   QDRANT_API_KEY=your_qdrant_api_key
   ```

## Project Structure

```
backend/
├── main.py              # Main pipeline implementation
├── pyproject.toml       # Project configuration
├── .env                 # Environment variables
├── .gitignore           # Git ignore rules
└── requirements.txt     # Dependencies (if needed)
```

## Implementation Steps

1. **Create main.py with the required functions:**
   - Initialize backend project using `uv`
   - Deploy Docusaurus site and verify public content access
   - Extract and chunk module-wise text with metadata
   - Generate embeddings using Cohere models
   - Store and validate vectors in Qdrant collection

2. **Run the pipeline:**
   ```bash
   python main.py
   ```

## Verification

- Check that all modules 1-4 content was accessed from the Docusaurus site
- Verify text extraction and chunking worked with appropriate overlap
- Confirm embeddings were generated successfully using Cohere
- Validate that vectors were stored in Qdrant with proper metadata
- Ensure the re-runnable process works without duplicating vectors