"""HTTP layer: routes requests to the store and the cache."""

import json
import re
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

NOTE_PATH = re.compile(r"^/notes/(\d+)$")


def make_server(store, cache, port=0):
    class NotesHandler(BaseHTTPRequestHandler):
        def send_json(self, status, payload=None):
            body = b"" if payload is None else json.dumps(payload, default=str).encode()
            self.send_response(status)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def read_json(self):
            length = int(self.headers.get("Content-Length", 0))
            try:
                data = json.loads(self.rfile.read(length) or b"{}")
            except json.JSONDecodeError:
                return None
            return data if isinstance(data, dict) and data.get("title") else None

        def note_id(self):
            match = NOTE_PATH.match(self.path)
            return int(match.group(1)) if match else None

        def do_GET(self):
            if self.path == "/notes":
                return self.send_json(200, store.list())
            nid = self.note_id()
            note = cache.get_or_load(nid, lambda: store.get(nid)) if nid else None
            self.send_json(200, note) if note else self.send_json(404, {"error": "not found"})

        def do_POST(self):
            data = self.read_json()
            if self.path != "/notes" or data is None:
                return self.send_json(400, {"error": "need JSON with a title"})
            self.send_json(201, store.create(data["title"], data.get("body", "")))

        def do_PUT(self):
            nid, data = self.note_id(), self.read_json()
            if nid is None or data is None:
                return self.send_json(400, {"error": "need /notes/<id> and JSON with a title"})
            note = store.update(nid, data["title"], data.get("body", ""))
            if note is None:
                return self.send_json(404, {"error": "not found"})
            cache.invalidate(nid)  # the cached copy is now stale
            self.send_json(200, note)

        def do_DELETE(self):
            nid = self.note_id()
            if nid is not None and store.delete(nid):
                cache.invalidate(nid)
                return self.send_json(204)
            self.send_json(404, {"error": "not found"})

        def log_message(self, *args):
            pass

    return ThreadingHTTPServer(("127.0.0.1", port), NotesHandler)
