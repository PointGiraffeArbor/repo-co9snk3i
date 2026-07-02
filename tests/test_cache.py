"""Comprehensive tests for cache module."""

import time

import pytest

from src.cache import LRUCache, TTLCache, memoize, timed_memoize


class TestLRUCache:
    def test_init_valid(self):
        cache = LRUCache(max_size=10)
        assert cache.max_size == 10
        assert cache.size == 0

    def test_init_invalid_size(self):
        with pytest.raises(ValueError, match="max_size must be positive"):
            LRUCache(max_size=0)
        with pytest.raises(ValueError):
            LRUCache(max_size=-1)

    def test_put_and_get(self):
        cache = LRUCache(max_size=5)
        cache.put("a", 1)
        cache.put("b", 2)
        assert cache.get("a") == 1
        assert cache.get("b") == 2
        assert cache.size == 2

    def test_get_missing_key(self):
        cache = LRUCache(max_size=5)
        assert cache.get("nonexistent") is None

    def test_put_updates_existing(self):
        cache = LRUCache(max_size=5)
        cache.put("a", 1)
        cache.put("a", 10)
        assert cache.get("a") == 10
        assert cache.size == 1

    def test_eviction_on_max_size(self):
        cache = LRUCache(max_size=3)
        cache.put("a", 1)
        cache.put("b", 2)
        cache.put("c", 3)
        cache.put("d", 4)  # Should evict "a"
        assert cache.get("a") is None
        assert cache.get("b") == 2
        assert cache.get("c") == 3
        assert cache.get("d") == 4

    def test_access_updates_order(self):
        cache = LRUCache(max_size=3)
        cache.put("a", 1)
        cache.put("b", 2)
        cache.put("c", 3)
        cache.get("a")  # Access "a" to make it recently used
        cache.put("d", 4)  # Should evict "b" (least recently used)
        assert cache.get("a") == 1
        assert cache.get("b") is None
        assert cache.get("d") == 4

    def test_delete_existing(self):
        cache = LRUCache(max_size=5)
        cache.put("a", 1)
        assert cache.delete("a") is True
        assert cache.get("a") is None
        assert cache.size == 0

    def test_delete_nonexistent(self):
        cache = LRUCache(max_size=5)
        assert cache.delete("nonexistent") is False

    def test_clear(self):
        cache = LRUCache(max_size=5)
        cache.put("a", 1)
        cache.put("b", 2)
        cache.clear()
        assert cache.size == 0
        assert cache.get("a") is None

    def test_contains(self):
        cache = LRUCache(max_size=5)
        cache.put("a", 1)
        assert cache.contains("a") is True
        assert cache.contains("b") is False

    def test_size_property(self):
        cache = LRUCache(max_size=5)
        assert cache.size == 0
        cache.put("a", 1)
        assert cache.size == 1
        cache.put("b", 2)
        assert cache.size == 2
        cache.delete("a")
        assert cache.size == 1


class TestTTLCache:
    def test_init_valid(self):
        cache = TTLCache(default_ttl=30.0)
        assert cache.default_ttl == 30.0
        assert cache.size == 0

    def test_init_invalid_ttl(self):
        with pytest.raises(ValueError, match="default_ttl must be positive"):
            TTLCache(default_ttl=0)
        with pytest.raises(ValueError):
            TTLCache(default_ttl=-1)

    def test_put_and_get(self):
        cache = TTLCache(default_ttl=60.0)
        cache.put("key", "value")
        assert cache.get("key") == "value"

    def test_get_expired(self):
        cache = TTLCache(default_ttl=0.01)
        cache.put("key", "value")
        time.sleep(0.02)
        assert cache.get("key") is None

    def test_get_missing_key(self):
        cache = TTLCache(default_ttl=60.0)
        assert cache.get("nonexistent") is None

    def test_put_custom_ttl(self):
        cache = TTLCache(default_ttl=60.0)
        cache.put("short", "value", ttl=0.01)
        cache.put("long", "value", ttl=60.0)
        time.sleep(0.02)
        assert cache.get("short") is None
        assert cache.get("long") == "value"

    def test_put_invalid_ttl(self):
        cache = TTLCache(default_ttl=60.0)
        with pytest.raises(ValueError, match="TTL must be positive"):
            cache.put("key", "value", ttl=0)

    def test_delete_existing(self):
        cache = TTLCache(default_ttl=60.0)
        cache.put("key", "value")
        assert cache.delete("key") is True
        assert cache.get("key") is None

    def test_delete_nonexistent(self):
        cache = TTLCache(default_ttl=60.0)
        assert cache.delete("nonexistent") is False

    def test_clear(self):
        cache = TTLCache(default_ttl=60.0)
        cache.put("a", 1)
        cache.put("b", 2)
        cache.clear()
        assert cache.size == 0

    def test_cleanup_expired(self):
        cache = TTLCache(default_ttl=0.01)
        cache.put("a", 1)
        cache.put("b", 2)
        cache.put("c", 3, ttl=60.0)
        time.sleep(0.02)
        removed = cache.cleanup_expired()
        assert removed == 2
        assert cache.get("c") == 3

    def test_size_property(self):
        cache = TTLCache(default_ttl=60.0)
        cache.put("a", 1)
        cache.put("b", 2)
        assert cache.size == 2


class TestMemoize:
    def test_basic_memoization(self):
        call_count = 0

        @memoize
        def add(a, b):
            nonlocal call_count
            call_count += 1
            return a + b

        assert add(1, 2) == 3
        assert add(1, 2) == 3
        assert call_count == 1

    def test_different_args(self):
        @memoize
        def square(x):
            return x * x

        assert square(3) == 9
        assert square(4) == 16

    def test_with_kwargs(self):
        call_count = 0

        @memoize
        def greet(name, greeting="hello"):
            nonlocal call_count
            call_count += 1
            return f"{greeting} {name}"

        assert greet("world", greeting="hi") == "hi world"
        assert greet("world", greeting="hi") == "hi world"
        assert call_count == 1

    def test_cache_clear(self):
        call_count = 0

        @memoize
        def double(x):
            nonlocal call_count
            call_count += 1
            return x * 2

        double(5)
        double(5)
        assert call_count == 1
        double.cache_clear()
        double(5)
        assert call_count == 2

    def test_unhashable_args_raises(self):
        @memoize
        def process(data):
            return len(data)

        with pytest.raises(TypeError, match="arguments must be hashable"):
            process([1, 2, 3])


class TestTimedMemoize:
    def test_basic_caching(self):
        call_count = 0

        @timed_memoize(ttl=60.0)
        def compute(x):
            nonlocal call_count
            call_count += 1
            return x * 2

        assert compute(5) == 10
        assert compute(5) == 10
        assert call_count == 1

    def test_expiry(self):
        call_count = 0

        @timed_memoize(ttl=0.01)
        def compute(x):
            nonlocal call_count
            call_count += 1
            return x * 2

        assert compute(5) == 10
        time.sleep(0.02)
        assert compute(5) == 10
        assert call_count == 2

    def test_cache_clear(self):
        call_count = 0

        @timed_memoize(ttl=60.0)
        def compute(x):
            nonlocal call_count
            call_count += 1
            return x * 2

        compute(5)
        compute.cache_clear()
        compute(5)
        assert call_count == 2

    def test_unhashable_args_raises(self):
        @timed_memoize(ttl=60.0)
        def process(data):
            return len(data)

        with pytest.raises(TypeError, match="arguments must be hashable"):
            process({"key": "value"})
