#!/usr/bin/env python3
"""Resolve reusable message translations into complete per-page draft resources."""
import json
from catalog import ROOT, catalog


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
        messages = json.loads(dictionary.read_text())['messages'] if dictionary.exists() else {}
        complete = 0
        missing_pages = {}
        for rel, page in source.items():
            resolved = {}
            missing = []
            for key, value in page['units'].items():
                text = value.strip()
                if text not in messages:
                    missing.append(text)
                    continue
                # Preserve spacing around inline elements and layout-sensitive text.
                prefix = value[:len(value) - len(value.lstrip())]
                suffix = value[len(value.rstrip()):]
                resolved[key] = prefix + messages[text] + suffix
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
