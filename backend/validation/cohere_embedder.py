"""
Cohere embedder module for RAG pipeline validation.

Implements Cohere embedding generation utility matching main.py patterns.
"""
import cohere
from typing import List
import logging

from .config import config

logger = logging.getLogger(__name__)

# Initialize Cohere client
cohere_client = cohere.Client(config.cohere_api_key)


def generate_query_embedding(query_text: str, model: str = None) -> List[float]:
    """
    Generate embedding for a query text using Cohere.

    Args:
        query_text: Text to generate embedding for
        model: Cohere model to use (uses config default if None)

    Returns:
        List of float values representing the embedding vector

    Raises:
        Exception: If API call fails
    """
    model = model or config.cohere_model

    if not query_text or not query_text.strip():
        raise ValueError("Query text cannot be empty")

    try:
        response = cohere_client.embed(
            texts=[query_text],
            model=model,
            input_type="search_query"  # Using search_query for query embeddings vs search_document for documents
        )
        embedding = response.embeddings[0]
        logger.info(f"Generated embedding for query (length: {len(embedding)})")
        return embedding
    except Exception as e:
        logger.error(f"Error generating embedding for query '{query_text[:50]}...': {e}")
        raise


def safe_generate_query_embedding(query_text: str, model: str = None) -> tuple:
    """
    Safely generate embedding for a query text, returning both embedding and success status.

    Args:
        query_text: Text to generate embedding for
        model: Cohere model to use (uses config default if None)

    Returns:
        tuple: (embedding or None, success status, error message or None)
    """
    try:
        embedding = generate_query_embedding(query_text, model)
        return embedding, True, None
    except Exception as e:
        error_msg = f"Cohere API error: {str(e)}"
        logger.error(error_msg)
        return None, False, error_msg


def embed_chunks(texts: List[str], model: str = None) -> List[List[float]]:
    """
    Generate embeddings for multiple text chunks using Cohere.

    Args:
        texts: List of text chunks to generate embeddings for
        model: Cohere model to use (uses config default if None)

    Returns:
        List of embedding vectors (each vector is a list of floats)

    Raises:
        Exception: If API call fails
    """
    model = model or config.cohere_model

    if not texts:
        return []

    try:
        response = cohere_client.embed(
            texts=texts,
            model=model,
            input_type="search_document"
        )
        embeddings = response.embeddings
        logger.info(f"Generated embeddings for {len(texts)} text chunks")
        return embeddings
    except Exception as e:
        logger.error(f"Error generating embeddings for {len(texts)} text chunks: {e}")
        raise