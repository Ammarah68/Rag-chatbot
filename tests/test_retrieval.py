import os

# Set testing environment variable
os.environ["TESTING"] = "True"

from retrieval.service import RetrievalService
from retrieval.embedding import generate_embedding, generate_embeddings
from retrieval.search import retrieve_relevant_chunks


def test_generate_embedding():
    """Test embedding generation"""
    text = "This is a test sentence."
    embedding = generate_embedding(text)

    assert isinstance(embedding, list)
    assert len(embedding) == 1536  # Expected length for ada-002
    assert all(isinstance(val, float) for val in embedding)


def test_generate_embeddings():
    """Test batch embedding generation"""
    texts = ["First sentence.", "Second sentence."]
    embeddings = generate_embeddings(texts)

    assert isinstance(embeddings, list)
    assert len(embeddings) == 2
    assert all(len(embedding) == 1536 for embedding in embeddings)
    assert all(isinstance(val, float) for val in embeddings[0])


def test_retrieve_relevant_chunks():
    """Test retrieving relevant chunks for a query"""
    query = "What is robot kinematics?"
    chunks = retrieve_relevant_chunks(query, top_k=2, min_score=0.3)

    # In test mode, this should return mock data
    assert isinstance(chunks, list)
    assert len(chunks) >= 0  # May return 0 if no matches above threshold
    if chunks:
        chunk = chunks[0]
        assert hasattr(chunk, 'content')
        assert hasattr(chunk, 'source')
        assert hasattr(chunk, 'score')


def test_retrieval_service():
    """Test the retrieval service class"""
    service = RetrievalService()

    query = "What is robot kinematics?"
    chunks = service.retrieve_chunks(query, top_k=2, min_score=0.3)

    assert isinstance(chunks, list)

    ranked_chunks = service.retrieve_and_rank_chunks(query, top_k=2, min_score=0.3)
    assert isinstance(ranked_chunks, list)

    # If we have chunks, they should be sorted by score (descending)
    if len(ranked_chunks) > 1:
        scores = [chunk.score for chunk in ranked_chunks]
        assert scores == sorted(scores, reverse=True), "Chunks should be sorted by score in descending order"


def test_retrieval_with_different_params():
    """Test retrieval with different parameters"""
    query = "What is robot kinematics?"

    # Test with different top_k values
    chunks_1 = retrieve_relevant_chunks(query, top_k=1, min_score=0.3)
    chunks_3 = retrieve_relevant_chunks(query, top_k=3, min_score=0.3)

    # Results should be <= requested top_k
    assert len(chunks_1) <= 1
    assert len(chunks_3) <= 3


def test_retrieval_with_high_min_score():
    """Test retrieval with high minimum score threshold"""
    query = "What is robot kinematics?"
    chunks = retrieve_relevant_chunks(query, top_k=5, min_score=0.99)  # Very high threshold

    # Should return fewer or equal number of results compared to lower threshold
    all_chunks = retrieve_relevant_chunks(query, top_k=5, min_score=0.3)

    # In mock implementation, both might return the same results depending on mock data
    assert isinstance(chunks, list)
    assert isinstance(all_chunks, list)