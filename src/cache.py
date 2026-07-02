"""Simple caching utilities."""

import time
import threading
from typing import Any, Callable, Dict, Optional, Tuple, TypeVar
from functools import wraps

T = TypeVar("T")


class LRUCache:
    """Least Recently Used cache with a maximum size."""

    def __init__(self, max_size: int = 128):
        if max_size <= 0:
            raise ValueError("max_size must be positive")
        self.max_size = max_size
        self._cache: Dict[Any, Any] = {}
        self._access_order: list = []
        self._lock = threading.Lock()

    def get(self, key: Any) -> Optional[Any]:
        """Get a value from the cache."""
        with self._lock:
            if key in self._cache:
                self._access_order.remove(key)
                self._access_order.append(key)
                return self._cache[key]
        return None

    def put(self, key: Any, value: Any) -> None:
        """Put a value in the cache."""
        with self._lock:
            if key in self._cache:
                self._access_order.remove(key)
            elif len(self._cache) >= self.max_size:
                oldest = self._access_order.pop(0)
                del self._cache[oldest]
            self._cache[key] = value
            self._access_order.append(key)

    def delete(self, key: Any) -> bool:
        """Delete a key from the cache."""
        with self._lock:
            if key in self._cache:
                del self._cache[key]
                self._access_order.remove(key)
                return True
        return False

    def clear(self) -> None:
        """Clear all entries from the cache."""
        with self._lock:
            self._cache.clear()
            self._access_order.clear()

    @property
    def size(self) -> int:
        """Return the current number of items in the cache."""
        return len(self._cache)

    def contains(self, key: Any) -> bool:
        """Check if a key exists in the cache."""
        return key in self._cache


class TTLCache:
    """Cache with time-to-live expiration for entries."""

    def __init__(self, default_ttl: float = 60.0):
        if default_ttl <= 0:
            raise ValueError("default_ttl must be positive")
        self.default_ttl = default_ttl
        self._cache: Dict[Any, Tuple[Any, float]] = {}
        self._lock = threading.Lock()

    def get(self, key: Any) -> Optional[Any]:
        """Get a value from the cache if not expired."""
        with self._lock:
            if key in self._cache:
                value, expiry = self._cache[key]
                if time.time() < expiry:
                    return value
                del self._cache[key]
        return None

    def put(self, key: Any, value: Any, ttl: Optional[float] = None) -> None:
        """Put a value in the cache with optional custom TTL."""
        actual_ttl = ttl if ttl is not None else self.default_ttl
        if actual_ttl <= 0:
            raise ValueError("TTL must be positive")
        expiry = time.time() + actual_ttl
        with self._lock:
            self._cache[key] = (value, expiry)

    def delete(self, key: Any) -> bool:
        """Delete a key from the cache."""
        with self._lock:
            if key in self._cache:
                del self._cache[key]
                return True
        return False

    def clear(self) -> None:
        """Clear all entries from the cache."""
        with self._lock:
            self._cache.clear()

    def cleanup_expired(self) -> int:
        """Remove all expired entries. Returns count of removed entries."""
        now = time.time()
        removed = 0
        with self._lock:
            expired_keys = [k for k, (_, exp) in self._cache.items() if now >= exp]
            for key in expired_keys:
                del self._cache[key]
                removed += 1
        return removed

    @property
    def size(self) -> int:
        """Return the current number of items (including possibly expired)."""
        return len(self._cache)


def memoize(func: Callable = None, *, max_size: int = 1024) -> Callable:
    """Simple memoization decorator with bounded cache size.

    Args:
        func: The function to memoize.
        max_size: Maximum number of cached results (default 1024).
            When exceeded, the entire cache is cleared to reclaim memory.
    """
    def decorator(fn: Callable) -> Callable:
        cache: Dict[Any, Any] = {}

        @wraps(fn)
        def wrapper(*args, **kwargs):
            key = (args, tuple(sorted(kwargs.items())))
            if key not in cache:
                if len(cache) >= max_size:
                    cache.clear()
                cache[key] = fn(*args, **kwargs)
            return cache[key]

        wrapper.cache = cache
        wrapper.cache_clear = lambda: cache.clear()
        return wrapper

    if func is not None:
        return decorator(func)
    return decorator


def timed_memoize(ttl: float = 60.0, max_size: int = 1024) -> Callable:
    """Memoization decorator with time-to-live and bounded cache size.

    Args:
        ttl: Time-to-live in seconds for cached results.
        max_size: Maximum number of cached results (default 1024).
            When exceeded, expired entries are purged first; if still
            over limit the entire cache is cleared.
    """
    def decorator(func: Callable) -> Callable:
        cache: Dict[Any, Tuple[Any, float]] = {}

        def _evict_expired() -> None:
            now = time.time()
            expired = [k for k, (_, exp) in cache.items() if now >= exp]
            for k in expired:
                del cache[k]

        @wraps(func)
        def wrapper(*args, **kwargs):
            key = (args, tuple(sorted(kwargs.items())))
            now = time.time()
            if key in cache:
                value, expiry = cache[key]
                if now < expiry:
                    return value
                del cache[key]
            if len(cache) >= max_size:
                _evict_expired()
            if len(cache) >= max_size:
                cache.clear()
            result = func(*args, **kwargs)
            cache[key] = (result, now + ttl)
            return result

        wrapper.cache = cache
        wrapper.cache_clear = lambda: cache.clear()
        return wrapper

    return decorator
