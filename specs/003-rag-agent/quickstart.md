# Quickstart Guide: RAG Agent API

## Overview
This guide will help you quickly set up and start using the RAG Agent API for querying textbook content with retrieval-augmented generation.

## Prerequisites
- Python 3.9+
- OpenAI API key
- Access to Qdrant vector database
- Existing embeddings in the vector database (from previous specs)

## Installation

### 1. Clone the Repository
```bash
git clone <repository-url>
cd rag-agent-api
```

### 2. Set Up Virtual Environment
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install fastapi uvicorn openai qdrant-client pydantic python-dotenv
```

## Configuration

### 1. Environment Variables
Create a `.env` file in the project root:

```env
OPENAI_API_KEY=your_openai_api_key_here
QDRANT_HOST=your_qdrant_host
QDRANT_PORT=6333
QDRANT_COLLECTION_NAME=your_collection_name
EMBEDDING_MODEL=text-embedding-ada-002
DEFAULT_TOP_K=5
DEFAULT_MIN_SCORE=0.5
API_KEY=your_api_key_for_authentication
```

### 2. Verify Configuration
Ensure your vector database contains embeddings created with the same model specified in `EMBEDDING_MODEL`.

## Basic Usage

### 1. Start the Server
```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### 2. Send a Query
```bash
curl -X POST http://localhost:8000/query \
  -H "Content-Type: application/json" \
  -H "X-API-Key: your_api_key_for_authentication" \
  -d '{
    "query": "What are the key principles of robot kinematics?",
    "top_k": 3,
    "min_score": 0.6
  }'
```

### 3. Expected Response
```json
{
  "answer": "Robot kinematics deals with the study of motion in robotic systems...",
  "sources": [
    {
      "content": "Forward kinematics involves calculating the end effector position from joint angles...",
      "source": "robot-kinematics/chapter-2.md",
      "score": 0.85,
      "chunk_id": "chunk-123"
    }
  ],
  "confidence": 0.92,
  "query_time": 1.25
}
```

## Advanced Configuration

### Custom Parameters
You can customize the query behavior:

```bash
curl -X POST http://localhost:8000/query \
  -H "Content-Type: application/json" \
  -H "X-API-Key: your_api_key_for_authentication" \
  -d '{
    "query": "Explain PID controllers in robotics",
    "top_k": 5,
    "min_score": 0.7,
    "include_sources": true,
    "temperature": 0.3
  }'
```

### Health Check
Verify the service is running:
```bash
curl http://localhost:8000/health
```

## Troubleshooting

### Common Issues

1. **Connection Errors**: Verify Qdrant is running and accessible
2. **API Key Issues**: Ensure OpenAI and API keys are correctly configured
3. **Empty Results**: Check that your vector database contains relevant embeddings
4. **Slow Responses**: Consider reducing `top_k` or optimizing your embedding model

### Logging
The application logs to stdout by default. Check the server logs for detailed error information.

## Next Steps

1. Integrate the API into your application
2. Customize the prompt templates for domain-specific responses
3. Implement caching for frequently asked questions
4. Add monitoring and alerting for production deployments