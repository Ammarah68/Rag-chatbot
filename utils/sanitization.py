import html
import re
from typing import Union


def sanitize_input(text: str) -> str:
    """
    Sanitize user input to prevent injection attacks
    """
    if not isinstance(text, str):
        raise TypeError("Input must be a string")

    # Remove null bytes which can be used in some injection attacks
    text = text.replace('\x00', '')

    # Remove control characters except common whitespace
    text = re.sub(r'[\x01-\x08\x0B\x0C\x0E-\x1F\x7F]', '', text)

    # Escape HTML characters to prevent XSS
    text = html.escape(text)

    # Additional sanitization can be added based on specific needs
    return text.strip()


def validate_query_length(query: str, max_length: int = 2000) -> str:
    """
    Validate and sanitize query length
    """
    if len(query) > max_length:
        raise ValueError(f"Query exceeds maximum length of {max_length} characters")

    return sanitize_input(query)


def sanitize_metadata(metadata: dict) -> dict:
    """
    Sanitize metadata dictionary
    """
    sanitized = {}
    for key, value in metadata.items():
        # Sanitize keys
        safe_key = sanitize_input(str(key))
        # Sanitize values based on type
        if isinstance(value, str):
            sanitized[safe_key] = sanitize_input(value)
        elif isinstance(value, (int, float, bool)):
            sanitized[safe_key] = value
        elif isinstance(value, dict):
            sanitized[safe_key] = sanitize_metadata(value)
        elif isinstance(value, list):
            sanitized[safe_key] = [sanitize_input(str(item)) if isinstance(item, str) else item for item in value]
        else:
            sanitized[safe_key] = str(value)

    return sanitized