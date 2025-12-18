"""
Configuration module for RAG pipeline validation.

Handles environment variables and configuration settings for the validation process.
"""
import os
from typing import Optional


class ValidationConfig:
    """Configuration class for RAG pipeline validation."""

    def __init__(self):
        # Qdrant configuration
        self.qdrant_url: Optional[str] = os.getenv("QDRANT_URL")
        self.qdrant_api_key: Optional[str] = os.getenv("QDRANT_API_KEY")
        self.qdrant_host: str = os.getenv("QDRANT_HOST", "localhost")
        self.qdrant_port: int = int(os.getenv("QDRANT_PORT", "6333"))

        # Cohere configuration
        self.cohere_api_key: Optional[str] = os.getenv("COHERE_API_KEY")
        self.cohere_model: str = os.getenv("VALIDATION_MODEL", "embed-multilingual-v2.0")

        # Validation configuration
        self.collection_name: str = os.getenv("VALIDATION_COLLECTION", "rag_embedding")
        self.top_k: int = int(os.getenv("VALIDATION_TOP_K", "5"))
        self.similarity_threshold: float = float(os.getenv("VALIDATION_THRESHOLD", "0.7"))

        # Validate required environment variables
        self._validate_config()

    def _validate_config(self) -> None:
        """Validate that required configuration is present."""
        if not self.cohere_api_key:
            raise ValueError("COHERE_API_KEY environment variable is required for validation")

    def get_qdrant_params(self) -> dict:
        """Get parameters for Qdrant client initialization."""
        params = {}
        if self.qdrant_url and self.qdrant_api_key and self.qdrant_url.strip() and self.qdrant_api_key.strip():
            params["url"] = self.qdrant_url
            params["api_key"] = self.qdrant_api_key
        else:
            # Fallback to localhost
            params["host"] = self.qdrant_host
            params["port"] = self.qdrant_port
        return params


# Global configuration instance
config = ValidationConfig()