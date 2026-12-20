#!/usr/bin/env python3
"""Production localization build.

Generates the localized site from *published* translations and writes it either
  * into a separate overlay directory (default `.localization-publish/`, git-ignored) for local checks, or
  * into the site tree itself (`--into-site .`) — what CI does right before uploading the Pages artifact.

Nothing here is committed: English sources stay untouched in Git. The overlay contains
localized pages, shared-script copies, the English pages with hreflang + language switcher,
and per-language sitemaps (`/sitemaps/index.xml`, referenced from robots.txt).

A published page whose English source changed since translation is skipped with a warning
(English fallback, no hreflang, no sitemap entry) so an English edit never blocks a deploy.
"""
import argparse
import html
import json
import shutil
import sys
from pathlib import Path

import build
from catalog import ROOT, ORIGIN
from validate_output import validate

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from build_download import build_download


def sitemaps(out, locales, translations, sources):
    locale_map = {l['locale']: l for l in locales}
    # Inventory includes new English articles that the hand-maintained root
    # sitemap may not yet contain. Advertise every canonical source on deploy.
    by_locale = {'en': {ORIGIN + route for route, _, _ in sources.values()}}
    for (code, rel), entry in translations.items():
        if entry['status'] != 'published':
            continue
        route = sources[rel][0]
        by_locale.setdefault(code, set()).add(ORIGIN + build.language_path(locale_map[code], route))
    files = {}
    index = []
    for code in sorted(by_locale):
        name = f"sitemaps/sitemap-{locale_map[code]['prefix'] or 'en'}.xml"
        body = '\n'.join('<url><loc>' + html.escape(u) + '</loc></url>' for u in sorted(by_locale[code]))
        files[name] = ('<?xml version="1.0" encoding="UTF-8"?>\n'
                       '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + body + '\n</urlset>\n')
        index.append(ORIGIN + '/' + name)
    files['sitemaps/index.xml'] = ('<?xml version="1.0" encoding="UTF-8"?>\n'
                                   '<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                                   + '\n'.join('<sitemap><loc>' + html.escape(u) + '</loc></sitemap>' for u in index)
                                   + '\n</sitemapindex>\n')
    return files


def run(target, cache=None, inputs=None, download=True, keep_stage=False):
    if download:
        build_download(ROOT)  # Shared payload for standalone/local builds.
    build.SKIP_OUTDATED = True
    stage = ROOT / '.localization-stage'
    if stage.exists():
        shutil.rmtree(stage)
    inputs = inputs or build.load_inputs(False,cache=cache)
    build.build(stage,cache=cache,inputs=inputs)  # non-preview, no noindex, hreflang included
    locales, sources, translations = inputs
    for code, rel in build.OUTDATED:
        print(f'WARNING outdated translation skipped (English fallback): {code}/{rel}', file=sys.stderr)
    manifest = json.loads((stage / 'manifest.json').read_text())
    if manifest.get('previewOnly'):
        raise ValueError('Refusing to publish a preview build')
    validate(stage,cache=cache)  # common graph checks run even when page HTML is reused
    extra = sitemaps(stage, locales, translations, sources)
    for rel, text in extra.items():
        (stage / rel).parent.mkdir(parents=True, exist_ok=True)
        (stage / rel).write_text(text)
    target = target.resolve()
    if target != ROOT.resolve():
        if target.parent != ROOT.resolve() or not target.name.startswith('.localization-'):
            raise ValueError('Publish target must be the site root (CI) or a .localization-* folder in it')
        if target.exists():
            shutil.rmtree(target)
        target.mkdir(parents=True)
    copied = 0
    for rel in list(manifest['files']) + list(extra):
        source = stage / rel
        destination = target / rel
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, destination)
        copied += 1
    if not keep_stage:
        shutil.rmtree(stage)
    published = sum(1 for e in translations.values() if e['status'] == 'published')
    print(f'Published build: {published} localized pages, {copied} files written to {target}. '
          f'Sitemap index: {ORIGIN}/sitemaps/index.xml')
    return stage


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--into-site', type=Path, help='write into the site tree (CI, before uploading the Pages artifact)')
    parser.add_argument('--output', type=Path, default=ROOT / '.localization-publish')
    options = parser.parse_args()
    run(options.into_site if options.into_site else options.output)
