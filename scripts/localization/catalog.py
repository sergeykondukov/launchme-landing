#!/usr/bin/env python3
"""Read-only source inventory. Never normalizes or serializes approved English HTML."""
import hashlib
import html
import os
import json
import re
from html.parser import HTMLParser
from pathlib import Path
from schema import text_spans
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from shared_footer import page_digest

ROOT = Path(__file__).resolve().parents[2]
ORIGIN = 'https://launchmeapp.com'
EXCLUDED = {'node_modules', '.git', 'exports', 'partials', 'landing'}
PROTECTED = {'account', 'paddle', 'spaces'}

def digest(value):
    return hashlib.sha256(value.encode()).hexdigest()

class Inventory(HTMLParser):
    def __init__(self, source, skip_footer=False):
        super().__init__(convert_charrefs=False)
        self.skip_footer = skip_footer
        self.generated = False
        self.in_footer = False
        self.source = source
        self.offsets = [0]
        for line in source.splitlines(keepends=True):
            self.offsets.append(self.offsets[-1] + len(line))
        self.jsonld = False
        self.hidden = []
        self.pending = None
        self.units = {}
        self.spans = {}
        self.canonical = None
        self.noindex = False
        self.scripts = []

    def position_offset(self):
        line, col = self.getpos()
        return self.offsets[line - 1] + col

    def unit(self, value, start, kind):
        if self.skip_footer and self.in_footer:return
        if not value.strip() or not any(c.isalpha() for c in value):
            return
        key = f'{kind}:{len(self.units):05d}'
        self.units[key] = html.unescape(value)
        self.spans[key] = (start, start + len(value), kind)

    def flush_text(self):
        if self.pending is not None:
            start, end = self.pending
            self.unit(self.source[start:end], start, 'text')
            self.pending = None

    def handle_comment(self, value):
        self.flush_text()
        marker = value.strip()
        if marker in ('BLOG_CARDS START', 'BLOG_SIDEBAR START'):
            self.generated = True
        elif marker in ('BLOG_CARDS END', 'BLOG_SIDEBAR END'):
            self.generated = False

    def handle_decl(self, value):
        self.flush_text()

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        self.handle_endtag(tag)

    def handle_starttag(self, tag, attrs):
        self.flush_text()
        if self.generated: return
        a = dict(attrs)
        if tag == 'footer' and 'site-footer' in a.get('class', '').split():self.in_footer = True
        if tag in ('script', 'style'):
            self.hidden.append(tag)
            if tag == 'script':
                self.jsonld = a.get('type') == 'application/ld+json'
                self.scripts.append(a.get('src', 'inline:' + a.get('type', 'javascript')))
        if tag == 'link' and a.get('rel') == 'canonical':
            self.canonical = a.get('href')
        if tag == 'meta' and a.get('name', '').lower() == 'robots':
            self.noindex |= 'noindex' in a.get('content', '').lower()
        raw = self.get_starttag_text()
        for m in re.finditer(r'''([\w:-]+)\s*=\s*(["'])(.*?)\2''', raw, re.S):
            name, _, value = m.groups()
            if name in ('alt', 'title', 'placeholder', 'aria-label') or (
                tag == 'meta' and name == 'content' and (
                    a.get('name') in ('description', 'twitter:title', 'twitter:description', 'twitter:image:alt') or
                    a.get('property') in ('og:title', 'og:description', 'og:image:alt', 'twitter:title', 'twitter:description'))):
                self.unit(value, self.position_offset() + m.start(3), 'attribute')

    def handle_endtag(self, tag):
        self.flush_text()
        if self.generated: return
        if tag == 'footer':self.in_footer = False
        if self.hidden and self.hidden[-1] == tag:
            self.hidden.pop()

    def text_part(self, raw):
        if self.hidden or self.generated:
            return
        start = self.position_offset()
        if self.pending is not None and self.pending[1] == start:
            self.pending = (self.pending[0], start + len(raw))
        else:
            self.flush_text()
            self.pending = (start, start + len(raw))

    def handle_data(self, data):
        if self.hidden and self.hidden[-1] == 'script' and self.jsonld:
            for start, end, value in text_spans(data):
                key = f'json:{len(self.units):05d}'
                self.units[key] = value
                self.spans[key] = (self.position_offset() + start, self.position_offset() + end, 'json')
        else:
            self.text_part(data)

    def handle_entityref(self, name):
        self.text_part('&' + name + ';')

    def handle_charref(self, name):
        self.text_part('&#' + name + ';')

    def close(self):
        super().close()
        self.flush_text()


def locale_prefixes(root):
    config = root / 'localization/locales.json'
    if not config.exists():
        return set()
    return {l['prefix'] for l in json.loads(config.read_text())['locales'] if l['prefix']}


def pages(root=None):
    root = ROOT if root is None else root
    excluded = EXCLUDED | locale_prefixes(root)
    # Prune directories before traversal; never walk dependencies or generated previews.
    for directory, dirs, files in os.walk(root):
        dirs[:] = sorted(d for d in dirs if not d.startswith('.') and d not in excluded and not (Path(directory) == root and d in PROTECTED))
        for name in sorted(files):
            if not name.endswith('.html'):
                continue
            file = Path(directory) / name
            rel = file.relative_to(root)
            source = file.read_text()
            parser = Inventory(source, skip_footer=True)
            parser.feed(source)
            parser.close()
            if parser.noindex or not parser.canonical or not parser.canonical.startswith(ORIGIN + '/'):
                continue
            route = parser.canonical[len(ORIGIN):]
            expected = '/' + (str(rel.parent) + '/' if rel.name == 'index.html' and str(rel.parent) != '.' else '' if rel.name == 'index.html' else str(rel))
            if route != expected:
                continue
            yield str(rel), route, source, parser

def catalog():
    from footer import source_component
    return {'sourceLocale': 'en', 'components': {'footer': source_component()}, 'pages': {
        rel: {'route': route, 'sourceHash': page_digest(source), 'units': parser.units,
              'scriptsRequiringReview': parser.scripts}
        for rel, route, source, parser in pages()}}

if __name__ == '__main__':
    target = ROOT / 'localization/source.en.json'
    target.write_text(json.dumps(catalog(), ensure_ascii=False, indent=2) + '\n')
    print(f'Inventoried {len(catalog()["pages"])} canonical public pages; English source unchanged.')
