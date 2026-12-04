#!/usr/bin/env python3
"""Compact page-by-page translation for all locales at once.

  python3 scripts/localization/page_batch.py dump <page-prefix> [--max N]
      Prints untranslated strings (missing in ANY locale) once, numbered, and saves the
      number -> English map to .localization-work/<slug>.ids.json. English is shown once.
  python3 scripts/localization/page_batch.py merge <page-prefix> <translations.json>
      translations.json = {"de": {"1": "...", ...}, "fr": {...}, ...} — numbers only,
      no repeated English. Each value is validated (placeholders, empties) and merged
      into messages/<locale>.json; existing translations are never overwritten.
"""
import json
import re
import sys
from catalog import ROOT
from missing import missing

WORK = ROOT / '.localization-work'
TOKENS = re.compile(r'\{\{[^}]+\}\}|%(?:\d+\$)?[@dsf]')


def locales():
    return [l['locale'] for l in json.loads((ROOT / 'localization/locales.json').read_text())['locales'] if l['locale'] != 'en']


def slug(prefix):
    return re.sub(r'[^a-z0-9]+', '-', prefix.lower()).strip('-') or 'page'


def dump(prefix, limit=None):
    strings = []
    for code in locales():
        for text in missing(code, [prefix]):
            if text not in strings:
                strings.append(text)
    if limit:
        strings = strings[:limit]
    ids = {str(i + 1): text for i, text in enumerate(strings)}
    WORK.mkdir(exist_ok=True)
    (WORK / f'{slug(prefix)}.ids.json').write_text(json.dumps(ids, ensure_ascii=False, indent=1))
    for number, text in ids.items():
        print(f'{number}\t{text}')
    print(f'# {len(ids)} strings', file=sys.stderr)


def merge(prefix, file):
    ids = json.loads((WORK / f'{slug(prefix)}.ids.json').read_text())
    batch = json.loads(open(file, encoding='utf-8').read())
    for code, values in batch.items():
        path = ROOT / f'localization/messages/{code}.json'
        data = json.loads(path.read_text())
        added = 0
        for number, translation in values.items():
            source = ids[number]
            if not isinstance(translation, str) or not translation.strip() or '�' in translation:
                raise ValueError(f'{code}#{number}: empty or invalid translation')
            if sorted(TOKENS.findall(source)) != sorted(TOKENS.findall(translation)):
                raise ValueError(f'{code}#{number}: placeholder mismatch')
            if source not in data['messages']:
                data['messages'][source] = translation.strip()
                added += 1
        path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n')
        print(f'{code}: +{added}')


if __name__ == '__main__':
    command, prefix = sys.argv[1], sys.argv[2]
    if command == 'dump':
        dump(prefix, int(sys.argv[sys.argv.index('--max') + 1]) if '--max' in sys.argv else None)
    else:
        merge(prefix, sys.argv[3])
