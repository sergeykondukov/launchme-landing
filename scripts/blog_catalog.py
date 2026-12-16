#!/usr/bin/env python3
"""Generate static blog listings from indexable article pages, including translations."""
import html
import json
import re
from datetime import date
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin

ROOT = Path(__file__).resolve().parents[1]
ORIGIN = 'https://launchmeapp.com'
REGIONS = re.compile(r'(<!-- BLOG_(CARDS|SIDEBAR) START -->)[\s\S]*?(<!-- BLOG_\2 END -->)')


def without_generated(source):
    return REGIONS.sub(lambda m: m[1] + '\n' + m[3], source)


def text(markup):
    markup = re.sub(r'<br\s*/?>', ' ', markup, flags=re.I)
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]*>', '', markup))).strip().replace(' — ', ': ')


class Article(HTMLParser):
    def __init__(self, source, path):
        super().__init__(convert_charrefs=True)
        self.meta = {}
        self.canonical = None
        self.noindex = False
        # Only metadata needs HTML parsing; avoid parsing every article body again.
        self.feed(source.split('</head>', 1)[0])
        self.path = path
        heading = re.search(r'<h1\b[^>]*>([\s\S]*?)</h1>', source, re.I)
        self.title = text(heading[1]) if heading else ''
        # Preserve the localized visible date and reading time, excluding the byline.
        match = re.search(r'<p\b[^>]*class="blog-meta"[^>]*>([\s\S]*?)</p>', source)
        self.byline = match[1] if match else ''
        time = re.search(r'<time\b[^>]*datetime="([^"]+)"[^>]*>', self.byline)
        self.modified = time[1][:10] if time else ''
        self.details = text(self.byline[time.start():]) if time else ''
        self.published = self.modified
        self.image = self.meta.get('og:image', '')
        for raw in re.findall(r'<script\b[^>]*type="application/ld\+json"[^>]*>([\s\S]*?)</script>', source):
            self.schema(json.loads(raw))
        if not self.image:
            main = re.search(r'<main\b[^>]*>([\s\S]*?)</main>', source)
            image = re.search(r'<img\b[^>]*src="([^"]+)"', main[1]) if main else None
            self.image = image[1] if image else '/images/website-preview.jpg'

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == 'meta':
            self.meta[attrs.get('property', attrs.get('name', ''))] = attrs.get('content', '')
            if attrs.get('name', '').lower() == 'robots':
                self.noindex |= 'noindex' in attrs.get('content', '').lower()
        if tag == 'link' and attrs.get('rel') == 'canonical':
            self.canonical = attrs.get('href')

    def schema(self, value):
        if isinstance(value, list):
            for child in value: self.schema(child)
        elif isinstance(value, dict):
            types = value.get('@type', [])
            if isinstance(types, str): types = [types]
            if set(types) & {'Article', 'BlogPosting', 'NewsArticle'}:
                self.title = text(value.get('headline', self.title))
                self.published = value.get('datePublished', self.published)[:10]
                self.modified = value.get('dateModified', self.modified)[:10]
                image = value.get('image', self.image)
                if isinstance(image, list): image = image[0] if image else self.image
                if isinstance(image, dict): image = image.get('url', self.image)
                self.image = image
            for child in value.values(): self.schema(child)

    def validate(self):
        if not all((self.title, self.meta.get('description'), self.image, self.published, self.modified, self.details)):
            raise ValueError(f'Incomplete blog article metadata: {self.path}')
        date.fromisoformat(self.published)
        date.fromisoformat(self.modified)
        if self.canonical != ORIGIN + '/' + self.path:
            raise ValueError(f'Unexpected article canonical: {self.path}')


def articles(files, prefix='', preview=False):
    directory = prefix + 'blog/'
    result = []
    for path, source in files.items():
        if not path.startswith(directory) or '/' in path[len(directory):] or not path.endswith('.html') or path == directory + 'index.html':
            continue
        article = Article(source, path)
        if (article.noindex and not preview) or not article.canonical:
            continue
        article.validate()
        result.append(article)
    return sorted(result, key=lambda a: (-date.fromisoformat(a.published).toordinal(), a.path))


def render(source, items):
    label = re.search(r'<template id="blog-read-label">([\s\S]*?)</template>', source)
    if not label or len(REGIONS.findall(source)) != 2:
        raise ValueError('Blog template must contain a read label and both generated regions')
    read = html.escape(text(label[1]))
    cards, links = [], []
    for i, article in enumerate(items):
        esc = lambda value: html.escape(value, quote=True)
        href = '/' + article.path
        title, description = esc(article.title), esc(article.meta['description'].replace(' — ', ': '))
        image = urljoin(article.canonical, article.image)
        if image.startswith(ORIGIN + '/'): image = image[len(ORIGIN):]
        cards.append(f'''<article class="blog-card">
    <a class="blog-card__inner" href="{esc(href)}">
        <div class="blog-card__thumb"><img src="{esc(image)}" alt="{title}" {'fetchpriority="high"' if i == 0 else 'loading="lazy"'} decoding="async"></div>
        <div class="blog-card__content">
            <h2 class="blog-card__title">{title}</h2>
            <p class="blog-card__excerpt">{description}</p>
            <div class="blog-card__footer"><span class="blog-card__read">{read}</span><span class="blog-card__meta">{esc(article.details)}</span></div>
        </div>
    </a>
</article>''')
        links.append(f'<li><a href="{esc(href)}" class="help-nav-link">{title}</a></li>')
    bodies = {'CARDS': '\n'.join(cards), 'SIDEBAR': '\n'.join(links)}
    return REGIONS.sub(lambda m: m[1] + '\n' + bodies[m[2]] + '\n' + m[3], source)


def generate(files, prefixes, preview=False):
    """Use the actual generated locale pages, never an English translation fallback."""
    counts = {}
    for prefix in prefixes:
        rel = prefix + 'blog/index.html'
        if rel not in files: continue
        items = articles(files, prefix, preview)
        files[rel] = render(files[rel], items)
        counts[prefix or 'en'] = len(items)
    return counts


def validate_catalogs(files, prefixes, preview=False):
    for prefix in prefixes:
        rel = prefix + 'blog/index.html'
        if rel not in files: continue
        expected = {'/' + a.path for a in articles(files, prefix, preview)}
        source = files[rel]
        for region in REGIONS.finditer(source):
            links = re.findall(r'<a\b[^>]*href="([^"]+)"', region[0])
            if len(links) != len(set(links)) or set(links) != expected:
                raise ValueError(f'Incomplete or duplicate blog {region[2]} links: {rel}')
        if len(REGIONS.findall(source)) != 2:
            raise ValueError(f'Missing blog catalog regions: {rel}')


def build(root=ROOT):
    files = {p.relative_to(root).as_posix(): p.read_text() for p in (root / 'blog').glob('*.html')}
    counts = generate(files, [''])
    validate_catalogs(files, [''])
    target = root / 'blog/index.html'
    source = files['blog/index.html']
    if target.read_text() != source: target.write_text(source)
    print(f'Blog catalog: {counts.get("en", 0)} indexable articles.')


if __name__ == '__main__':
    build()
