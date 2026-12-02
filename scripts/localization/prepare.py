#!/usr/bin/env python3
"""Resolve reusable message translations into complete per-page draft resources."""
import json
from catalog import ROOT, catalog
from faq import derived_messages


def prepare():
    source = catalog()['pages']
    config = json.loads((ROOT / 'localization/locales.json').read_text())['locales']
    report = {}
    for locale in config:
        code = locale['locale']
        if code == 'en':
            continue
        file = ROOT / f'localization/{code}.json'
        data = json.loads(file.read_text())
        dictionary = ROOT / f'localization/messages/{code}.json'
        dictionary_data = json.loads(dictionary.read_text()) if dictionary.exists() else {}
        messages = dictionary_data.get('messages', {})
        complete = 0
        missing_pages = {}
        for rel, page in source.items():
            resolved = {}
            missing = []
            overrides = dictionary_data.get('pageOverrides', {}).get(rel, {})
            page_messages = {**messages, **derived_messages((ROOT / rel).read_text(), messages, overrides)}
            for key, value in page['units'].items():
                text = value.strip()
                override = overrides.get(key)
                if override and override['source'] != text:
                    raise ValueError(f'Outdated contextual translation: {code}/{rel}/{key}')
                if text not in page_messages and override is None:
                    missing.append(text)
                    continue
                # Preserve spacing around inline elements and layout-sensitive text.
                prefix = value[:len(value) - len(value.lstrip())]
                suffix = value[len(value.rstrip()):]
                translated = override['translation'] if override else page_messages[text]
                resolved[key] = prefix + translated + suffix
            previous = data['pages'].get(rel)
            if previous and previous.get('status') in ('reviewed', 'published'):
                continue  # Never overwrite editorial approval.
            if missing:
                missing_pages[rel] = {'missingUnits': len(missing), 'totalUnits': len(page['units'])}
                continue
            complete += 1
            data['pages'][rel] = {
                'status': 'translated', 'sourceHash': page['sourceHash'], 'units': resolved,
                'linguisticReview': False, 'runtimeReview': False,
                'structuredDataReview': False, 'businessDataReview': False, 'layoutReview': False,
            }
        file.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n')
        report[code] = {'completeDraftPages': complete, 'missingPages': missing_pages}
    (ROOT / 'localization/coverage.json').write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n')
    print(f'Prepared {sum(r["completeDraftPages"] for r in report.values())} complete translated drafts. No review or publication implied.')

if __name__ == '__main__':
    prepare()
