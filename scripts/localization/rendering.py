"""Source-preserving URL and runtime adapters for localized copies only."""
import html
import json
import re
from html.parser import HTMLParser
from urllib.parse import urljoin, urlsplit

from catalog import ROOT, ORIGIN
from schema import localize_page_metadata, encode_text

ATTR = re.compile(r'''([\w:-]+)\s*=\s*(["'])(.*?)\2''', re.S)

class URLRenderer(HTMLParser):
    def __init__(self, source, route, localized_route, translated_routes, locale=None):
        super().__init__(convert_charrefs=False)
        self.source, self.route, self.localized_route = source, route, localized_route
        self.translated_routes = translated_routes
        self.changes = []
        self.locale = locale
        self.jsonld = False
        self.lines = [0]
        for line in source.splitlines(keepends=True):
            self.lines.append(self.lines[-1] + len(line))

    def position_offset(self):
        line, col = self.getpos()
        return self.lines[line - 1] + col

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if tag == "script":
            self.jsonld = values.get("type") == "application/ld+json"
        raw = self.get_starttag_text()
        for m in ATTR.finditer(raw):
            name, quote, value = m.groups()
            decoded = html.unescape(value)
            target = None
            if tag == 'link' and values.get('rel') == 'canonical' and name == 'href':
                target = ORIGIN + self.localized_route
            elif tag == 'meta' and name == 'content' and (values.get('property') or values.get('name')) in ('og:url', 'twitter:url'):
                target = ORIGIN + self.localized_route
            elif name in ('src', 'href', 'poster', 'action', 'data-src'):
                url = urlsplit(urljoin(ORIGIN + self.route, decoded))
                internal = url.scheme == 'https' and url.netloc == urlsplit(ORIGIN).netloc
                # "/blog/index.html" and "/blog/" are the same page; routes use the directory form.
                path = url.path[:-len('index.html')] if url.path.endswith('/index.html') else url.path
                if tag == 'a' and name == 'href' and internal and path in self.translated_routes:
                    target = self.translated_routes[path] +('?' + url.query if url.query else '') + ('#' + url.fragment if url.fragment else '')
                elif decoded and not decoded.startswith(('/', '#', '?')) and not urlsplit(decoded).scheme:
                    # Root-relative assets avoid production-origin <base> and preserve local previews.
                    target = url.path + ('?' + url.query if url.query else '') + ('#' + url.fragment if url.fragment else '')
            elif name == 'srcset':
                # Existing source sets contain ordinary file URLs, never data URIs.
                if 'data:' not in decoded:
                    candidates = []
                    for candidate in decoded.split(','):
                        parts = candidate.strip().split()
                        if parts and not parts[0].startswith('/') and not urlsplit(parts[0]).scheme:
                            parts[0] = urlsplit(urljoin(ORIGIN + self.route, parts[0])).path
                        candidates.append(' '.join(parts))
                    target = ', '.join(candidates)
            if target is not None and target != decoded:
                start = self.position_offset() + m.start(3)
                self.changes.append((start, self.position_offset() + m.end(3), html.escape(target, quote=True)))

    def handle_endtag(self, tag):
        if tag == 'script':self.jsonld = False

    def handle_data(self, data):
        if self.jsonld and self.locale:
            schema = json.loads(data)
            routes = {ORIGIN + route: ORIGIN + target for route, target in self.translated_routes.items()}
            schema = localize_page_metadata(schema, self.locale, routes)
            text = json.dumps(schema, ensure_ascii=False, indent=2).replace('<', '\\u003c').replace('>', '\\u003e')
            start = self.position_offset()
            self.changes.append((start, start + len(data), text))

    def render(self):
        self.feed(self.source)
        self.close()
        result = self.source
        for start, end, text in sorted(self.changes, reverse=True):
            result = result[:start] + text + result[end:]
        return result


def runtime_assets(code, messages, root=None, paths=None):
    root = ROOT if root is None else root
    output = {}
    if paths and 'js/features.js' in paths:
        source = (root / 'js/features.js').read_text()
        old = "`Found ${found.length} ${found.length === 1 ? 'Feature' : 'Features'}`"
        phrase = 'Features found: {number}'
        if old not in source or messages.get(phrase, '').count('{number}') != 1:
            raise ValueError(f'Missing or invalid Features runtime translation: {code}')
        source = source.replace(old, '(' + json.dumps(messages[phrase], ensure_ascii=False) + ').replace("{number}", String(found.length))')
        output[f'localized-assets/{code}/js/features.js'] = source
    scripts = {
        'js/header-menu.js': [('literal', 'Open menu'), ('literal', 'Close menu')],
        'js/cookie-consent.js': [
            ('literal', 'Cookie preferences'), ('literal', 'Cookie settings'),
            ('html', 'A little about cookies'),
            ('html', 'We use optional analytics to understand how our website is used. You can accept or reject analytics cookies.'),
            ('html', 'Privacy Policy'), ('html', 'Reject analytics'), ('html', 'Accept analytics')],
    }
    if paths and 'js/dock.js' in paths:
        scripts['js/dock.js'] = [('literal', 'See less'), ('literal', 'See more'), ('literal', 'Pause Dock slideshow'), ('literal', 'Play Dock slideshow')]
    if paths and 'js/sections.js' in paths:
        scripts['js/sections.js'] = [('literal', 'Go to slide ')]
    if paths and 'js/music.js' in paths:
        scripts['js/music.js'] = [('literal', 'Play slideshow'), ('literal', 'Pause slideshow'), ('music-template', 'Go to widget style {number}')]
    if paths and 'js/feature-page.js' in paths:
        scripts['js/feature-page.js'] = [('literal', text) for text in ('Pause preview', 'Pause screen recording', 'Play preview', 'Play screen recording')]
    for path, phrases in scripts.items():
        source = (root / path).read_text()
        for kind, english in phrases:
            if english not in messages:
                raise ValueError(f'Missing runtime translation: {code}: {english}')
            if kind == 'music-template':
                old = '`Go to widget style ${index + 1}`'
                if messages[english].count('{number}') != 1:
                    raise ValueError(f'Invalid runtime number placeholder: {code}: {english}')
                translated = '(' + json.dumps(messages[english], ensure_ascii=False) + ').replace("{number}", String(index + 1))'
            elif kind == 'literal':
                old = "'" + english + "'"
                translated = json.dumps(messages[english], ensure_ascii=False)
            else:
                old = '>' + english + '<'
                text = html.escape(messages[english], quote=False)
                text = text.replace('\\', '\\\\').replace('`', '\\`').replace('${', '\\${')
                translated = '>' + text + '<'
            if old not in source:
                raise ValueError(f'Runtime source changed; review adapter: {path}: {english}')
            source = source.replace(old, translated)
        if path == 'js/cookie-consent.js':
            # Page-language dimension for GA4, sent only after consent with the existing config.
            # Language stays separate from country/currency, which GA derives independently.
            old = "window.gtag('config', GA_ID);"
            if source.count(old) != 1:
                raise ValueError('Runtime source changed; review analytics adapter: js/cookie-consent.js')
            source = source.replace(old, "window.gtag('config', GA_ID, { content_language: " + json.dumps(code) + " });")
        output[f'localized-assets/{code}/{path}'] = source
    return output
