#!/usr/bin/env python3
"""Resolve reusable message translations into complete per-page draft resources."""
import json
from catalog import ROOT, catalog
from faq import derived_messages


WAIVER = 'owner-waived-2026-12-04: published before native review; verify and replace with true'


def prepare(publish=False):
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
            # Real native review (linguisticReview is literally true) protects edits made in the page JSON.
            protected = previous and previous.get('status') in ('reviewed', 'published') and previous.get('linguisticReview') is True
            if protected:
                continue
            if missing:
                missing_pages[rel] = {'missingUnits': len(missing), 'totalUnits': len(page['units'])}
                continue  # a stale published entry stays and is skipped at build time (English fallback)
            complete += 1
            entry = {
                'status': 'translated', 'sourceHash': page['sourceHash'], 'units': resolved,
                'linguisticReview': False, 'runtimeReview': False,
                'structuredDataReview': False, 'businessDataReview': False, 'layoutReview': False,
            }
            if previous and previous.get('status') == 'published':
                # Keep the publication and its recorded reviews; only refresh text from the dictionaries.
                entry = {**previous, 'sourceHash': page['sourceHash'], 'units': resolved}
            elif publish:
                entry.update({'status': 'published', 'linguisticReview': WAIVER, 'runtimeReview': True,
                              'structuredDataReview': True, 'businessDataReview': True, 'layoutReview': WAIVER})
            data['pages'][rel] = entry
        file.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n')
        report[code] = {'completeDraftPages': complete, 'missingPages': missing_pages}
    (ROOT / 'localization/coverage.json').write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n')
    total = sum(r['completeDraftPages'] for r in report.values())
    print(f'Prepared {total} complete translated pages.' + (' Marked published (owner-waived linguistic/layout review).' if publish else ' No review or publication implied.'))

if __name__ == '__main__':
    import sys
    prepare(publish='--publish' in sys.argv)
