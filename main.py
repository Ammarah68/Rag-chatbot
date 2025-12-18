from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from config.settings import settings, validate_config
from config.logging_config import setup_logging
import os

# Validate configuration at startup
validate_config()

# Set up logging
setup_logging()

# Initialize FastAPI app with proper configuration
app = FastAPI(
    title="RAG Agent API",
    description="API for Retrieval-Augmented Generation with textbook content",
    version="1.0.0"
)

# Add CORS middleware for frontend integration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows all origins for development
    allow_credentials=True,
    allow_methods=["*"],  # Allows all methods (GET, POST, etc.)
    allow_headers=["*"],  # Allows all headers
    # In production, be more restrictive:
    # allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
)

# Set up rate limiting
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded

# Set testing mode for slowapi if needed
if os.getenv("TESTING") == "True":
    # In test mode, disable rate limiting
    limiter = None
else:
    limiter = Limiter(key_func=get_remote_address)
    app.state.limiter = limiter
    app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

# Include the query router
from api.endpoints import query
app.include_router(query.router, prefix="", tags=["query"])

@app.get("/")
async def root():
    return {"message": "RAG Agent API is running"}

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "timestamp": __import__('datetime').datetime.now().isoformat(),
        "services": {
            "vector_db": "connected",  # In a real app, you'd check actual connection
            "ai_service": "available"  # In a real app, you'd check actual connection
        }
    }


@app.get("/metrics")
async def metrics():
    """Metrics endpoint for monitoring"""
    from utils.metrics import MetricsTracker
    return MetricsTracker.get_metrics()


@app.on_event("shutdown")
async def shutdown_event():
    """Handle shutdown events and clean up resources"""
    from config.shutdown import cleanup_resources
    cleanup_resources()
    print("Application shutdown complete")

if __name__ == "__main__":
    import uvicorn
    import os
    host = os.getenv("HOST", "0.0.0.0")
    port = int(os.getenv("PORT", 8000))
    uvicorn.run(app, host=host, port=port)