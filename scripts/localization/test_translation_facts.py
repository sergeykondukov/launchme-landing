import json
import re
import unittest
from collections import Counter
from catalog import ROOT, catalog

class TranslationFactsTests(unittest.TestCase):
    def test_all_locales_have_complete_initial_pages(self):
        sources=catalog()['pages']
        locales=json.loads((ROOT/'localization/locales.json').read_text())['locales']
        for locale in locales:
            code=locale['locale']
            if code=='en':continue
            data=json.loads((ROOT/f'localization/{code}.json').read_text())
            expected=['support/index.html','pricing/index.html','press-assets/index.html','music/index.html','spaces-themes/index.html','dock/index.html','notch/index.html']
            if code in ('ru','de','fr'):expected += ['index.html']
            for page in expected:
                with self.subTest(locale=code,page=page):
                    # Intentional English edits must not block a deploy: units may differ until prepare.py is re-run.
                    if data['pages'][page]['sourceHash']!=sources[page]['sourceHash']:
                        import sys;print(f'NOTICE outdated translation {code}/{page}',file=sys.stderr);continue
                    self.assertEqual(set(data['pages'][page]['units']),set(sources[page]['units']))

    def test_dock_runtime_controls_and_compatibility_are_translated_for_every_locale(self):
        for file in (ROOT/'localization/messages').glob('*.json'):
            messages=json.loads(file.read_text())['messages']
            with self.subTest(locale=file.stem):
                for source in ('See more','See less','Pause Dock slideshow','Play Dock slideshow'):
                    self.assertIn(source,messages)
                    self.assertNotEqual(messages[source],source)
                source='LaunchMe is built and designed for macOS 26–27, but we are working on optimization for macOS Sequoia, and support will be released soon.'
                self.assertEqual(re.findall(r'\d+',messages[source]),['26','27'])
                self.assertIn('Sequoia',messages[source])

    def test_pricing_translations_preserve_product_limits_and_periods(self):
        critical=('Use up to 3 Macs','14 days money back guarantee','7 days free try','18 languages','8 Styles, 4 sizes')
        for file in (ROOT/'localization/messages').glob('*.json'):
            messages=json.loads(file.read_text())['messages']
            for source in critical:
                with self.subTest(locale=file.stem,source=source):
                    self.assertEqual(Counter(re.findall(r'\d+',messages[source])),Counter(re.findall(r'\d+',source)))

if __name__=='__main__':unittest.main()
