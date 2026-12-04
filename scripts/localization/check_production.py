#!/usr/bin/env python3
"""HTTP check of the published build served locally (see `serve.py --production`).

Verifies: every sitemap URL returns 200 and is indexable; every hreflang/canonical target
returns 200; hreflang is reciprocal; every internal link on every localized page returns 200;
robots.txt allows crawling and points to the sitemap index.
"""
import argparse
import re
import sys
from concurrent.futures import ThreadPoolExecutor
from html.parser import HTMLParser
import time
from urllib.error import HTTPError, URLError
from urllib.parse import urljoin, urlsplit
from urllib.request import Request, urlopen
from xml.etree import ElementTree

NS = {'s': 'http://www.sitemaps.org/schemas/sitemap/0.9'}
PROD = 'https://launchmeapp.com'


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.hrefs, self.alternates, self.canonical, self.robots = [], {}, None, []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == 'a' and a.get('href'):
            self.hrefs.append(a['href'])
        if tag == 'link' and a.get('rel') == 'alternate' and a.get('hreflang'):
            self.alternates[a['hreflang']] = a['href']
        if tag == 'link' and a.get('rel') == 'canonical':
            self.canonical = a.get('href')
        if tag == 'meta' and a.get('name') == 'robots':
            self.robots.append(a.get('content', ''))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--origin', default='http://127.0.0.1:3001')
    origin = parser.parse_args().origin.rstrip('/')
    if urlsplit(origin).hostname not in ('127.0.0.1', 'localhost'):
        raise SystemExit('Local servers only')
    errors, cache = [], {}

    def fetch(path, method='GET'):
        url = origin + path
        key = (url, method)
        if key not in cache:
            for attempt in range(4):
                try:
                    with urlopen(Request(url, method=method), timeout=15) as r:
                        cache[key] = (r.status, r.headers.get('X-Robots-Tag', ''), r.read().decode('utf-8', 'replace') if method == 'GET' else '')
                    break
                except HTTPError as e:
                    cache[key] = (e.code, '', '')
                    break
                except URLError:
                    if attempt == 3:
                        raise
                    time.sleep(0.3 * (attempt + 1))
        return cache[key]

    def local(url):  # production URL -> local path
        return url[len(PROD):] if url.startswith(PROD) else None

    robots = fetch('/robots.txt')[2]
    if re.search(r'(?m)^Disallow:\s*/\s*$', robots):
        errors.append('robots.txt blocks everything')
    if PROD + '/sitemaps/index.xml' not in robots:
        errors.append('robots.txt does not reference the localized sitemap index')

    index = ElementTree.fromstring(fetch('/sitemaps/index.xml')[2])
    pages = []
    for loc in [e.text for e in index.findall('s:sitemap/s:loc', NS)]:
        status, _, body = fetch(local(loc))
        if status != 200:
            errors.append(f'sitemap {loc}: {status}')
            continue
        pages += [e.text for e in ElementTree.fromstring(body).findall('s:url/s:loc', NS)]
    print(f'{len(pages)} sitemap URLs')

    def check_page(url):
        out = []
        path = local(url)
        status, xrobots, body = fetch(path)
        if status != 200:
            return [f'{url}: HTTP {status}']
        if 'noindex' in xrobots:
            out.append(f'{url}: X-Robots-Tag noindex')
        p = Links()
        p.feed(body)
        if p.canonical != url:
            out.append(f'{url}: canonical {p.canonical}')
        if any('noindex' in r for r in p.robots):
            out.append(f'{url}: meta noindex')
        for lang, href in p.alternates.items():
            target = local(href)
            if target is None or fetch(target, 'HEAD')[0] != 200:
                out.append(f'{url}: hreflang {lang} -> {href} not 200')
                continue
            back = Links()
            back.feed(fetch(target)[2])
            if back.alternates.get(lang) != href or back.alternates.get('x-default') is None:
                out.append(f'{url}: hreflang {lang} target not self-referencing')
            # reciprocity: the target must link back here
            mine = [l for l, h in back.alternates.items() if h == url]
            if not mine:
                out.append(f'{url}: {href} does not link back')
        for href in p.hrefs:
            if href.startswith(('#', 'mailto:', 'tel:', 'javascript:', 'launchme:')):
                continue
            absolute = urljoin(url, href)
            parts = urlsplit(absolute)
            if parts.netloc and parts.netloc != urlsplit(PROD).netloc:
                continue  # external
            target = parts.path + (('?' + parts.query) if parts.query else '')
            if not parts.path or parts.path.startswith('/updates/') or parts.path.endswith(('.dmg', '.zip')):
                continue
            if fetch(target, 'HEAD')[0] != 200:
                out.append(f'{url}: broken internal link {href}')
        return out

    with ThreadPoolExecutor(3) as pool:
        for result in pool.map(check_page, pages):
            errors += result
    if errors:
        print(f'{len(errors)} problem(s):')
        for e in sorted(set(errors))[:60]:
            print(' -', e)
        sys.exit(1)
    print(f'OK: {len(pages)} URLs return 200, self-canonical, indexable, hreflang reciprocal; internal links valid; robots + sitemap index OK.')


if __name__ == '__main__':
    main()
