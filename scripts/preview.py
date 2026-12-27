#!/usr/bin/env python3
"""Local static preview that mirrors nginx clean-URL behavior."""
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import unquote, urlparse

ROOT = Path(__file__).resolve().parents[1] / "public"
MODULES = ("crm", "invoicing", "expenses", "quotes", "projects", "booking", "documents", "time-tracking", "guide")
CLEAN = {"/privacy", "/terms", "/support", "/security", "/setup"}
CLEAN.update("/" + slug for slug in MODULES)
for lang in ("es", "de", "fr", "it"):
    CLEAN.update(f"/{lang}/{slug}" for slug in MODULES)


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT), **kwargs)

    def translate_path(self, path):
        parsed = urlparse(path)
        clean = unquote(parsed.path)
        if clean in CLEAN:
            clean = clean + "/index.html"
        elif clean.endswith("/") and (ROOT / clean.lstrip("/") / "index.html").exists():
            clean = clean + "index.html"
        return super().translate_path(clean)

    def guess_type(self, path):
        if path.endswith(".md"):
            return "text/markdown; charset=utf-8"
        if path.endswith("security.txt"):
            return "text/plain; charset=utf-8"
        if path.endswith(".json"):
            return "application/json; charset=utf-8"
        return super().guess_type(path)


if __name__ == "__main__":
    server = ThreadingHTTPServer(("127.0.0.1", 8000), Handler)
    print("Serving", ROOT, "on http://127.0.0.1:8000")
    server.serve_forever()
