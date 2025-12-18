import os

# Set testing environment variable
os.environ["TESTING"] = "True"

from generation.service import call_llm_api, generate_response_from_context, calculate_confidence_score
from generation.prompt import build_rag_prompt, build_simple_rag_prompt
from api.models import SourceChunk


def test_build_rag_prompt():
    """Test building RAG prompt with context"""
    query = "What is robot kinematics?"
    mock_chunks = [
        SourceChunk(
            content="Robot kinematics is the study of motion in robotic systems.",
            source="robotics_textbook/chapter_1.md",
            score=0.85
        )
    ]

    prompt = build_rag_prompt(query, mock_chunks)

    assert isinstance(prompt, str)
    assert "Robot kinematics is the study of motion in robotic systems." in prompt
    assert query in prompt


def test_build_simple_rag_prompt():
    """Test building simple RAG prompt"""
    query = "What is robot kinematics?"
    mock_chunks = [
        SourceChunk(
            content="Robot kinematics is the study of motion in robotic systems.",
            source="robotics_textbook/chapter_1.md",
            score=0.85
        )
    ]

    prompt = build_simple_rag_prompt(query, mock_chunks)

    assert isinstance(prompt, str)
    assert "Robot kinematics is the study of motion in robotic systems." in prompt
    assert query in prompt


def test_build_rag_prompt_no_context():
    """Test building RAG prompt with no context"""
    query = "What is robot kinematics?"
    mock_chunks = []

    prompt = build_simple_rag_prompt(query, mock_chunks)

    assert isinstance(prompt, str)
    assert "No relevant context found" in prompt
    assert query in prompt


def test_call_llm_api():
    """Test calling LLM API (mocked in test mode)"""
    prompt = "What is robot kinematics?"
    response = call_llm_api(prompt)

    assert isinstance(response, str)
    assert "Mock response" in response
    assert prompt[:20] in response  # Should contain a portion of the prompt


def test_call_llm_api_with_temperature():
    """Test calling LLM API with temperature parameter"""
    prompt = "What is robot kinematics?"
    response = call_llm_api(prompt, temperature=0.9)

    assert isinstance(response, str)
    assert "Mock response" in response


def test_calculate_confidence_score():
    """Test confidence score calculation"""
    mock_chunks = [
        SourceChunk(
            content="Robot kinematics is the study of motion in robotic systems.",
            source="robotics_textbook/chapter_1.md",
            score=0.85
        ),
        SourceChunk(
            content="Forward kinematics calculates end effector position from joint angles.",
            source="robotics_textbook/chapter_2.md",
            score=0.92
        )
    ]

    confidence = calculate_confidence_score(mock_chunks)

    assert isinstance(confidence, float)
    assert 0.0 <= confidence <= 1.0
    # Should be average of the scores
    expected_avg = (0.85 + 0.92) / 2
    assert abs(confidence - expected_avg) < 0.01


def test_calculate_confidence_score_empty():
    """Test confidence score calculation with no chunks"""
    confidence = calculate_confidence_score([])

    assert confidence == 0.0


def test_generate_response_from_context():
    """Test generating response from context"""
    query = "What is robot kinematics?"
    mock_chunks = [
        SourceChunk(
            content="Robot kinematics is the study of motion in robotic systems.",
            source="robotics_textbook/chapter_1.md",
            score=0.85
        )
    ]

    response = generate_response_from_context(query, mock_chunks)

    assert isinstance(response, str)
    # In test mode, should return mock response


def test_generate_response_from_context_with_temperature():
    """Test generating response with different temperature"""
    query = "What is robot kinematics?"
    mock_chunks = [
        SourceChunk(
            content="Robot kinematics is the study of motion in robotic systems.",
            source="robotics_textbook/chapter_1.md",
            score=0.85
        )
    ]

    response = generate_response_from_context(query, mock_chunks, temperature=0.5)

    assert isinstance(response, str)
    # In test mode, should return mock response