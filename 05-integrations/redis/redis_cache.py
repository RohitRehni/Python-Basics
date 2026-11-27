"""
Topic: redis_cache | Concept: redis | Stage: 05-integrations
Run:   .venv/bin/python 05-integrations/redis/redis_cache.py
Needs: docker compose -f 05-integrations/compose.yaml up -d --wait

Explore:
* Cache-aside: check the cache, on a miss compute/load and store with a TTL
* A decorator makes any function cached; the key comes from its arguments
* Values must be serialised (JSON here) because Redis stores strings
* Invalidate (delete the key) when the underlying data changes
* TTLs bound how stale a cached value can get
"""

import functools
import json
import os
import sys
import time

try:
    import redis
except ImportError:
    sys.exit("redis is not installed: run .venv/bin/pip install -r 05-integrations/requirements.txt")

REDIS_URL = os.environ.get("REDIS_URL", "redis://127.0.0.1:56379/0")
P = "py:cache:"

r = redis.Redis.from_url(REDIS_URL, decode_responses=True, socket_connect_timeout=3)
stats = {"hits": 0, "misses": 0}


def cached(ttl_seconds):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args):
            key = f"{P}{func.__name__}:{json.dumps(args)}"
            hit = r.get(key)
            if hit is not None:
                stats["hits"] += 1
                return json.loads(hit)
            stats["misses"] += 1
            value = func(*args)
            r.set(key, json.dumps(value), ex=ttl_seconds)
            return value

        def invalidate(*args):
            r.delete(f"{P}{func.__name__}:{json.dumps(args)}")

        wrapper.invalidate = invalidate
        return wrapper
    return decorator


FAKE_DB = {1: {"id": 1, "name": "Asha", "plan": "basic"}}


@cached(ttl_seconds=30)
def get_customer(customer_id):
    time.sleep(0.2)  # pretend this is a slow database query
    return FAKE_DB[customer_id]


def timed(label, func, *args):
    start = time.perf_counter()
    value = func(*args)
    print(f"{label:<28} {value}  ({(time.perf_counter() - start) * 1000:.0f} ms)")
    return value


def main() -> None:
    print("Topic: cache-aside with Redis")
    try:
        r.ping()
    except redis.ConnectionError:
        sys.exit("Redis is not reachable: run docker compose -f 05-integrations/compose.yaml up -d --wait")
    get_customer.invalidate(1)

    timed("first call (miss):", get_customer, 1)
    timed("second call (hit):", get_customer, 1)
    print(f"TTL left on the cached entry: {r.ttl(P + 'get_customer:[1]')}s")

    FAKE_DB[1]["plan"] = "premium"
    timed("after update, stale hit:", get_customer, 1)
    get_customer.invalidate(1)
    value = timed("after invalidate (miss):", get_customer, 1)
    assert value["plan"] == "premium"
    print(f"hits = {stats['hits']}, misses = {stats['misses']}")
    assert stats == {"hits": 2, "misses": 2}

    get_customer.invalidate(1)
    print("cleaned up")


if __name__ == "__main__":
    main()
