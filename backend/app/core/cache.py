"""
Redis Cache Manager - Multi-level caching with TTL support.

This module provides:
- Response caching with automatic cache key generation
- Cache invalidation helpers
- Decorator-based caching
"""

import json
import hashlib
import functools
from typing import Optional, Any, Callable, TypeVar
from datetime import datetime

T = TypeVar('T')


class CacheManager:
    """
    Redis cache manager for API responses.
    
    Features:
    - Automatic cache key generation based on function + arguments
    - Configurable TTL per cache entry
    - Cache statistics tracking
    """
    
    def __init__(self, redis_client, default_ttl: int = 300):
        """
        Initialize cache manager.
        
        Args:
            redis_client: Redis async client
            default_ttl: Default cache TTL in seconds (5 minutes)
        """
        self.redis = redis_client
        self.default_ttl = default_ttl
        self.stats = {
            "hits": 0,
            "misses": 0,
            "errors": 0,
        }
    
    def cache_response(self, ttl: Optional[int] = None, key_prefix: str = ""):
        """
        Decorator to cache API responses.
        
        Args:
            ttl: Cache TTL in seconds (uses default if not specified)
            key_prefix: Prefix for cache keys
            
        Returns:
            Decorated function with caching
        """
        def decorator(func: Callable):
            @functools.wraps(func)
            async def wrapper(*args, **kwargs):
                cache_key = self._generate_cache_key(
                    func, args, kwargs, key_prefix
                )
                
                try:
                    cached = await self.redis.get(cache_key)
                    if cached:
                        self.stats["hits"] += 1
                        return json.loads(cached)
                    
                    self.stats["misses"] += 1
                    result = await func(*args, **kwargs)
                    
                    await self.redis.setex(
                        cache_key,
                        ttl or self.default_ttl,
                        json.dumps(result, default=str)
                    )
                    return result
                except Exception as e:
                    self.stats["errors"] += 1
                    logger = __import__("logging").getLogger(__name__)
                    logger.warning(f"Cache error: {e}")
                    # Proceed without cache
                    return await func(*args, **kwargs)
            
            wrapper.__cache_info__ = self.stats
            return wrapper
        return decorator
    
    def _generate_cache_key(
        self,
        func: Callable,
        args: tuple,
        kwargs: dict,
        prefix: str = "",
    ) -> str:
        """Generate unique cache key based on function and arguments."""
        key_data = {
            "function": func.__name__,
            "args": str(args),
            "kwargs": str(sorted(kwargs.items())),
        }
        key_hash = hashlib.sha256(json.dumps(key_data).encode()).hexdigest()[:16]
        return f"cache:{prefix}:{key_hash}"
    
    async def get(self, key: str) -> Optional[Any]:
        """Get cached value."""
        try:
            cached = await self.redis.get(key)
            return json.loads(cached) if cached else None
        except Exception:
            return None
    
    async def set(self, key: str, value: Any, ttl: int = None) -> bool:
        """Set cached value."""
        try:
            await self.redis.setex(
                key,
                ttl or self.default_ttl,
                json.dumps(value, default=str)
            )
            return True
        except Exception:
            return False
    
    async def invalidate_pattern(self, pattern: str) -> int:
        """Invalidate all keys matching pattern."""
        try:
            keys = await self.redis.keys(f"cache:{pattern}:*")
            if keys:
                return await self.redis.delete(*keys)
            return 0
        except Exception:
            return 0
    
    def get_stats(self) -> dict:
        """Get cache statistics."""
        return {
            **self.stats,
            "hit_rate": (
                self.stats["hits"] / (self.stats["hits"] + self.stats["misses"])
                if (self.stats["hits"] + self.stats["misses"]) > 0
                else 0
            ),
        }


# ─────────────────────────────────────────────────────────────────────────────
# Query result caching
# ─────────────────────────────────────────────────────────────────────────────


def cache_query(ttl: int = 300, key_prefix: str = "query"):
    """
    Decorator for caching database query results.
    
    Args:
        ttl: Cache TTL in seconds
        key_prefix: Prefix for cache keys
        
    Returns:
        Decorated query function
    """
    def decorator(func):
        @functools.wraps(func)
        async def wrapper(session, *args, **kwargs):
            from ..core.cache import CacheManager
            
            # Get cache manager from session or create new
            cache = getattr(session, "cache", None)
            if cache is None:
                from ..core.cache import CacheManager
                cache = CacheManager(session.redis, default_ttl=ttl)
            
            cache_key = cache._generate_cache_key(
                func, args, kwargs, key_prefix
            )
            
            cached = await cache.get(cache_key)
            if cached:
                return cached
            
            result = await func(session, *args, **kwargs)
            await cache.set(cache_key, result, ttl)
            return result
        
        return wrapper
    return decorator