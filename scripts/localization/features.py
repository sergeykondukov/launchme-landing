"""Build Features search from localized visible copy and dedicated page content."""
import html
import re
from urllib.parse import urlsplit


def searchable_text(source):
    source = re.sub(r'<(script|style)\b[^>]*>[\s\S]*?</\1>', '', source, flags=re.I)
    source = re.sub(r'<section\b[^>]*(?:class="[^"]*\bfeature-explore\b[^"]*"|id="download")[^>]*>[\s\S]*?</section>', '', source, flags=re.I)
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]*>', ' ', source))).strip()


def localize_search(output, selected=None):
    for path, source in list(output.items()):
        if selected is not None and path not in selected:
            continue
        if path != 'features/index.html' and not path.endswith('/features/index.html'):
            continue

        def card(match):
            markup = match[0]
            link = re.search(r'class="features-card__link"[^>]*href="([^"]+)"', markup)
            linked_text = ''
            if link:
                target = urlsplit(html.unescape(link[1])).path.lstrip('/') + 'index.html'
                linked = output.get(target, '')
                main = re.search(r'<main\b[^>]*>([\s\S]*?)</main>', linked)
                if main:
                    linked_text = searchable_text(main[1])
            # Keep English aliases and tags, including revenue, alongside local terminology.
            old = re.search(r'data-search="([^"]*)"', markup)
            if old:
                text = ' '.join((html.unescape(old[1]), searchable_text(markup), linked_text))
                markup = markup[:old.start(1)] + html.escape(text, quote=True) + markup[old.end(1):]
            return markup

        output[path] = re.sub(r'<article\b[^>]*data-feature\b[^>]*>[\s\S]*?</article>', card, source)
