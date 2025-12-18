import os
from typing import Optional
from config.settings import settings


class MockQdrantClient:
    """Mock Qdrant client for testing purposes"""

    def __init__(self):
        self.collections = {}
        # Add some mock data for testing
        self.collections[settings.qdrant_collection_name] = [
            {
                "id": 1,
                "vector": [0.1] * 1536,  # Mock embedding
                "payload": {
                    "content": "Robot kinematics is the study of the motion of robotic mechanisms without considering the forces that cause the motion.",
                    "source": "robotics_textbook/chapter_3.md",
                    "metadata": {"section": "3.1", "page": 45}
                },
                "score": 0.9
            },
            {
                "id": 2,
                "vector": [0.2] * 1536,  # Mock embedding
                "payload": {
                    "content": "Forward kinematics involves calculating the position and orientation of the end effector based on the joint angles using transformation matrices.",
                    "source": "robotics_textbook/chapter_3.md",
                    "metadata": {"section": "3.2", "page": 47}
                },
                "score": 0.85
            },
            {
                "id": 3,
                "vector": [0.15] * 1536,  # Mock embedding
                "payload": {
                    "content": "Inverse kinematics is the process of determining the joint parameters that achieve a desired position and orientation of the end effector.",
                    "source": "robotics_textbook/chapter_3.md",
                    "metadata": {"section": "3.3", "page": 52}
                },
                "score": 0.8
            }
        ]

    def get_collections(self):
        return list(self.collections.keys())

    def search(self, collection_name, query_vector, limit, score_threshold=0.0, query_filter=None):
        """Mock search function that returns relevant results based on cosine similarity"""
        import math

        if collection_name not in self.collections:
            return []

        collection = self.collections[collection_name]

        # Calculate cosine similarity between query vector and stored vectors
        def cosine_similarity(v1, v2):
            dot_product = sum(a * b for a, b in zip(v1, v2))
            magnitude_v1 = math.sqrt(sum(a * a for a in v1))
            magnitude_v2 = math.sqrt(sum(b * b for b in v2))
            if magnitude_v1 == 0 or magnitude_v2 == 0:
                return 0
            return dot_product / (magnitude_v1 * magnitude_v2)

        # Calculate scores for all items in the collection
        scored_results = []
        for item in collection:
            similarity = cosine_similarity(query_vector, item["vector"])
            if similarity >= score_threshold:
                # Adjust the score to be based on similarity but also include the original score
                adjusted_score = (similarity + item["score"]) / 2
                if adjusted_score >= score_threshold:
                    # Create a mock result object similar to Qdrant's result
                    class MockResult:
                        def __init__(self, item, score):
                            self.id = item["id"]
                            self.score = score
                            self.payload = item["payload"]
                    scored_results.append(MockResult(item, adjusted_score))

        # Sort by score in descending order and return top 'limit' results
        scored_results.sort(key=lambda x: x.score, reverse=True)
        return scored_results[:limit]


def get_qdrant_client():
    """
    Initialize and return a Qdrant client instance
    If in testing mode or connection fails, return a mock client
    """
    if os.getenv("TESTING") == "True":
        return MockQdrantClient()

    try:
        from qdrant_client import QdrantClient
        client = QdrantClient(
            host=settings.qdrant_host,
            port=settings.qdrant_port,
        )
        # Test the connection
        client.get_collections()
        return client
    except Exception as e:
        if settings.qdrant_host == "localhost" and os.getenv("TESTING") != "True":
            print(f"Warning: Could not connect to Qdrant at {settings.qdrant_host}:{settings.qdrant_port}. Using mock client for testing.")
            return MockQdrantClient()
        else:
            raise ConnectionError(f"Failed to connect to Qdrant at {settings.qdrant_host}:{settings.qdrant_port}") from e


def initialize_qdrant_collection(client, collection_name: str, vector_size: int = 1536):
    """
    Initialize the Qdrant collection if it doesn't exist
    Vector size 1536 is for OpenAI's text-embedding-ada-002
    """
    # For mock client, we don't need to do anything as collections are pre-populated
    # For real client, we would call the appropriate methods
    pass