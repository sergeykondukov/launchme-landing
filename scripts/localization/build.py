#!/usr/bin/env python3
"""Build only fully reviewed page translations into an isolated preview directory."""
import argparse
import html
import json
import re
from pathlib import Path
from urllib.parse import urljoin, urlsplit
from catalog import ROOT, ORIGIN, pages, digest

STATUSES = {'missing', 'draft', 'translated', 'reviewed', 'published', 'outdated'}

def load_inputs():
    locales = json.loads((ROOT / 'localization/locales.json').read_text())['locales']
    sources = {rel: (route, source, parser) for rel, route, source, parser in pages()}
    translations = {}
    for locale in locales:
        code = locale['locale']
        if code == 'en':
            continue
        data = json.loads((ROOT / f'localization/{code}.json').read_text())
        if data['locale'] != code:
            raise ValueError(f'Locale mismatch: {code}')
        for rel, entry in data['pages'].items():
            if rel not in sources:
                raise ValueError(f'Unknown page: {code}/{rel}')
            if entry.get('status') not in STATUSES:
                raise ValueError(f'Unknown translation status: {code}/{rel}')
            if entry['status'] != 'published':
                continue
            route, source, parser = sources[rel]
            if entry.get('sourceHash') != digest(source):
                raise ValueError(f'Outdated source: {code}/{rel}')
            units = entry.get('units', {})
            if units.keys() != parser.units.keys():
                raise ValueError(f'Missing or extra translation keys: {code}/{rel}')
            for key, value in units.items():
                if not isinstance(value, str) or not value.strip() or '\ufffd' in value:
                    raise ValueError(f'Empty or invalid translation: {code}/{rel}/{key}')
                if re.findall(r'\{\{[^}]+\}\}', value) != re.findall(r'\{\{[^}]+\}\}', parser.units[key]):
                    raise ValueError(f'Placeholder mismatch: {code}/{rel}/{key}')
            # Static text extraction alone cannot certify client-generated text or JSON-LD.
            # Require explicit review of each of these surfaces before SEO publication.
            for check in ('linguisticReview', 'runtimeReview', 'structuredDataReview', 'businessDataReview', 'layoutReview'):
                if entry.get(check) is not True:
                    raise ValueError(f'Missing {check}: {code}/{rel}')
            translations[(code, rel)] = entry
    return locales, sources, translations

def language_path(locale, route):
    return '/' + locale['prefix'] + route if locale['prefix'] else route

def build(out):
    out = out.resolve()
    if out == ROOT.resolve() or out in ROOT.resolve().parents:
        raise ValueError('Preview cannot overwrite the project or its parents')
    locales, sources, translations = load_inputs()
    locale_map = {l['locale']: l for l in locales}
    route_files = {route: rel for rel, (route, _, _) in sources.items()}
    output = {}
    for rel, (route, source, parser) in sources.items():
        available = [l for l in locales if l['locale'] == 'en' or (l['locale'], rel) in translations]
        if len(available) == 1:
            continue  # Leave approved English bytes untouched until a real translation exists.
        alternates = '\n'.join(f'<link rel="alternate" hreflang="{l["hreflang"]}" href="{ORIGIN}{language_path(l, route)}">' for l in available)
        alternates += f'\n<link rel="alternate" hreflang="x-default" href="{ORIGIN}{route}">'
        for locale in available:
            code = locale['locale']
            result = source
            if code != 'en':
                entry = translations[(code, rel)]
                for key, (start, end, kind) in sorted(parser.spans.items(), key=lambda x: x[1][0], reverse=True):
                    result = result[:start] + html.escape(entry['units'][key], quote=kind == 'attribute') + result[end:]
                result = re.sub(r'<html\b[^>]*>', f'<html lang="{locale["htmlLang"]}" dir="{locale["dir"]}">', result, count=1)
                # Only rewrite anchor navigation to known, published equivalent pages.
                # Payment, authentication, downloads, script URLs and custom protocols are excluded.
                def local_link(m):
                    before, quote, href = m.groups()
                    url = urlsplit(urljoin(ORIGIN + route, html.unescape(href)))
                    target = route_files.get(url.path)
                    if url.scheme != 'https' or url.netloc != 'launchmeapp.com' or not target or (code, target) not in translations:
                        return m.group(0)
                    suffix = ('?' + url.query if url.query else '') + ('#' + url.fragment if url.fragment else '')
                    return before + quote + html.escape(language_path(locale, url.path) + suffix, quote=True) + quote
                result = re.sub(r'(<a\b[^>]*?\bhref\s*=\s*)([\'"])(.*?)\2', local_link, result, flags=re.I)
                # Resolve relative assets against their original English page without altering scripts.
                result = result.replace('<head>', f'<head>\n<base href="{ORIGIN}{route}">', 1)
                result = re.sub(r'(<link\b[^>]*rel="canonical"[^>]*href=")[^"]*', lambda m: m[1] + ORIGIN + language_path(locale, route), result)
                result = re.sub(r'(<meta\b[^>]*(?:property|name)="(?:og:url|twitter:url)"[^>]*content=")[^"]*', lambda m: m[1] + ORIGIN + language_path(locale, route), result)
            links = ' '.join(f'<a href="{language_path(l, route)}" lang="{l["htmlLang"]}" data-site-language="{l["locale"]}"' + (' aria-current="page"' if l == locale else '') + f'>{l["nativeName"]}</a>' for l in available)
            # Native names provide a language-neutral label without modifying approved English copy.
            switcher = f'<nav class="site-languages" aria-label="{locale["nativeName"]}">{links}</nav>'
            if '</footer>' in result:
                result = result.replace('</footer>', switcher + '\n</footer>', 1)
            else:
                result = result.replace('</body>', switcher + '\n</body>', 1)
            result = result.replace('</head>', alternates + '\n<link rel="stylesheet" href="/css/site-languages.css">\n<script src="/js/site-languages.js" defer></script>\n</head>', 1)
            path = (locale['prefix'] + '/' if locale['prefix'] else '') + rel
            output[path] = result
    out.mkdir(parents=True, exist_ok=True)
    # Only remove files created by our previous build.
    manifest = out / 'manifest.json'
    if manifest.exists():
        for rel in json.loads(manifest.read_text())['files']:
            file = (out / rel).resolve()
            if out.resolve() not in file.parents:
                raise ValueError('Unsafe manifest path')
            file.unlink(missing_ok=True)
    for rel, source in output.items():
        target = out / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(source)
    urls = [ORIGIN + route for route, _, _ in sources.values()]
    urls += [ORIGIN + language_path(locale_map[code], sources[rel][0]) for code, rel in translations]
    sitemap = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + '\n'.join('<url><loc>' + html.escape(url) + '</loc></url>' for url in sorted(set(urls))) + '\n</urlset>\n'
    (out / 'sitemap.xml').write_text(sitemap)
    manifest.write_text(json.dumps({'files': sorted(output), 'translatedPages': len(translations)}, indent=2) + '\n')
    print(f'Preview: {len(output)} pages; {len(translations)} published translations. Production untouched.')

if __name__ == '__main__':
    args = argparse.ArgumentParser()
    args.add_argument('--validate', action='store_true')
    args.add_argument('--output', type=Path, default=ROOT / '.localization-build')
    options = args.parse_args()
    if options.validate:
        locales, sources, translations = load_inputs()
        print(f'Valid: {len(locales)} locales, {len(sources)} source pages, {len(translations)} publishable translations.')
    else:
        build(options.output)
