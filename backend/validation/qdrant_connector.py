"""
Qdrant connector module for RAG pipeline validation.

Implements Qdrant connection utility matching main.py patterns.
"""
from qdrant_client import QdrantClient
from qdrant_client.http import models
from typing import Optional
import logging

from .config import config

logger = logging.getLogger(__name__)


def connect_to_qdrant() -> QdrantClient:
    """
    Establish connection to Qdrant using environment variables.

    Returns:
        QdrantClient: Connected Qdrant client object

    Raises:
        ValueError: If required environment variables are missing
    """
    try:
        qdrant_params = config.get_qdrant_params()
        client = QdrantClient(**qdrant_params)

        # Verify connection by getting collections
        client.get_collections()

        if config.qdrant_url:
            logger.info("Connected to Qdrant cloud instance")
        else:
            logger.info("Connected to local Qdrant instance")

        return client
    except Exception as e:
        logger.error(f"Failed to connect to Qdrant: {e}")
        raise


def safe_connect_to_qdrant() -> tuple:
    """
    Safely establish connection to Qdrant, returning both client and success status.

    Returns:
        tuple: (client or None, success status, error message or None)
    """
    try:
        client = connect_to_qdrant()
        return client, True, None
    except Exception as e:
        error_msg = f"Qdrant connection failed: {str(e)}"
        logger.error(error_msg)
        return None, False, error_msg


def verify_collection_exists(client: QdrantClient, collection_name: Optional[str] = None) -> bool:
    """
    Verify that the specified Qdrant collection exists.

    Args:
        client: Qdrant client instance
        collection_name: Name of collection to verify (uses config default if None)

    Returns:
        bool: True if collection exists, False otherwise
    """
    collection_name = collection_name or config.collection_name

    try:
        collections = client.get_collections()
        collection_names = [c.name for c in collections.collections]

        if collection_name in collection_names:
            logger.info(f"Collection '{collection_name}' exists and is accessible")
            return True
        else:
            logger.error(f"Collection '{collection_name}' does not exist")
            return False
    except Exception as e:
        logger.error(f"Error verifying collection '{collection_name}': {e}")
        return False


def perform_similarity_search(
    client: QdrantClient,
    query_embedding: list,
    top_k: Optional[int] = None,
    collection_name: Optional[str] = None
) -> list:
    """
    Execute vector similarity search in Qdrant.

    Args:
        client: Qdrant client instance
        query_embedding: Query embedding vector
        top_k: Number of results to return (uses config default if None)
        collection_name: Collection name to search (uses config default if None)

    Returns:
        list: List of PointStruct objects with payload and similarity scores
    """
    top_k = top_k or config.top_k
    collection_name = collection_name or config.collection_name

    try:
        search_results = client.search(
            collection_name=collection_name,
            query_vector=query_embedding,
            limit=top_k,
            with_payload=True
        )

        logger.info(f"Performed similarity search, retrieved {len(search_results)} results")
        return search_results
    except Exception as e:
        logger.error(f"Error performing similarity search: {e}")
        raise