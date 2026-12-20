"""Dependencies of localized pages and the generated blog/features indexes."""
import html
import json
import re
from urllib.parse import urljoin, urlsplit

from catalog import ORIGIN
from rendering import ATTR
from build_cache import fingerprint


def referenced_routes(source, route):
    values = [html.unescape(m[3]) for m in ATTR.finditer(source) if m[1] == 'href']
    values += re.findall(r'https://launchmeapp\.com/[^\s"\'<>\\]*', source)
    paths = set()
    for value in values:
        url = urlsplit(urljoin(ORIGIN + route, value))
        if url.scheme != 'https' or url.netloc != urlsplit(ORIGIN).netloc:
            continue
        paths.add(url.path[:-len('index.html')] if url.path.endswith('/index.html') else url.path)
    return paths


def page_key(cache, source, route, entry, locales, available, footer, runtime, routes, identity=None):
    source_hash=fingerprint(source.encode())
    translation_hash=fingerprint(entry)
    footer_hash=fingerprint(footer.encode())
    refs_key=fingerprint([cache.engine,route,source_hash,translation_hash,footer_hash])
    refs=cache.get_value('route-refs',identity or route,refs_key)
    if not isinstance(refs,list) or not all(isinstance(r,str) for r in refs):
        refs=sorted(referenced_routes(source + footer + json.dumps(entry, ensure_ascii=False), route))
        cache.put_value('route-refs',identity or route,refs_key,refs)
    return fingerprint({'engine': cache.engine, 'source': source_hash,
                        'translation': translation_hash, 'locales': locales, 'available': available,
                        'footer': footer_hash, 'runtime': {p: fingerprint(s.encode()) for p, s in runtime.items()},
                        'routes': {r: routes.get(r) for r in sorted(refs)}})


def finish(output, locales, preview, cache, localize_search, generate_blog, validate_catalogs):
    if cache is None:
        localize_search(output)
        prefixes = [l['prefix'] + '/' if l['prefix'] else '' for l in locales]
        generate_blog(output, prefixes, preview=preview)
        validate_catalogs(output, prefixes, preview=preview)
        return
    hashes = {p: fingerprint(s.encode()) for p, s in output.items() if p.endswith('.html')}
    for locale in locales:
        prefix = locale['prefix'] + '/' if locale['prefix'] else ''
        features = prefix + 'features/index.html'
        if features in output:
            targets = {features}
            for href in re.findall(r'class="features-card__link"[^>]*href="([^"]+)"', output[features]):
                path = urlsplit(html.unescape(href)).path.lstrip('/')
                targets.add(path + 'index.html' if path.endswith('/') else path)
            key = fingerprint([cache.engine, preview, [(p, hashes.get(p)) for p in sorted(targets)]])
            result = cache.get('derived', features, key)
            if result is None:
                localize_search(output, selected={features})
                cache.put('derived', features, key, output[features])
            else:
                output[features] = result
        blog = prefix + 'blog/index.html'
        if blog in output:
            paths = [p for p in hashes if p.startswith(prefix + 'blog/')]
            key = fingerprint([cache.engine, preview, [(p, hashes[p]) for p in sorted(paths)]])
            result = cache.get('derived', blog, key)
            if result is None:
                generate_blog(output, [prefix], preview=preview)
                validate_catalogs(output, [prefix], preview=preview)
                cache.put('derived', blog, key, output[blog])
            else:
                output[blog] = result
