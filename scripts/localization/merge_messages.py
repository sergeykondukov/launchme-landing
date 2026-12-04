#!/usr/bin/env python3
"""Merge a filled {english: translation} batch into messages/<locale>.json.

Usage: python3 scripts/localization/merge_messages.py <locale> <batch.json> [--check] [--replace]
Rejects empty values, replacement characters, and changed {{name}}/printf tokens.
Existing translations are kept unless --replace is given.
"""
import json
import re
import sys
from catalog import ROOT, catalog

TOKENS = re.compile(r'\{\{[^}]+\}\}|%(?:\d+\$)?[@dsf]')


def merge(code, batch_file, replace=False, check=False):
    path = ROOT / f'localization/messages/{code}.json'
    data = json.loads(path.read_text())
    batch = json.loads(open(batch_file, encoding='utf-8').read())
    # Batches are hand-written; map keys whose no-break spaces became plain spaces back
    # to the exact extracted source text.
    exact = {}
    for page in catalog()['pages'].values():
        for value in page['units'].values():
            text = value.strip()
            exact.setdefault(text.replace('\xa0', ' '), text)
    added = 0
    for source, translation in batch.items():
        source = source if '\xa0' in source else exact.get(source, source)
        if not isinstance(translation, str) or not translation.strip():
            raise ValueError(f'{code}: empty translation for {source[:60]!r}')
        if '�' in translation:
            raise ValueError(f'{code}: replacement character in {source[:60]!r}')
        if sorted(TOKENS.findall(source)) != sorted(TOKENS.findall(translation)):
            raise ValueError(f'{code}: placeholder mismatch in {source[:60]!r}')
        if source not in exact.values():
            raise ValueError(f'{code}: not an extracted source string: {source[:60]!r}')
        if source in data['messages'] and not replace:
            continue
        data['messages'][source] = translation.strip()
        added += 1
    if check:
        print(f'{code}: {batch_file} OK ({len(batch)} entries, {added} new)')
        return
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n')
    print(f'{code}: merged {added} messages')


if __name__ == '__main__':
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    merge(args[0], args[1], '--replace' in sys.argv, '--check' in sys.argv)
