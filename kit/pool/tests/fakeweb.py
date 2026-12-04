"""A small local web server standing in for the forges, feeds, pages and vendor APIs in tests."""
from __future__ import annotations

import hashlib
import json
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlsplit


class FakeWeb:
    """routes: raw path -> (status, body, content type, extra headers) or a function(query) returning that.
    Answers ETag / If-None-Match like GitHub does, so conditional requests are exercised too."""

    def __init__(self):
        self.routes: dict = {}
        self.hits: list[tuple[str, dict]] = []
        self.headers_seen: list[dict] = []
        web = self

        class Handler(BaseHTTPRequestHandler):
            def log_message(self, *a):
                pass

            def do_GET(self):
                parts = urlsplit(self.path)
                query = {k: v[0] for k, v in parse_qs(parts.query).items()}
                web.hits.append((parts.path, query))
                web.headers_seen.append(dict(self.headers))
                route = web.routes.get(parts.path)
                if route is None:
                    status, body, ctype, extra = 404, b'{"message": "Not Found"}', "application/json", {}
                else:
                    status, body, ctype, extra = route(query) if callable(route) else route
                if isinstance(body, (dict, list)):
                    body = json.dumps(body).encode()
                elif isinstance(body, str):
                    body = body.encode()
                tag = '"' + hashlib.sha1(body).hexdigest() + '"'
                if status == 200 and self.headers.get("If-None-Match") == tag:
                    self.send_response(304)
                    self.send_header("ETag", tag)
                    self.end_headers()
                    return
                self.send_response(status)
                self.send_header("Content-Type", ctype)
                self.send_header("Content-Length", str(len(body)))
                if status == 200:
                    self.send_header("ETag", tag)
                for k, v in extra.items():
                    self.send_header(k, v)
                self.end_headers()
                self.wfile.write(body)

        self.server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        self.thread = threading.Thread(target=self.server.serve_forever, daemon=True)
        self.thread.start()
        self.routes["/robots.txt"] = (200, "User-agent: *\nAllow: /\n", "text/plain", {})

    @property
    def base(self) -> str:
        return f"http://127.0.0.1:{self.server.server_address[1]}"

    def json(self, path: str, obj, status: int = 200):
        self.routes[path] = (status, obj, "application/json", {})

    def text(self, path: str, body: str, ctype: str = "text/html; charset=utf-8", status: int = 200, headers=None):
        self.routes[path] = (status, body, ctype, headers or {})

    def redirect(self, path: str, to: str):
        self.routes[path] = (301, "", "text/html", {"Location": to})

    def fn(self, path: str, func):
        self.routes[path] = func

    def close(self):
        self.server.shutdown()
        self.server.server_close()
