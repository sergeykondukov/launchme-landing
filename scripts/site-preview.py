#!/usr/bin/env python3
"""Apply the shared homepage preview to built HTML, after localization."""
import argparse
import json
import re
from pathlib import Path

IMAGE = 'https://launchmeapp.com/images/website-preview.jpg'
MARKER = 'site-preview-image'


def normalize(source):
    if '</head>' not in source:
        return source
    head, tail = source.split('</head>', 1)
    # Replace preview metadata only; visible page images and article content stay intact.
    keys = {'og:image', 'og:image:url', 'og:image:secure_url', 'og:image:width',
            'og:image:height', 'og:image:alt', 'twitter:image', 'twitter:image:src',
            'twitter:image:alt'}
    def meta(match):
        attrs = dict((m[1].lower(), m[3]) for m in re.finditer(
            r'''([\w:-]+)\s*=\s*(["'])(.*?)\2''', match[0], re.S))
        return '' if attrs.get('property', attrs.get('name')) in keys else match[0]
    head = re.sub(r'[ \t]*<meta\b[^>]*>[ \t]*\n?', meta, head, flags=re.I)
    head = re.sub(r'<script\b[^>]*id="' + MARKER + r'"[^>]*>.*?</script>\s*', '', head, flags=re.S)
    canonical = re.search(r'<link\b[^>]*rel="canonical"[^>]*href="([^"]+)"', head)
    page = {'@context': 'https://schema.org', '@type': 'WebPage',
            'primaryImageOfPage': {'@type': 'ImageObject', 'url': IMAGE}}
    if canonical:
        page['@id'] = canonical[1]
    tags = (f'<meta property="og:image" content="{IMAGE}">\n'
            f'<meta name="twitter:image" content="{IMAGE}">\n'
            f'<script type="application/ld+json" id="{MARKER}">'
            + json.dumps(page, ensure_ascii=False) + '</script>\n')
    return head.rstrip() + '\n' + tags + '</head>' + tail


def run(root):
    count = 0
    for path in root.rglob('*.html'):
        if any(part.startswith('.') or part in {'node_modules', 'partials', 'localization', 'scripts'}
               for part in path.relative_to(root).parts):
            continue
        source = path.read_text()
        result = normalize(source)
        if result != source:
            path.write_text(result)
            count += 1
    print(f'Unified preview image: {count} HTML pages updated.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('root', type=Path)
    run(parser.parse_args().root)
