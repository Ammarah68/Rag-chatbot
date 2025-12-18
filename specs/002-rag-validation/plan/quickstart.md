# Quickstart Guide: RAG Pipeline Validation

**Feature**: 002-rag-validation
**Created**: 2025-12-17
**Status**: Draft

## Overview

This guide provides instructions for setting up and running the RAG pipeline validation system. The validation process connects to Qdrant, executes sample queries using the Cohere embedding model, retrieves results, and validates their accuracy.

## Prerequisites

- Python 3.13 or higher
- Access to Cohere API (API key required)
- Access to Qdrant instance (cloud or local)
- Valid `rag_embedding` collection with data

## Environment Setup

1. **Set Environment Variables**:
   ```bash
   export COHERE_API_KEY="your-cohere-api-key"
   export QDRANT_URL="your-qdrant-url"  # Optional for local instances
   export QDRANT_API_KEY="your-qdrant-api-key"  # Optional for local instances
   ```

2. **Install Dependencies** (if not already installed):
   ```bash
   cd backend
   pip install -r requirements.txt  # or use uv if available
   ```

## Basic Usage

### 1. Run Validation Script

```bash
cd backend
python -m validation.qdrant_validator
```

### 2. Run with Custom Parameters

```bash
cd backend
python -m validation.qdrant_validator --top-k 5 --queries "What is ROS2?" "Explain simulation concepts"
```

## Configuration Options

### Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `COHERE_API_KEY` | API key for Cohere embedding service | Required |
| `QDRANT_URL` | URL for Qdrant cloud instance | Optional |
| `QDRANT_API_KEY` | API key for Qdrant authentication | Optional |
| `QDRANT_HOST` | Host for local Qdrant (if not using URL) | localhost |
| `QDRANT_PORT` | Port for local Qdrant | 6333 |
| `VALIDATION_TOP_K` | Number of results to retrieve | 5 |
| `VALIDATION_MODEL` | Cohere model for embeddings | embed-multilingual-v2.0 |

### Command Line Options

- `--top-k`: Number of results to retrieve (default: 5)
- `--queries`: Specific queries to test (default: predefined sample queries)
- `--collection`: Qdrant collection name (default: rag_embedding)
- `--threshold`: Similarity threshold for relevance (default: 0.7)

## Sample Validation Process

1. **Connect to Qdrant**: Establish connection using environment variables
2. **Load Sample Queries**: Use predefined or custom queries
3. **Generate Embeddings**: Create embeddings for each query using Cohere
4. **Perform Search**: Execute vector similarity search in Qdrant
5. **Validate Results**: Check if retrieved content matches expectations
6. **Log Outcomes**: Record query, results, and similarity scores

## Expected Output

The validation will produce output similar to:

```
Validation Results:
Query: "What is ROS2?"
Top-3 Results:
1. Similarity: 0.85, Text: "ROS2 is a flexible framework for writing robot applications..."
   URL: https://example.com/ros2-foundations
   Module: module-2-ros2
2. Similarity: 0.78, Text: "The Robot Operating System 2 (ROS2) provides..."
   URL: https://example.com/ros2-intro
   Module: introduction
3. Similarity: 0.72, Text: "Key features of ROS2 include improved security..."
   URL: https://example.com/ros2-features
   Module: module-2-ros2

Validation Status: PASSED (80% relevance threshold met)
Execution Time: 1.2 seconds
```

## Troubleshooting

### Common Issues

1. **Connection Error**:
   - Verify QDRANT_URL and QDRANT_API_KEY are set correctly
   - Check that Qdrant instance is accessible

2. **API Key Error**:
   - Confirm COHERE_API_KEY is valid and set
   - Check Cohere account for API access

3. **No Results Returned**:
   - Verify the `rag_embedding` collection has data
   - Check that the collection name matches expectations

### Debugging

Enable detailed logging by setting:
```bash
export LOG_LEVEL=DEBUG
```

## Next Steps

1. Run the full validation suite to test pipeline functionality
2. Review logs to ensure results meet quality standards
3. Adjust parameters if needed based on validation outcomes
4. Integrate validation into CI/CD pipeline for ongoing quality assurance