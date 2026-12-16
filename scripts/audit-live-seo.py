#!/usr/bin/env python3
"""Read-only production audit of sitemap pages or a Search Console CSV export."""
import argparse
import csv
import json
import sys
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from html.parser import HTMLParser
from pathlib import Path
from urllib.request import Request, urlopen
from xml.etree import ElementTree as ET

ORIGIN = 'https://launchmeapp.com'
NS = '{http://www.sitemaps.org/schemas/sitemap/0.9}'
sys.path.insert(0, str(Path(__file__).parent / 'localization'))
from schema import product_snippet_issues


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.lang = None
        self.canonical, self.robots, self.alternates = [], [], {}
        self.title, self.description = [], []
        self.in_title = False
        self.schema_text = None
        self.schemas, self.schema_errors = [], []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == 'html': self.lang = a.get('lang')
        if tag == 'title': self.in_title = True
        if tag == 'script' and a.get('type') == 'application/ld+json': self.schema_text = ''
        if tag == 'link' and a.get('rel') == 'canonical': self.canonical.append(a.get('href'))
        if tag == 'link' and a.get('hreflang'): self.alternates[a['hreflang']] = a.get('href')
        if tag == 'meta' and a.get('name', '').lower() in ('robots', 'googlebot'):
            self.robots.append(a.get('content', ''))
        if tag == 'meta' and a.get('name') == 'description': self.description.append(a.get('content'))

    def handle_endtag(self, tag):
        if tag == 'title': self.in_title = False
        if tag == 'script' and self.schema_text is not None:
            try: self.schemas.append(json.loads(self.schema_text))
            except ValueError as e: self.schema_errors.append(str(e))
            self.schema_text = None

    def handle_data(self, data):
        if self.in_title: self.title.append(data)
        if self.schema_text is not None: self.schema_text += data


def fetch(url):
    with urlopen(Request(url, headers={'User-Agent': 'LaunchMe-SEO-audit/1.0'}), timeout=30) as r:
        return r.status, r.url, dict(r.headers), r.read().decode('utf-8')


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--csv', type=Path)
    p.add_argument('--output', type=Path, required=True)
    args = p.parse_args()
    sitemap_urls, sitemap_errors = set(), []

    def sitemap(url):
        try:
            status, final, headers, body = fetch(url)
            tree = ET.fromstring(body)
            locations = [e.text for e in tree.iter(NS + 'loc')]
            if tree.tag == NS + 'sitemapindex':
                for location in locations: sitemap(location)
            else: sitemap_urls.update(locations)
        except Exception as e:
            sitemap_errors.append({'url': url, 'error': str(e)})

    _, _, _, robots = fetch(ORIGIN + '/robots.txt')
    for line in robots.splitlines():
        if line.lower().startswith('sitemap:'): sitemap(line.split(':', 1)[1].strip())
    urls = [r['URL'] for r in csv.DictReader(args.csv.open())] if args.csv else sorted(sitemap_urls)

    def check(url):
        row = {'url': url, 'issues': []}
        try:
            status, final, headers, body = fetch(url)
            page = Page()
            page.feed(body)
            row.update(status=status, final=final, lang=page.lang, canonical=page.canonical,
                       title=''.join(page.title), alternates=page.alternates)
            if final != url: row['issues'].append('redirect')
            if page.canonical != [url]: row['issues'].append('canonical')
            directives = ' '.join(page.robots) + ' ' + next((v for k, v in headers.items() if k.lower() == 'x-robots-tag'), '')
            if 'noindex' in directives.lower(): row['issues'].append('noindex')
            if not page.lang or (page.alternates and page.alternates.get(page.lang) != url): row['issues'].append('language/self-hreflang')
            if not page.title or not page.description: row['issues'].append('title/description')
            if page.schema_errors: row['issues'].append('json-ld')
            if any(product_snippet_issues(schema) for schema in page.schemas): row['issues'].append('product-snippet')
            if url not in sitemap_urls: row['issues'].append('absent-from-sitemaps')
            if any(target not in sitemap_urls for target in page.alternates.values()): row['issues'].append('alternate-absent-from-sitemaps')
        except Exception as e:
            row['issues'].append(str(e))
        return row

    with ThreadPoolExecutor(max_workers=6) as pool:
        rows = list(pool.map(check, urls))
    by_url = {row['url']: row for row in rows}
    for row in rows:
        for target in row.get('alternates', {}).values():
            other = by_url.get(target)
            if other and other.get('alternates') != row['alternates']:
                row['issues'].append('nonreciprocal-hreflang')
                break
    summary = {'checked': len(rows), 'sitemapUrls': len(sitemap_urls), 'sitemapErrors': sitemap_errors,
               'issues': dict(Counter(i for row in rows for i in row['issues'])),
               'locales': dict(Counter(row.get('lang', 'failed') for row in rows)), 'robots': robots}
    args.output.write_text(json.dumps({'summary': summary, 'pages': rows}, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    sys.exit(bool(summary['issues'] or sitemap_errors))


if __name__ == '__main__': main()
