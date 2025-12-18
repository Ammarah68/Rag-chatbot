from pydantic import BaseModel
from typing import Optional
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

class Settings(BaseModel):
    # API Configuration
    api_key: str = os.getenv("OPENAI_API_KEY", "")
    qdrant_host: str = os.getenv("QDRANT_HOST", "localhost")
    qdrant_port: int = int(os.getenv("QDRANT_PORT", "6333"))
    qdrant_collection_name: str = os.getenv("QDRANT_COLLECTION_NAME", "rag_embedding")
    embedding_model: str = os.getenv("EMBEDDING_MODEL", "text-embedding-ada-002")
    default_top_k: int = int(os.getenv("DEFAULT_TOP_K", "5"))
    default_min_score: float = float(os.getenv("DEFAULT_MIN_SCORE", "0.5"))
    api_key_header: str = os.getenv("API_KEY_HEADER", "X-API-Key")

    # Validation
    def model_post_init(self, __context):
        # Only validate API key if we're not in test mode
        import os
        if not self.api_key and os.getenv("TESTING") != "True" and os.getenv("FORCE_API_KEY") != "False":
            print("Warning: OPENAI_API_KEY environment variable not set. Some functionality may not work.")
        if self.default_top_k <= 0 or self.default_top_k > 20:
            raise ValueError("DEFAULT_TOP_K must be between 1 and 20")
        if self.default_min_score < 0.0 or self.default_min_score > 1.0:
            raise ValueError("DEFAULT_MIN_SCORE must be between 0.0 and 1.0")


def validate_config():
    """
    Validate the configuration at application startup
    """
    import os
    if os.getenv("TESTING") != "True":
        if not settings.api_key:
            print("WARNING: OPENAI_API_KEY not set. API functionality will be mocked.")
        if settings.qdrant_host == "localhost":
            print("WARNING: Using localhost for Qdrant. Make sure Qdrant is running or set QDRANT_HOST.")
    else:
        print("Running in test mode with mocked services.")

# Create settings instance
settings = Settings()