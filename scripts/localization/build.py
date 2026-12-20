#!/usr/bin/env python3
"""Build only fully reviewed page translations into an isolated preview directory."""
import argparse
import html
import json
import re
from pathlib import Path
from catalog import ROOT, ORIGIN, pages, page_digest
from rendering import URLRenderer, runtime_assets
from schema import encode_text
from business import assert_business_unchanged
from switcher import markup as switcher_markup, insert as insert_switcher
from footer import translated_footer, footer_markup, replace_footer, FOOTER_RE
from features import localize_search
from blog_catalog import generate as generate_blog, validate_catalogs
from build_cache import fingerprint
from cache_dependencies import page_key, finish

STATUSES = {'missing', 'draft', 'translated', 'reviewed', 'published', 'outdated'}


def validate_locales(locales):
    codes, prefixes = set(), set()
    for locale in locales:
        code, prefix = locale['locale'], locale['prefix']
        if not re.fullmatch(r'[a-z]{2,3}(?:-[A-Za-z0-9]{2,8})*', code):
            raise ValueError(f'Invalid locale code: {code}')
        if code in codes or prefix in prefixes:
            raise ValueError('Duplicate locale or URL prefix')
        if (code == 'en' and prefix != '') or (code != 'en' and not re.fullmatch(r'[a-z]{2,3}(?:-[a-z0-9]{2,8})*', prefix)):
            raise ValueError(f'Unsafe locale prefix: {prefix}')
        # Keep internal Filipino resource IDs and /fil/ URLs stable while using
        # the ISO 639-1 Tagalog code in search-facing language annotations.
        language = {'fil': 'tl'}.get(code, code)
        if locale['htmlLang'] != language or locale['hreflang'] != language or locale['dir'] not in ('ltr', 'rtl'):
            raise ValueError(f'Inconsistent language metadata: {code}')
        if any(c in locale['nativeName'] for c in '<>"'):
            raise ValueError(f'Invalid native language name: {code}')
        codes.add(code); prefixes.add(prefix)
    if 'en' not in codes:
        raise ValueError('English source locale is required')


def placeholders(value):
    return sorted(re.findall(r'\{\{[^}]+\}\}|\$\{[^}]+\}|(?<!\{)\{[A-Za-z_][\w.]*\}(?!\})|%(?:\([^)]+\))?[sdif]', value))

# Production build only: a published page whose English source changed is skipped (English fallback,
# no hreflang, no sitemap entry) instead of failing the whole deployment. Set by publish.py.
SKIP_OUTDATED = True  # an English edit never blocks a build: that page falls back to English
OUTDATED = []
WAIVER_PREFIX = 'owner-waived'

def review_passed(entry, check):
    value = entry.get(check)
    if value is True:
        return True
    # Owner may publish before a native/layout review; the waiver is explicit and auditable in the JSON.
    return check in ('linguisticReview', 'layoutReview') and isinstance(value, str) and value.startswith(WAIVER_PREFIX)

def load_inputs(include_translated=False, cache=None):
    OUTDATED.clear()
    locales = json.loads((ROOT / 'localization/locales.json').read_text())['locales']
    validate_locales(locales)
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
            if entry['status'] != 'published' and not (include_translated and entry['status'] in ('translated', 'reviewed')):
                continue
            route, source, parser = sources[rel]
            if entry.get('sourceHash') != page_digest(source):
                if SKIP_OUTDATED and entry['status'] == 'published':
                    OUTDATED.append((code, rel))
                    continue
                raise ValueError(f'Outdated source: {code}/{rel}')
            proof = fingerprint([cache.engine, entry, page_digest(source)]) if cache else None
            if cache and cache.get_value('translation-check', code + '/' + rel, proof) is True:
                translations[(code, rel)] = entry
                continue
            units = entry.get('units', {})
            if units.keys() != parser.units.keys():
                raise ValueError(f'Missing or extra translation keys: {code}/{rel}')
            for key, value in units.items():
                if not isinstance(value, str) or not value.strip() or '\ufffd' in value:
                    raise ValueError(f'Empty or invalid translation: {code}/{rel}/{key}')
                if placeholders(value) != placeholders(parser.units[key]):
                    raise ValueError(f'Placeholder mismatch: {code}/{rel}/{key}')
            # Static text extraction alone cannot certify client-generated text or JSON-LD.
            # Require explicit review of each of these surfaces before SEO publication.
            for check in ('linguisticReview', 'runtimeReview', 'structuredDataReview', 'businessDataReview', 'layoutReview'):
                if entry['status'] == 'published' and not review_passed(entry, check):
                    raise ValueError(f'Missing {check}: {code}/{rel}')
            translations[(code, rel)] = entry
            if cache:
                cache.put_value('translation-check', code + '/' + rel, proof, True)
    return locales, sources, translations

def language_path(locale, route):
    return '/' + locale['prefix'] + route if locale['prefix'] else route

def build(out, include_translated=False, page_filter=None, cache=None, inputs=None):
    out = out.resolve()
    if out == ROOT.resolve() or out in ROOT.resolve().parents:
        raise ValueError('Preview cannot overwrite the project or its parents')
    locales, sources, translations = inputs or load_inputs(include_translated, cache=cache)
    selected = set(page_filter) if page_filter else set(sources)
    if selected - set(sources):
        raise ValueError(f'Unknown selected pages: {sorted(selected - set(sources))}')
    locale_map = {l['locale']: l for l in locales}
    output = {}
    footer_cache = {}
    message_cache = {}
    runtime_cache = {}
    for rel, (route, source, parser) in sources.items():
        if rel not in selected:
            continue
        available = [l for l in locales if l['locale'] == 'en' or (l['locale'], rel) in translations]
        alternates = '\n'.join(f'<link rel="alternate" hreflang="{l["hreflang"]}" href="{ORIGIN}{language_path(l, route)}">' for l in available)
        alternates += f'\n<link rel="alternate" hreflang="x-default" href="{ORIGIN}{route}">'
        for locale in available:
            code = locale['locale']
            path = (locale['prefix'] + '/' if locale['prefix'] else '') + rel
            generated_runtime = {}
            localized_routes = {other_route: language_path(locale, other_route)
                                for other_rel, (other_route, _, _) in sources.items()
                                if (code, other_rel) in translations}
            footer = footer_markup() if FOOTER_RE.search(source) else ''
            if code != 'en':
                message_file = ROOT / f'localization/messages/{code}.json'
                if message_file.exists() and code not in message_cache:
                    message_cache[code] = json.loads(message_file.read_text())['messages']
                if footer:
                    if code not in footer_cache:
                        footer_cache[code] = translated_footer(footer, code, message_cache.get(code, {}))
                    footer = footer_cache[code]
                if message_file.exists():
                    paths = frozenset(p.lstrip('/') for p in parser.scripts)
                    cache_key = (code, paths)
                    if cache_key not in runtime_cache:
                        runtime_cache[cache_key] = runtime_assets(code, message_cache[code], paths=paths)
                    generated_runtime = runtime_cache[cache_key]
                    output.update(generated_runtime)
            render_key = page_key(cache, source, route, translations.get((code, rel)), locales,
                           available, footer, generated_runtime, localized_routes,identity=path) if cache else None
            if cache:
                render_key = fingerprint([render_key, include_translated])
            reused = cache.get('pages', path, render_key) if cache else None
            if reused is not None:
                output[path] = reused
                cache.stats['reused'] += 1
                continue
            result = source
            if code != 'en':
                entry = translations[(code, rel)]
                for key, (start, end, kind) in sorted(parser.spans.items(), key=lambda x: x[1][0], reverse=True):
                    text = encode_text(entry['units'][key]) if kind == 'json' else html.escape(entry['units'][key], quote=kind == 'attribute')
                    result = result[:start] + text + result[end:]
                result = re.sub(r'<html\b[^>]*>', f'<html lang="{locale["htmlLang"]}" dir="{locale["dir"]}">', result, count=1)
                localized_routes = {other_route: language_path(locale, other_route)
                                    for other_rel, (other_route, _, _) in sources.items()
                                    if (code, other_rel) in translations}
                if FOOTER_RE.search(source):
                    if code not in footer_cache:
                        if code not in message_cache:
                            message_cache[code] = json.loads((ROOT / f'localization/messages/{code}.json').read_text())['messages']
                        shared_messages = message_cache[code]
                        footer_cache[code]=translated_footer(footer_markup(),code,shared_messages)
                    result=replace_footer(result,footer_cache[code])
                result = URLRenderer(result, route, language_path(locale, route), localized_routes, code).render()
                message_file = ROOT / f'localization/messages/{code}.json'
                if message_file.exists():
                    if code not in message_cache:
                        message_cache[code] = json.loads(message_file.read_text())['messages']
                    paths = frozenset(p.lstrip('/') for p in parser.scripts)
                    cache_key = (code, paths)
                    if cache_key not in runtime_cache:
                        runtime_cache[cache_key] = runtime_assets(code, message_cache[code], paths=paths)
                    generated_runtime = runtime_cache[cache_key]
                    for asset_path, content in generated_runtime.items():
                        output[asset_path] = content
                        original = '/' + asset_path.split('/', 2)[2]
                        result = result.replace('src="' + original + '"', 'src="/' + asset_path + '"')
            if code == 'en' and FOOTER_RE.search(source):
                result=replace_footer(result,footer_markup())
            if code != 'en':
                result = re.sub(r'<meta\b[^>]*property=[\'"]og:locale(?::alternate)?[\'"][^>]*>\s*', '', result)
                social_locale = locale.get('ogLocale', code.replace('-', '_'))
                social_meta = f'<meta property="og:locale" content="{social_locale}">'
                social_meta += ''.join(f'\n<meta property="og:locale:alternate" content="{l.get("ogLocale", l["locale"].replace("-", "_"))}">' for l in available if l != locale)
                result = result.replace('</head>', social_meta + '\n</head>', 1)
            if include_translated:
                result = result.replace('</head>', '<meta name="robots" content="noindex, nofollow">\n</head>', 1)
            switcher = switcher_markup(locales, locale, {l['locale'] for l in available}, route)
            result = insert_switcher(result, switcher)
            result = result.replace('</head>', ('' if include_translated else alternates) + '\n<link rel="stylesheet" href="/css/site-languages.css">\n<script src="/js/site-languages.js" defer></script>\n</head>', 1)
            # Each translated page shares its language with its social preview.
            if code != 'en':
                result = result.replace('/images/social-previews/en/', f'/images/social-previews/{code}/')
            assert_business_unchanged(source, result, route)
            path = (locale['prefix'] + '/' if locale['prefix'] else '') + rel
            output[path] = result
            if cache:
                cache.put('pages', path, render_key, result)
                cache.stats['rendered'] += 1
    finish(output, locales, include_translated, cache, localize_search, generate_blog, validate_catalogs)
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
    urls = [ORIGIN + sources[rel][0] for rel in selected]
    urls += [ORIGIN + language_path(locale_map[code], sources[rel][0]) for (code, rel), entry in translations.items() if entry['status'] == 'published' and rel in selected]
    if include_translated:
        urls = []  # Preview is never an indexable publication.
    sitemap = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + '\n'.join('<url><loc>' + html.escape(url) + '</loc></url>' for url in sorted(set(urls))) + '\n</urlset>\n'
    (out / 'sitemap.xml').write_text(sitemap)
    manifest.write_text(json.dumps({'files': sorted(output), 'translatedPages': sum(rel in selected for code, rel in translations), 'previewOnly': include_translated}, indent=2) + '\n')
    print(f'Preview: {sum(path.endswith(".html") for path in output)} pages; {sum(rel in selected for code, rel in translations)} selected translations. Production untouched.')

if __name__ == '__main__':
    args = argparse.ArgumentParser()
    args.add_argument('--validate', action='store_true')
    args.add_argument('--include-translated', action='store_true', help='Preview complete unreviewed translations with noindex; never production')
    args.add_argument('--page', action='append', help='Build only this English source page; repeat for multiple pages')
    args.add_argument('--output', type=Path, default=ROOT / '.localization-build')
    options = args.parse_args()
    if options.validate:
        locales, sources, translations = load_inputs(options.include_translated)
        print(f'Valid: {len(locales)} locales, {len(sources)} source pages, {len(translations)} selected complete translations.')
    else:
        build(options.output, options.include_translated, options.page)
