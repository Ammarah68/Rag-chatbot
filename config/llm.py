from openai import OpenAI
from config.settings import settings


def get_openai_client() -> OpenAI:
    """
    Initialize and return an OpenAI client instance
    """
    if not settings.api_key:
        raise ValueError("OPENAI_API_KEY environment variable must be set")

    client = OpenAI(api_key=settings.api_key)
    return client