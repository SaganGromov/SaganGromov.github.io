#!/usr/bin/env python3
"""Serve a built site as GitHub Pages does, including 404.html.

    python3 scripts/serve.py [folder] [port]      defaults: _site 4000
"""
import http.server
import sys
from functools import partial
from pathlib import Path

ROOT = sys.argv[1] if len(sys.argv) > 1 else "_site"
PORT = int(sys.argv[2]) if len(sys.argv) > 2 else 4000


class Pages(http.server.SimpleHTTPRequestHandler):
    def send_error(self, code, message=None, explain=None):
        page = Path(self.directory) / "404.html"
        if code != 404 or not page.exists():
            return super().send_error(code, message, explain)
        body = page.read_bytes()
        self.send_response(404)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(body)

    def log_message(self, *args):
        pass


print(f"http://localhost:{PORT}/  ({ROOT})")
http.server.ThreadingHTTPServer(("127.0.0.1", PORT), partial(Pages, directory=ROOT)).serve_forever()
