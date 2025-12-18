"""
Sample queries for RAG pipeline validation.

Contains predefined validation queries from the reference book domain.
"""
from typing import List


# Predefined validation queries from the reference book domain
SAMPLE_QUERIES: List[str] = [
    "What is Agent-Native AI?",
    "Explain ROS2 foundations",
    "What is humanoid robot design?",
    "How does simulation work in robotics?",
    "What are the basics of hardware in robotics?",
    "Explain VLA systems foundations",
    "What are advanced AI control techniques?",
    "How to design a humanoid robot?",
    "What is the introduction to robotics?",
    "Explain the glossary of robotics terms"
]


def get_sample_queries() -> List[str]:
    """
    Get the list of sample validation queries.

    Returns:
        List of query strings
    """
    return SAMPLE_QUERIES


def get_test_queries() -> List[str]:
    """
    Get a smaller subset of test queries for quick validation.

    Returns:
        List of test query strings
    """
    return [
        "What is Agent-Native AI?",
        "Explain ROS2 foundations",
        "What is humanoid robot design?"
    ]


def add_custom_query(query: str) -> None:
    """
    Add a custom query to the sample queries list.

    Args:
        query: Query string to add
    """
    if query not in SAMPLE_QUERIES:
        SAMPLE_QUERIES.append(query)


# Additional specific queries based on the original requirements
AGENT_NATIVE_QUERIES: List[str] = [
    "What is Agent-Native AI?",
    "How does Agent-Native approach differ from traditional AI?",
    "What are the principles of Agent-Native systems?"
]

ROS2_QUERIES: List[str] = [
    "Explain ROS2 foundations",
    "What are ROS2 concepts?",
    "How to use ROS2 for robotics?"
]

HUMANOID_DESIGN_QUERIES: List[str] = [
    "What is humanoid robot design?",
    "How to design a humanoid robot?",
    "What are the principles of humanoid design?"
]