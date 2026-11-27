"""
Topic: rest_api | Concept: http | Stage: 05-integrations
Run:   python3 05-integrations/http/rest_api.py   (stdlib only, no services)

Explore:
* A JSON REST API with only the standard library: http.server
* Routes by method + path: GET /tasks, GET /tasks/<id>, POST, PUT, DELETE
* Status codes: 200 OK, 201 Created, 204 No Content, 400 Bad Request, 404 Not Found
* ThreadingHTTPServer handles each request in its own thread: guard shared data with a lock
* The lesson starts the server, calls every endpoint with urllib, then shuts it down
* Real projects use a framework (FastAPI, Flask, Django), but the HTTP is the same
"""

import json
import threading
import urllib.error
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

TASKS = {}
LOCK = threading.Lock()
NEXT_ID = [1]


class TaskHandler(BaseHTTPRequestHandler):
    def send_json(self, status, payload=None):
        body = b"" if payload is None else json.dumps(payload).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def read_json(self):
        try:
            return json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))) or b"null")
        except json.JSONDecodeError:
            return None

    def task_id(self):
        parts = self.path.strip("/").split("/")
        if len(parts) == 2 and parts[0] == "tasks" and parts[1].isdigit():
            return int(parts[1])
        return None

    def do_GET(self):
        if self.path == "/tasks":
            with LOCK:
                return self.send_json(200, list(TASKS.values()))
        tid = self.task_id()
        with LOCK:
            task = TASKS.get(tid)
        self.send_json(200, task) if task else self.send_json(404, {"error": "not found"})

    def do_POST(self):
        data = self.read_json()
        if self.path != "/tasks" or not isinstance(data, dict) or not data.get("title"):
            return self.send_json(400, {"error": "need JSON with a title"})
        with LOCK:
            task = {"id": NEXT_ID[0], "title": data["title"], "done": False}
            TASKS[task["id"]] = task
            NEXT_ID[0] += 1
        self.send_json(201, task)

    def do_PUT(self):
        tid, data = self.task_id(), self.read_json()
        with LOCK:
            if tid not in TASKS:
                return self.send_json(404, {"error": "not found"})
            TASKS[tid].update({k: v for k, v in (data or {}).items() if k in ("title", "done")})
            task = dict(TASKS[tid])
        self.send_json(200, task)

    def do_DELETE(self):
        with LOCK:
            removed = TASKS.pop(self.task_id(), None)
        self.send_json(204) if removed else self.send_json(404, {"error": "not found"})

    def log_message(self, *args):
        pass


def call(base, method, path, payload=None):
    data = None if payload is None else json.dumps(payload).encode()
    req = urllib.request.Request(base + path, data=data, method=method,
                                 headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=3) as resp:
            body = resp.read()
            return resp.status, json.loads(body) if body else None
    except urllib.error.HTTPError as err:
        with err:  # an HTTPError is also the response: close it
            return err.code, json.loads(err.read())


def main() -> None:
    print("Topic: a REST API with http.server")
    server = ThreadingHTTPServer(("127.0.0.1", 0), TaskHandler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{server.server_port}"
    print(f"server listening on {base}")

    steps = [("POST", "/tasks", {"title": "learn Go"}),
             ("POST", "/tasks", {"title": "learn Rust"}),
             ("POST", "/tasks", {"nope": 1}),
             ("GET", "/tasks", None),
             ("PUT", "/tasks/1", {"done": True}),
             ("GET", "/tasks/1", None),
             ("DELETE", "/tasks/2", None),
             ("GET", "/tasks/2", None),
             ("GET", "/tasks", None)]
    for method, path, payload in steps:
        status, body = call(base, method, path, payload)
        print(f"{method:<6} {path:<9} -> {status} {body}")
    assert call(base, "GET", "/tasks") == (200, [{"id": 1, "title": "learn Go", "done": True}])

    server.shutdown()
    server.server_close()
    print("server stopped")


if __name__ == "__main__":
    main()
