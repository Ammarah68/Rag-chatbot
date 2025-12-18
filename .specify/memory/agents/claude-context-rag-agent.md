# RAG Agent API Technology Stack

## Frameworks & Libraries
- **FastAPI**: Modern, fast web framework for building APIs with Python 3.7+ based on standard Python type hints
- **OpenAI SDK**: Official Python library for interacting with OpenAI's API for generating responses
- **Qdrant Client**: Python client for Qdrant vector database for semantic search and retrieval
- **Pydantic**: Data validation and settings management using Python type annotations
- **Python-dotenv**: Reads key-value pairs from a .env file and adds them to environment variables

## Core Components
- **API Layer**: FastAPI application with `/query` endpoint for accepting user queries
- **Retrieval Layer**: Embedding generation and vector search functionality using Qdrant
- **Generation Layer**: OpenAI SDK integration for response generation with retrieved context
- **Configuration Layer**: Environment-based settings management for API keys and service endpoints

## Data Models
- **QueryRequest**: Input model with query text, top_k, min_score, include_sources, and temperature parameters
- **QueryResponse**: Output model containing answer, sources, confidence, query_time, and model_used
- **SourceChunk**: Individual retrieved text chunk with content, source, score, and metadata

## API Contract
- **Endpoint**: POST `/query` for processing user queries
- **Response Format**: JSON with answer, sources array, confidence score, and performance metrics
- **Error Handling**: Standard HTTP status codes with detailed error messages
- **Authentication**: API key-based authentication via X-API-Key header

## Architecture Patterns
- **RAG Pattern**: Retrieval-Augmented Generation combining vector search with AI generation
- **RESTful Design**: Standard HTTP methods and status codes
- **Environment Configuration**: Externalized configuration via environment variables
- **Async Processing**: Asynchronous operations for improved performance