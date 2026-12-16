#!/usr/bin/env python3
"""Audit a production localization overlay, including links and fragment IDs."""
import argparse
import json
import sys
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit

sys.path.insert(0, str(Path(__file__).parent / 'localization'))
from catalog import ROOT, ORIGIN
import build
from schema import product_snippet_issues


class Page(HTMLParser):
    def __init__(self, text):
        super().__init__()
        self.ids, self.links, self.assets, self.schemas, self.errors = set(), [], [], [], []
        self.h1, self.schema = 0, None
        self.feed(text)

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if a.get('id'): self.ids.add(a['id'])
        if tag == 'h1': self.h1 += 1
        if tag == 'a' and a.get('href'): self.links.append(a['href'])
        if tag in ('img', 'script', 'source') and a.get('src'): self.assets.append(a['src'])
        if tag == 'link' and a.get('rel') in ('stylesheet', 'icon'): self.assets.append(a.get('href', ''))
        if tag == 'script' and a.get('type') == 'application/ld+json': self.schema = ''

    def handle_data(self, data):
        if self.schema is not None: self.schema += data

    def handle_endtag(self, tag):
        if tag == 'script' and self.schema is not None:
            try: self.schemas.append(json.loads(self.schema))
            except ValueError as e: self.errors.append(str(e))
            self.schema = None


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--overlay', type=Path, required=True)
    p.add_argument('--output', type=Path, required=True)
    args = p.parse_args()
    cache, issues = {}, []
    locales, sources, translations = build.load_inputs()
    locale_map = {locale['locale']: locale for locale in locales}
    for code, rel in sorted(set(build.OUTDATED)):
        route = build.language_path(locale_map[code], sources[rel][0])
        issues.append([route, 'outdated-translation', rel])

    def file_for(path):
        rel = unquote(path).lstrip('/')
        for base in (args.overlay, ROOT):
            file = base / rel
            if file.is_dir(): file = file / 'index.html'
            if file.is_file(): return file

    def page_for(file):
        if file not in cache: cache[file] = Page(file.read_text())
        return cache[file]

    files = list(args.overlay.rglob('*.html'))
    for file in files:
        rel = file.relative_to(args.overlay).as_posix()
        route = '/' + (rel[:-10] if rel.endswith('index.html') else rel)
        page = page_for(file)
        if page.h1 != 1: issues.append([route, 'h1-count', str(page.h1)])
        for error in page.errors: issues.append([route, 'json-ld', error])
        for schema in page.schemas:
            for error in product_snippet_issues(schema):
                issues.append([route, 'product-snippet', error])
        for href in set(page.links + page.assets):
            target = urlsplit(urljoin(ORIGIN + route, href))
            if target.scheme not in ('http', 'https') or target.netloc != urlsplit(ORIGIN).netloc: continue
            if target.path.startswith('/updates/'): continue
            dest = file_for(target.path)
            if not dest:
                issues.append([route, 'missing-target', href])
            elif target.fragment and dest.suffix == '.html' and unquote(target.fragment) not in page_for(dest).ids:
                issues.append([route, 'missing-fragment', href])
    result = {'pages': len(files), 'currentTranslations': len(translations),
              'summary': dict(Counter(row[1] for row in issues)), 'issues': issues}
    args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps({k: v for k, v in result.items() if k != 'issues'}, indent=2))
    sys.exit(bool(issues))


if __name__ == '__main__': main()
