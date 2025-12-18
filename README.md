# RAG Agent API

A FastAPI-based service that implements Retrieval-Augmented Generation (RAG) for question answering using vector search and OpenAI.

## Features

- REST API for querying textbook content with RAG
- Semantic search using vector embeddings
- Context-aware responses using OpenAI GPT models
- Configurable retrieval parameters
- Comprehensive API documentation

## Prerequisites

- Python 3.9+
- OpenAI API key
- Qdrant vector database (or use mock mode for testing)

## Installation

1. Clone the repository
2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Configuration

Create a `.env` file in the root directory with the following variables:

```env
# OpenAI Configuration
OPENAI_API_KEY=your_openai_api_key_here

# Qdrant Configuration
QDRANT_HOST=localhost
QDRANT_PORT=6333
QDRANT_COLLECTION_NAME=rag_embedding

# Application Configuration
EMBEDDING_MODEL=text-embedding-ada-002
DEFAULT_TOP_K=5
DEFAULT_MIN_SCORE=0.5
API_KEY_HEADER=X-API-Key

# Server Configuration
HOST=0.0.0.0
PORT=8000
```

### Environment Variables

- `OPENAI_API_KEY`: Your OpenAI API key (required for production)
- `QDRANT_HOST`: Host address of your Qdrant instance (default: localhost)
- `QDRANT_PORT`: Port of your Qdrant instance (default: 6333)
- `QDRANT_COLLECTION_NAME`: Name of the collection containing embeddings (default: rag_embedding)
- `EMBEDDING_MODEL`: Model used for generating embeddings (default: text-embedding-ada-002)
- `DEFAULT_TOP_K`: Default number of results to retrieve (default: 5)
- `DEFAULT_MIN_SCORE`: Default minimum similarity score (default: 0.5)
- `API_KEY_HEADER`: Header name for API key authentication (default: X-API-Key)
- `HOST`: Host to bind the server to (default: 0.0.0.0)
- `PORT`: Port to run the server on (default: 8000)

## Usage

### Running the Server

```bash
python main.py
```

Or with uvicorn:

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### API Endpoints

- `GET /` - Health check
- `GET /health` - Health check with timestamp
- `POST /query` - Query endpoint for RAG

### Query Endpoint

Send a POST request to `/query` with the following JSON payload:

```json
{
  "query": "Your question here",
  "top_k": 5,
  "min_score": 0.5,
  "include_sources": true,
  "temperature": 0.7
}
```

Parameters:
- `query`: The question to answer (required)
- `top_k`: Number of most similar chunks to retrieve (default: 5, range: 1-20)
- `min_score`: Minimum similarity threshold (default: 0.5, range: 0.0-1.0)
- `include_sources`: Whether to include source references (default: true)
- `temperature`: Creativity parameter for response generation (default: 0.7, range: 0.0-2.0)

Example response:

```json
{
  "answer": "The answer to your question...",
  "sources": [
    {
      "content": "Relevant text chunk...",
      "source": "source_document.md",
      "score": 0.85,
      "metadata": {"section": "1.2", "page": 15}
    }
  ],
  "confidence": 0.85,
  "query_time": 1.23,
  "model_used": "gpt-3.5-turbo"
}
```

## Testing

To run in test mode (with mocked services):

```bash
TESTING=True python main.py
```

This allows you to run the application without actual OpenAI or Qdrant services.

## Development

The project follows a modular architecture:

- `api/` - FastAPI endpoints and models
- `config/` - Configuration and settings
- `retrieval/` - Embedding generation and vector search
- `generation/` - LLM interaction and response generation
- `tests/` - Unit and integration tests
- `utils/` - Utility functions (sanitization, metrics, etc.)

## API Documentation

Interactive API documentation is available at:
- `/docs` - Swagger UI
- `/redoc` - ReDoc
- `/metrics` - Application metrics
- `/health` - Health check

## Deployment

### Production Deployment

1. Set up environment variables:
   ```bash
   export OPENAI_API_KEY=your_actual_api_key
   export QDRANT_HOST=your_qdrant_host
   export QDRANT_PORT=your_qdrant_port
   export QDRANT_COLLECTION_NAME=your_collection_name
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run the application:
   ```bash
   uvicorn main:app --host 0.0.0.0 --port 8000 --workers 4
   ```

### Using Docker (Optional)

```Dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

Build and run:
```bash
docker build -t rag-agent-api .
docker run -p 8000:8000 -e OPENAI_API_KEY=your_key rag-agent-api
```

## Operational Procedures

### Monitoring
- Check application health at `/health`
- Monitor metrics at `/metrics`
- Review logs for errors and performance issues

### Scaling
- Use multiple workers with uvicorn for better performance
- Implement load balancing for high-traffic scenarios
- Consider using a process manager like gunicorn in production

### Backup and Recovery
- Regularly backup your Qdrant vector database
- Keep API keys secure and rotate them periodically
- Maintain environment configuration backups

## License

[Specify your license here]