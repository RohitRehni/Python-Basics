"""
Topic: notes_api | Concept: capstone | Stage: 05-integrations
Run:   .venv/bin/python 05-integrations/capstone/notes_api/main.py
Needs: docker compose -f 05-integrations/compose.yaml up -d --wait

A small service that ties the stage together, split across files:
  store.py   Postgres table py_notes (the source of truth)
  cache.py   Redis read-through cache for single notes, with a TTL
  server.py  HTTP routes: GET/POST /notes, GET/PUT/DELETE /notes/<id>
  main.py    wires them up, calls every endpoint, prints what happened, cleans up

Explore:
* Read-through caching: the second GET of a note never touches Postgres
* Invalidate the cache on PUT and DELETE, or readers see stale data
* Each layer only knows its neighbour: swap Redis for a dict and nothing else changes
* Configuration comes from DATABASE_URL and REDIS_URL environment variables
"""

import json
import os
import sys
import threading
import urllib.error
import urllib.request

try:
    import psycopg
    import redis
except ImportError:
    sys.exit("psycopg/redis not installed: run .venv/bin/pip install -r 05-integrations/requirements.txt")

from cache import NoteCache
from server import make_server
from store import NoteStore

DATABASE_URL = os.environ.get("DATABASE_URL", "postgresql://learning:learning@127.0.0.1:55432/learning")
REDIS_URL = os.environ.get("REDIS_URL", "redis://127.0.0.1:56379/0")
START_HINT = "run docker compose -f 05-integrations/compose.yaml up -d --wait"


def call(base, method, path, payload=None):
    data = None if payload is None else json.dumps(payload).encode()
    req = urllib.request.Request(base + path, data=data, method=method,
                                 headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=5) as resp:
            body = resp.read()
            return resp.status, json.loads(body) if body else None
    except urllib.error.HTTPError as err:
        with err:
            return err.code, json.loads(err.read())


def short(note):
    if isinstance(note, dict):
        return {k: v for k, v in note.items() if k != "created_at"}
    return note


def main() -> None:
    print("Topic: capstone notes API (HTTP + Postgres + Redis)")
    try:
        store = NoteStore(DATABASE_URL)
    except psycopg.OperationalError:
        sys.exit(f"Postgres is not reachable: {START_HINT}")
    try:
        cache = NoteCache(REDIS_URL)
    except redis.ConnectionError:
        store.drop()
        sys.exit(f"Redis is not reachable: {START_HINT}")
    store.conn.execute("TRUNCATE py_notes RESTART IDENTITY")
    cache.clear()

    server = make_server(store, cache)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{server.server_port}"
    print(f"API on {base}")

    try:
        steps = [
            ("POST", "/notes", {"title": "Groceries", "body": "milk, eggs"}),
            ("POST", "/notes", {"title": "Ideas", "body": "scrape meter vendor sites"}),
            ("POST", "/notes", {"body": "no title"}),
            ("GET", "/notes", None),
            ("GET", "/notes/1", None),   # miss -> Postgres, then cached
            ("GET", "/notes/1", None),   # hit  -> Redis only
            ("PUT", "/notes/1", {"title": "Groceries", "body": "milk, eggs, bread"}),
            ("GET", "/notes/1", None),   # miss again: PUT invalidated the cache
            ("DELETE", "/notes/2", None),
            ("GET", "/notes/2", None),
            ("GET", "/notes/99", None),
        ]
        for method, path, payload in steps:
            before = store.queries
            status, body = call(base, method, path, payload)
            db = "db" if store.queries > before else "--"
            print(f"{method:<6} {path:<9} -> {status} [{db}] {short(body)}")

        print(f"cache hits = {cache.hits}, misses = {cache.misses}, database queries = {store.queries}")
        assert (cache.hits, cache.misses) == (1, 4)
        assert call(base, "GET", "/notes/1")[1]["body"] == "milk, eggs, bread"
    finally:
        server.shutdown()
        server.server_close()
        cache.clear()
        store.drop()
    print("cleaned up (server stopped, table dropped, cache keys deleted)")


if __name__ == "__main__":
    main()
