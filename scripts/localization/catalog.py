#!/usr/bin/env python3
"""Read-only source inventory. Never normalizes or serializes approved English HTML."""
import hashlib
import json
import re
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ORIGIN = 'https://launchmeapp.com'
EXCLUDED = {'node_modules', '.git', 'exports', 'partials', 'landing'}
PROTECTED = {'account', 'paddle', 'spaces', 'de', 'es', 'pt-br', 'tr', 'fr', 'pt-pt', 'ko', 'zh-hans', 'ja', 'hi', 'ru', 'it', 'vi', 'id', 'uk', 'fil', 'pl'}

def digest(value):
    return hashlib.sha256(value.encode()).hexdigest()

class Inventory(HTMLParser):
    def __init__(self, source):
        super().__init__(convert_charrefs=False)
        self.source = source
        self.offsets = [0]
        for line in source.splitlines(keepends=True):
            self.offsets.append(self.offsets[-1] + len(line))
        self.hidden = []
        self.units = {}
        self.spans = {}
        self.canonical = None
        self.noindex = False
        self.scripts = []

    def position_offset(self):
        line, col = self.getpos()
        return self.offsets[line - 1] + col

    def unit(self, value, start, kind):
        if not value.strip() or not any(c.isalpha() for c in value):
            return
        key = f'{kind}:{len(self.units):05d}'
        self.units[key] = value
        self.spans[key] = (start, start + len(value), kind)

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in ('script', 'style'):
            self.hidden.append(tag)
            if tag == 'script':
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
        if self.hidden and self.hidden[-1] == tag:
            self.hidden.pop()

    def handle_data(self, data):
        if not self.hidden:
            self.unit(data, self.position_offset(), 'text')

    def handle_entityref(self, name):
        if not self.hidden:
            self.unit('&' + name + ';', self.position_offset(), 'text')

    def handle_charref(self, name):
        if not self.hidden:
            self.unit('&#' + name + ';', self.position_offset(), 'text')

def pages(root=ROOT):
    for file in sorted(root.rglob('*.html')):
        rel = file.relative_to(root)
        if any(part.startswith('.') or part in EXCLUDED for part in rel.parts):
            continue
        if rel.parts[0] in PROTECTED:
            continue
        source = file.read_text()
        parser = Inventory(source)
        parser.feed(source)
        # Canonical is the existing routing authority: excludes legacy aliases and utilities.
        if parser.noindex or not parser.canonical or not parser.canonical.startswith(ORIGIN + '/'):
            continue
        route = parser.canonical[len(ORIGIN):]
        expected = '/' + (str(rel.parent) + '/' if rel.name == 'index.html' and str(rel.parent) != '.' else '' if rel.name == 'index.html' else str(rel))
        if route != expected:
            continue
        yield str(rel), route, source, parser

def catalog():
    return {'sourceLocale': 'en', 'pages': {
        rel: {'route': route, 'sourceHash': digest(source), 'units': parser.units,
              'scriptsRequiringReview': parser.scripts}
        for rel, route, source, parser in pages()}}

if __name__ == '__main__':
    target = ROOT / 'localization/source.en.json'
    target.write_text(json.dumps(catalog(), ensure_ascii=False, indent=2) + '\n')
    print(f'Inventoried {len(catalog()["pages"])} canonical public pages; English source unchanged.')
