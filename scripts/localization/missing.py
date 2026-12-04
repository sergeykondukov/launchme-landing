#!/usr/bin/env python3
"""List unique source strings that still lack a translation for a locale.

Usage: python3 scripts/localization/missing.py <locale> <page-prefix> [...] > batch.json
Writes a JSON object {english: ""} in source order. Fill the values and merge it with
merge_messages.py. Read-only: no localization resource is modified.
"""
import json
import sys
from catalog import ROOT, catalog
from faq import derived_messages


def missing(code, prefixes):
    pages = catalog()['pages']
    data = json.loads((ROOT / f'localization/messages/{code}.json').read_text())
    messages = data.get('messages', {})
    result = {}
    for rel, page in pages.items():
        if not any(rel.startswith(prefix) for prefix in prefixes):
            continue
        overrides = data.get('pageOverrides', {}).get(rel, {})
        known = {**messages, **derived_messages((ROOT / rel).read_text(), messages, overrides)}
        for key, value in page['units'].items():
            text = value.strip()
            if text and text not in known and key not in overrides:
                result.setdefault(text, '')
    return result


if __name__ == '__main__':
    print(json.dumps(missing(sys.argv[1], sys.argv[2:]), ensure_ascii=False, indent=1))
