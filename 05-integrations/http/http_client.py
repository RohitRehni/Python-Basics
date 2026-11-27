"""
Topic: http_client | Concept: http | Stage: 05-integrations
Run:   .venv/bin/python 05-integrations/http/http_client.py

Explore:
* requests.get / post with json= and params=
* ALWAYS pass timeout=: without it a dead server can hang forever
* raise_for_status() turns 4xx/5xx into exceptions
* A Session reuses connections and shares headers (auth tokens, User-Agent)
* Retries for flaky servers: HTTPAdapter(max_retries=Retry(...))
* This lesson starts its own tiny server on 127.0.0.1, so it needs no internet
"""

import json
import sys
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

try:
    import requests
    from requests.adapters import HTTPAdapter
    from urllib3.util.retry import Retry
except ImportError:
    sys.exit("requests is not installed: run .venv/bin/pip install -r 05-integrations/requirements.txt")

flaky_calls = {"count": 0}


class TestServer(BaseHTTPRequestHandler):
    def send_json(self, status, payload):
        body = json.dumps(payload).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path.startswith("/echo"):
            self.send_json(200, {"path": self.path, "user_agent": self.headers.get("User-Agent")})
        elif self.path == "/flaky":
            flaky_calls["count"] += 1
            if flaky_calls["count"] < 3:
                self.send_json(503, {"error": "try again"})
            else:
                self.send_json(200, {"ok": True, "attempts": flaky_calls["count"]})
        else:
            self.send_json(404, {"error": "not found"})

    def do_POST(self):
        data = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        self.send_json(201, {"received": data, "id": 42})

    def log_message(self, *args):
        pass  # keep the lesson output clean


def main() -> None:
    print("Topic: HTTP client with requests")
    server = ThreadingHTTPServer(("127.0.0.1", 0), TestServer)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{server.server_port}"

    resp = requests.get(f"{base}/echo", params={"q": "perl go"}, timeout=3)
    print(f"GET  {resp.status_code} {resp.json()['path']}")

    resp = requests.post(f"{base}/items", json={"name": "meter", "kwh": 12.5}, timeout=3)
    print(f"POST {resp.status_code} {resp.json()}")

    resp = requests.get(f"{base}/missing", timeout=3)
    try:
        resp.raise_for_status()
    except requests.HTTPError as err:
        print(f"GET /missing -> HTTPError: {err.response.status_code}")

    with requests.Session() as session:
        session.headers["User-Agent"] = "learning-client/1.0"
        retry = Retry(total=3, backoff_factor=0.05, status_forcelist=[503], allowed_methods=["GET"])
        session.mount("http://", HTTPAdapter(max_retries=retry))
        print(f"session User-Agent seen by server: {session.get(f'{base}/echo', timeout=3).json()['user_agent']}")
        resp = session.get(f"{base}/flaky", timeout=3)
        print(f"GET /flaky with retries -> {resp.status_code} {resp.json()}")
        assert resp.json()["attempts"] == 3

    try:
        requests.get("http://127.0.0.1:9/", timeout=1)  # port 9: nothing listens
    except requests.ConnectionError:
        print("GET to a closed port -> ConnectionError (handled)")

    server.shutdown()
    server.server_close()


if __name__ == "__main__":
    main()
