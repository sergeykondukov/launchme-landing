#!/usr/bin/env python3
"""Local-only, noindex overlay server. Does not mutate the production tree."""
import argparse
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import unquote, urlsplit
from build import build
from catalog import ROOT

class PreviewHandler(SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header('X-Robots-Tag', 'noindex, nofollow, noarchive')
        self.send_header('Cache-Control', 'no-store')
        super().end_headers()

    def translate_path(self, path):
        relative = unquote(urlsplit(path).path).lstrip('/')
        parts = Path(relative).parts
        if any(p in ('.', '..', 'localization', 'scripts', 'node_modules', 'src') or p.startswith('.') for p in parts):
            return str(self.preview / '__not_found__')
        if relative == 'robots.txt':
            return str(self.preview / 'robots.txt')
        for root in (self.preview, ROOT):
            candidate = (root / relative).resolve()
            if candidate != root and root not in candidate.parents:
                continue
            if candidate.is_file() or (candidate / 'index.html').is_file():
                return str(candidate)
        return str(self.preview / '__not_found__')

    def list_directory(self, path):
        self.send_error(404)
        return None

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--port', type=int, default=3001)
    args = parser.parse_args()
    PreviewHandler.preview = (ROOT / '.localization-build').resolve()
    build(PreviewHandler.preview, include_translated=True)
    (PreviewHandler.preview / 'robots.txt').write_text('User-agent: *\nDisallow: /\n')
    print(f'Local review only: http://127.0.0.1:{args.port}/support/', flush=True)
    ThreadingHTTPServer(('127.0.0.1', args.port), PreviewHandler).serve_forever()
