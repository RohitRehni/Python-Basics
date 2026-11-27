"""Redis read-through cache for single notes."""

import json

import redis

PREFIX = "py:notes:"


class NoteCache:
    def __init__(self, url, ttl_seconds=60):
        self.r = redis.Redis.from_url(url, decode_responses=True, socket_connect_timeout=3)
        self.r.ping()
        self.ttl = ttl_seconds
        self.hits = 0
        self.misses = 0

    def get_or_load(self, note_id, loader):
        """Return the cached note, or call loader() and cache its result."""
        key = f"{PREFIX}{note_id}"
        cached = self.r.get(key)
        if cached is not None:
            self.hits += 1
            return json.loads(cached)
        self.misses += 1
        note = loader()
        if note is not None:
            self.r.set(key, json.dumps(note, default=str), ex=self.ttl)
        return json.loads(json.dumps(note, default=str))  # same shape as a cache hit

    def invalidate(self, note_id):
        self.r.delete(f"{PREFIX}{note_id}")

    def clear(self):
        keys = self.r.keys(PREFIX + "*")
        if keys:
            self.r.delete(*keys)
