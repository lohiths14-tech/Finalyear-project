"""
CSRF Protection - Cross-Site Request Forgery defense.

This module provides:
- CSRF token generation and validation
- Session-based authentication fallback
- Timing-safe comparison to prevent timing attacks
"""

import secrets
from fastapi import Request, HTTPException, Depends
from fastapi.security import HTTPBearer, APIKeyHeader
from typing import Optional

CSRF_SECRET_LENGTH = 32

# ─────────────────────────────────────────────────────────────────────────────
# CSRF Token Generation and Validation
# ─────────────────────────────────────────────────────────────────────────────


def generate_csrf_token() -> str:
    """Generate a cryptographically secure CSRF token."""
    return secrets.token_urlsafe(CSRF_SECRET_LENGTH)


def validate_csrf_token(request: Request, token: str) -> bool:
    """
    Validate CSRF token with timing-safe comparison.
    
    Args:
        request: FastAPI request object containing session data
        token: CSRF token from request header/body
        
    Returns:
        True if token is valid
        
    Raises:
        HTTPException: If token is missing or invalid
    """
    session_token = request.session.get("csrf_token")
    if not session_token:
        raise HTTPException(status_code=403, detail="CSRF token not found in session")
    
    if not secrets.compare_digest(session_token, token):
        raise HTTPException(status_code=403, detail="Invalid CSRF token")
    
    return True


def validate_csrf_header(request: Request) -> str:
    """
    Dependency for FastAPI routes - extracts and validates CSRF token from header.
    
    Args:
        request: FastAPI request object
        
    Returns:
        Valid CSRF token
        
    Raises:
        HTTPException: If token is missing or invalid
    """
    token = request.headers.get("X-CSRF-Token")
    if not token:
        raise HTTPException(status_code=403, detail="Missing CSRF token in X-CSRF-Token header")
    
    session_token = request.session.get("csrf_token")
    if not session_token:
        raise HTTPException(status_code=403, detail="CSRF session not initialized")
    
    if not secrets.compare_digest(session_token, token):
        raise HTTPException(status_code=403, detail="Invalid CSRF token")
    
    return token


# ─────────────────────────────────────────────────────────────────────────────
# Authentication (JWT + Session Fallback)
# ─────────────────────────────────────────────────────────────────────────────


security = HTTPBearer(auto_error=False)
api_key_header = APIKeyHeader(name="X-API-Key", auto_error=False)


async def get_current_user_from_session(
    request: Request,
    credentials = Depends(security),
    api_key: str = Depends(api_key_header),
) -> Optional[str]:
    """
    Extract user from session, JWT token, or API key.
    
    Priority order:
    1. API Key (for service-to-service calls)
    2. JWT Token (for authenticated users)
    3. Session user_id (for browser-based sessions)
    
    Args:
        request: FastAPI request object
        credentials: HTTP Bearer credentials
        api_key: X-API-Key header value
        
    Returns:
        User ID or None if auth is disabled
    """
    from ..core.auth import get_current_user
    from ..core.config import settings
    
    # Priority 1: API Key
    if api_key:
        if settings.API_KEY and secrets.compare_digest(api_key, settings.API_KEY):
            return "service_account"
        return None
    
    # Priority 2: JWT Token
    if credentials:
        try:
            user = await get_current_user(credentials)
            return user.username if user else None
        except HTTPException:
            pass
    
    # Priority 3: Session-based auth (browser)
    if request.session.get("user_id"):
        return request.session.get("user_id")
    
    # Auth disabled
    return None