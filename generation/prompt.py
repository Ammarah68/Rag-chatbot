from typing import List
from api.models import SourceChunk


def build_rag_prompt(query: str, context_chunks: List[SourceChunk], include_sources: bool = True) -> str:
    """
    Build a system prompt using retrieved chunks as context
    """
    # Build context from retrieved chunks
    context = ""
    if context_chunks:
        context += "Relevant context:\n"
        for i, chunk in enumerate(context_chunks, 1):
            context += f"\n{i}. Source: {chunk.source}\n"
            context += f"   Content: {chunk.content}\n"
            if chunk.score:
                context += f"   Relevance Score: {chunk.score:.3f}\n"

    # Build the final prompt
    if context:
        system_prompt = f"""You are an AI assistant with access to a knowledge base. Use the provided context to answer the user's question accurately.
If the context doesn't contain information to answer the question, say so clearly.

{context}

User Question: {query}

Please provide a comprehensive answer based on the context provided. If sources are available, mention them in your response.
"""
    else:
        system_prompt = f"""You are an AI assistant. The user asked: {query}

Note: No relevant context was found in the knowledge base to answer this question.
"""

    return system_prompt


def build_simple_rag_prompt(query: str, context_chunks: List[SourceChunk]) -> str:
    """
    Build a simpler RAG prompt that combines query and context
    """
    if not context_chunks:
        return f"Question: {query}\n\nNo relevant context found in the knowledge base."

    context_text = "\n\n".join([f"Context {i+1}: {chunk.content}" for i, chunk in enumerate(context_chunks)])

    return f"""Based on the following context, answer the question:

Context:
{context_text}

Question: {query}

Answer:"""