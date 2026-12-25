"""A dependency-free to-do REST API using http.server."""
import json
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

STORE = os.path.join(os.path.dirname(__file__), "todos.json")


def load():
    if os.path.exists(STORE):
        with open(STORE) as f:
            return json.load(f)
    return []


def save(items):
    with open(STORE, "w") as f:
        json.dump(items, f, indent=2)


class Handler(BaseHTTPRequestHandler):
    def _send(self, code, body):
        data = json.dumps(body).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        if self.path == "/todos":
            self._send(200, load())
        else:
            self._send(404, {"error": "not found"})

    def do_POST(self):
        if self.path != "/todos":
            return self._send(404, {"error": "not found"})
        length = int(self.headers.get("Content-Length", 0))
        payload = json.loads(self.rfile.read(length) or b"{}")
        items = load()
        new = {"id": (max([t["id"] for t in items], default=0) + 1),
               "title": payload.get("title", ""), "done": False}
        items.append(new)
        save(items)
        self._send(201, new)

    def do_DELETE(self):
        parts = self.path.strip("/").split("/")
        if len(parts) == 2 and parts[0] == "todos":
            items = [t for t in load() if t["id"] != int(parts[1])]
            save(items)
            return self._send(200, {"deleted": int(parts[1])})
        self._send(404, {"error": "not found"})

    def log_message(self, *args):
        pass


if __name__ == "__main__":
    print("To-do API on http://localhost:8000")
    ThreadingHTTPServer(("127.0.0.1", 8000), Handler).serve_forever()
