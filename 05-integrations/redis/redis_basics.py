"""
Topic: redis_basics | Concept: redis | Stage: 05-integrations
Run:   .venv/bin/python 05-integrations/redis/redis_basics.py
Needs: docker compose -f 05-integrations/compose.yaml up -d --wait

Explore:
* Redis is an in-memory key-value server: strings, lists, hashes, sets, sorted sets
* decode_responses=True returns str instead of bytes
* SET with ex= gives a key a time-to-live; TTL shows what's left
* INCR is atomic: safe counters across many processes
* Pipelines send many commands in one round trip
* Prefix your keys (py:...) so different apps don't collide
"""

import os
import sys
import time

try:
    import redis
except ImportError:
    sys.exit("redis is not installed: run .venv/bin/pip install -r 05-integrations/requirements.txt")

REDIS_URL = os.environ.get("REDIS_URL", "redis://127.0.0.1:56379/0")
P = "py:basics:"


def connect():
    r = redis.Redis.from_url(REDIS_URL, decode_responses=True, socket_connect_timeout=3)
    try:
        r.ping()
    except redis.ConnectionError:
        sys.exit("Redis is not reachable: run docker compose -f 05-integrations/compose.yaml up -d --wait")
    return r


def main() -> None:
    print("Topic: Redis basics")
    r = connect()
    r.delete(*r.keys(P + "*") or [P + "none"])

    r.set(P + "greeting", "hello")
    print(f"string: {r.get(P + 'greeting')}")

    r.set(P + "session", "abc123", ex=1)
    print(f"session TTL: {r.ttl(P + 'session')}s")
    time.sleep(1.1)
    print(f"after 1.1s the session is: {r.get(P + 'session')}")

    for _ in range(5):
        r.incr(P + "visits")
    print(f"counter after 5 INCR: {r.get(P + 'visits')}")

    r.rpush(P + "queue", "job1", "job2", "job3")
    print(f"list: {r.lrange(P + 'queue', 0, -1)}, LPOP -> {r.lpop(P + 'queue')}")

    r.hset(P + "user:1", mapping={"name": "Asha", "city": "Pune"})
    print(f"hash: {r.hgetall(P + 'user:1')}")

    r.sadd(P + "tags", "perl", "go", "rust", "go")
    print(f"set (duplicates dropped): {sorted(r.smembers(P + 'tags'))}")

    r.zadd(P + "scores", {"ann": 90, "bob": 75, "cid": 82})
    print(f"sorted set, top 2: {r.zrevrange(P + 'scores', 0, 1, withscores=True)}")

    with r.pipeline() as pipe:
        for i in range(100):
            pipe.set(f"{P}bulk:{i}", i)
        results = pipe.execute()
    print(f"pipeline ran {len(results)} SETs in one round trip")

    keys = r.keys(P + "*")
    r.delete(*keys)
    print(f"cleaned up {len(keys)} keys")


if __name__ == "__main__":
    main()
