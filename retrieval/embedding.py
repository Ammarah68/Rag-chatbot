import os
from typing import List
from config.settings import settings


def generate_embeddings(texts: List[str]) -> List[List[float]]:
    """
    Generate embeddings for a list of texts using OpenAI's embedding model
    If no API key is provided, returns mock embeddings for testing
    """
    if not settings.api_key or os.getenv("TESTING") == "True":
        # Return mock embeddings for testing
        import random
        embeddings = []
        for text in texts:
            # Generate a deterministic mock embedding based on the text
            # In a real scenario, this would call the actual embedding API
            mock_embedding = [hash(text + str(i)) % 1000 / 1000.0 for i in range(1536)]  # 1536 is the size for ada-002
            embeddings.append(mock_embedding)
        return embeddings
    else:
        # Use the real OpenAI API
        from openai import OpenAI
        from config.llm import get_openai_client

        client = get_openai_client()
        response = client.embeddings.create(
            input=texts,
            model=settings.embedding_model
        )

        embeddings = []
        for data in response.data:
            embeddings.append(data.embedding)

        return embeddings


def generate_embedding(text: str) -> List[float]:
    """
    Generate embedding for a single text
    """
    embeddings = generate_embeddings([text])
    return embeddings[0]