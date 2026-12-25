"""Local preview at http://localhost:8000 that never lets the browser reuse old copies. Run: python tools/serve.py"""
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path


class Handler(SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()


site = Path(__file__).resolve().parent.parent / "site"
ThreadingHTTPServer(("127.0.0.1", 8000), partial(Handler, directory=str(site))).serve_forever()
