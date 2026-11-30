"""
Request Signing - HMAC-based request authentication and replay protection.

This module provides:
- HMAC signature generation for API requests
- Timestamp-based replay protection
- Timing-safe comparison to prevent timing attacks
"""

import hmac
import hashlib
from datetime import datetime, timezone
from typing import Optional
from fastapi import Request, HTTPException

SUPPORTED_ALGORITHMS = {"sha256", "sha384", "sha512"}


def generate_signature(
    method: str,
    path: str,
    body: str,
    secret: str,
    timestamp: Optional[datetime] = None,
    algorithm: str = "sha256",
) -> str:
    """
    Generate HMAC signature for request.
    
    Args:
        method: HTTP method (GET, POST, etc.)
        path: Request path (e.g., /api/v1/analyze/leaf)
        body: Request body string
        secret: Secret key for HMAC
        timestamp: Request timestamp (defaults to now)
        algorithm: Hash algorithm (sha256, sha384, sha512)
        
    Returns:
        Base64-encoded HMAC signature
    """
    if algorithm not in SUPPORTED_ALGORITHMS:
        raise ValueError(f"Unsupported algorithm: {algorithm}. Use one of: {SUPPORTED_ALGORITHMS}")
    
    if timestamp is None:
        timestamp = datetime.now(timezone.utc)
    
    # Format: METHOD:PATH:BODY:TIMESTAMP
    timestamp_str = timestamp.isoformat()
    message = f"{method}:{path}:{body}:{timestamp_str}"
    
    hash_func = getattr(hashlib, algorithm)
    signature = hmac.new(
        secret.encode(), 
        message.encode(), 
        hash_func
    ).digest()
    
    return signature.hex()


def verify_signature(
    signature: str,
    method: str,
    path: str,
    body: str,
    secret: str,
    timestamp: datetime,
    max_age_seconds: int = 300,  # 5 minutes
    algorithm: str = "sha256",
) -> bool:
    """
    Verify HMAC signature with timing-safe comparison.
    
    Args:
        signature: Signature to verify
        method: HTTP method
        path: Request path
        body: Request body
        secret: Secret key
        timestamp: Request timestamp
        max_age_seconds: Maximum age of request (replay protection)
        algorithm: Hash algorithm
        
    Returns:
        True if signature is valid
    """
    # Check timestamp for replay protection
    now = datetime.now(timezone.utc)
    age = (now - timestamp).total_seconds()
    if age > max_age_seconds:
        return False
    
    # Generate expected signature
    expected = generate_signature(
        method, path, body, secret, timestamp, algorithm
    )
    
    # Timing-safe comparison
    return hmac.compare_digest(expected, signature)


async def verify_request_signature(
    request: Request,
    secret: str,
    max_age_seconds: int = 300,
) -> bool:
    """
    Dependency for FastAPI routes - verifies request signature from headers.
    
    Expects headers:
    - X-Signature: The HMAC signature
    - X-Timestamp: ISO format timestamp
    
    Args:
        request: FastAPI request object
        secret: Secret key for HMAC
        max_age_seconds: Maximum age of request
        
    Returns:
        True if signature is valid
        
    Raises:
        HTTPException: If signature verification fails
    """
    signature = request.headers.get("X-Signature")
    timestamp_str = request.headers.get("X-Timestamp")
    
    if not signature:
        raise HTTPException(
            status_code=401,
            detail="Missing X-Signature header"
        )
    
    if not timestamp_str:
        raise HTTPException(
            status_code=401,
            detail="Missing X-Timestamp header"
        )
    
    try:
        timestamp = datetime.fromisoformat(timestamp_str.replace('Z', '+00:00'))
    except ValueError:
        raise HTTPException(
            status_code=401,
            detail="Invalid X-Timestamp format (expected ISO 8601)"
        )
    
    # Read body for verification
    body = ""
    if request.method in ["POST", "PUT", "PATCH"]:
        try:
            body_bytes = await request.body()
            body = body_bytes.decode('utf-8')
        except Exception:
            body = ""
    
    if not verify_signature(
        signature,
        request.method,
        request.url.path,
        body,
        secret,
        timestamp,
        max_age_seconds,
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid or expired signature"
        )
    
    return True