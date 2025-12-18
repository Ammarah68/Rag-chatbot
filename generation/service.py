import os
from typing import List, Optional
from config.llm import get_openai_client
from config.settings import settings
from api.models import SourceChunk


def call_llm_api(prompt: str, temperature: float = 0.7) -> str:
    """
    Call OpenAI API to generate a response
    If no API key is provided, returns a mock response for testing
    """
    if not settings.api_key or os.getenv("TESTING") == "True":
        # Return a mock response for testing
        return f"Mock response to: '{prompt[:50]}...'[TRUNCATED]'. This is a simulated response for testing purposes."

    # Use the real OpenAI API
    client = get_openai_client()

    response = client.chat.completions.create(
        model="gpt-3.5-turbo",  # Using gpt-3.5-turbo as default, can be configured
        messages=[
            {"role": "system", "content": "You are a helpful assistant that answers questions based on provided context."},
            {"role": "user", "content": prompt}
        ],
        temperature=temperature,
        max_tokens=1000  # Adjust as needed
    )

    return response.choices[0].message.content


def assemble_context_for_generation(context_chunks: List[SourceChunk], max_tokens: int = 3000) -> str:
    """
    Assemble retrieved chunks into context for generation, with token limiting
    """
    if not context_chunks:
        return ""

    # Sort chunks by relevance score (highest first)
    sorted_chunks = sorted(context_chunks, key=lambda x: x.score or 0, reverse=True)

    assembled_context = ""
    for chunk in sorted_chunks:
        chunk_text = f"Source: {chunk.source}\nContent: {chunk.content}\n\n"
        if len(assembled_context) + len(chunk_text) > max_tokens:
            # If adding this chunk would exceed the limit, stop here
            break
        assembled_context += chunk_text

    return assembled_context


def calculate_confidence_score(context_chunks: List[SourceChunk]) -> Optional[float]:
    """
    Calculate confidence score based on the relevance of retrieved chunks
    """
    if not context_chunks:
        return 0.0  # No context means low confidence

    # Calculate average score of all chunks
    avg_score = sum(chunk.score for chunk in context_chunks if chunk.score) / len(context_chunks)

    # Normalize to 0-1 range
    return min(1.0, max(0.0, avg_score))


def generate_response_from_context(
    query: str,
    context_chunks: List[SourceChunk],
    temperature: float = 0.7
) -> str:
    """
    Generate a response using the query and retrieved context
    """
    from generation.prompt import build_simple_rag_prompt

    # Build the prompt with context
    prompt = build_simple_rag_prompt(query, context_chunks)

    # Call the LLM API
    response = call_llm_api(prompt, temperature)

    return response