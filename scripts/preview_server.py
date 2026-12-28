#!/usr/bin/env python3
"""Serve the packaged static/ directory with Cloudflare-style clean URLs.

Standard library only. Run from the release root:
    python preview_server.py
Then open http://127.0.0.1:8787/
"""
from __future__ import annotations

import argparse
import mimetypes
import posixpath
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import unquote, urlsplit


HERE = Path(__file__).resolve().parent
ROOT = HERE if (HERE / "static").is_dir() else HERE.parents[2]
STATIC = ROOT / "static"


class PagesHandler(SimpleHTTPRequestHandler):
    """Resolve /tools/name and /pages/name like Pages static clean URLs."""

    server_version = "MuftAIPreview/1.0"

    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(STATIC), **kwargs)

    def _candidate(self) -> Path:
        requested = unquote(urlsplit(self.path).path)
        if "\x00" in requested:
            return STATIC / "__invalid__"
        relative = posixpath.normpath(requested.lstrip("/"))
        if relative in ("", "."):
            relative = "index.html"
        candidate = (STATIC / relative).resolve()
        if STATIC not in candidate.parents and candidate != STATIC:
            return STATIC / "__invalid__"
        if candidate.is_dir():
            index = candidate / "index.html"
            if index.is_file():
                return index
        if candidate.is_file():
            return candidate
        if candidate.suffix == "":
            html_candidate = candidate.with_suffix(".html")
            if html_candidate.is_file():
                return html_candidate
        return candidate

    def translate_path(self, path: str) -> str:
        return str(self._candidate())

    def end_headers(self):
        # Local previews should not become an accidental search-engine copy.
        self.send_header("X-Robots-Tag", "noindex")
        super().end_headers()

    def guess_type(self, path):
        return mimetypes.guess_type(path)[0] or "application/octet-stream"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8787)
    args = parser.parse_args()
    if not STATIC.is_dir():
        raise SystemExit(f"Missing static directory: {STATIC}")
    server = ThreadingHTTPServer((args.host, args.port), PagesHandler)
    print(f"Preview: http://{args.host}:{args.port}/")
    print("Press Ctrl+C to stop.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nPreview stopped.")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
