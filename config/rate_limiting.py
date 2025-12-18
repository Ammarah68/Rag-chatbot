from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded
from fastapi import FastAPI


def create_limiter():
    """Create and configure the rate limiter"""
    limiter = Limiter(key_func=get_remote_address)
    return limiter


def setup_rate_limiting(app: FastAPI):
    """Set up rate limiting for the application"""
    limiter = create_limiter()

    # Add the rate limit exceeded handler
    app.state.limiter = limiter
    app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

    return limiter