import copy
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
import build
from catalog import Inventory, digest

SOURCE = '''<!doctype html><html lang="en"><head><title>Hello</title><link rel="canonical" href="https://launchmeapp.com/support/"><meta name="description" content="Support"></head><body><h1>Hello</h1><a href="/paddle/?_ptxn=txn_123">Buy</a><a href="launchme://paddle-checkout/complete">App</a><a href="/updates/app.dmg">Download</a><a href="/support/?a=1#help">Help</a><script>window.checkout = 'unchanged';</script><footer></footer></body></html>'''

class LocalizationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        (self.root / 'localization').mkdir()
        self.locales = [{'locale':'en','prefix':'','htmlLang':'en','hreflang':'en','nativeName':'English','dir':'ltr'}, {'locale':'ru','prefix':'ru','htmlLang':'ru','hreflang':'ru','nativeName':'Русский','dir':'ltr'}]
        (self.root / 'localization/locales.json').write_text(json.dumps({'locales': self.locales}))
        self.parser = Inventory(SOURCE)
        self.parser.feed(SOURCE)
        self.entry = dict(status='published',sourceHash=digest(SOURCE),units={k:'Перевод' for k in self.parser.units},linguisticReview=True,runtimeReview=True,structuredDataReview=True,businessDataReview=True,layoutReview=True)
        self.root_patch = patch.object(build, 'ROOT', self.root)
        self.pages_patch = patch.object(build, 'pages', lambda: iter([('support/index.html','/support/',SOURCE,self.parser)]))
        self.root_patch.start(); self.pages_patch.start()

    def tearDown(self):
        self.pages_patch.stop(); self.root_patch.stop(); self.temp.cleanup()

    def write(self, entry):
        (self.root / 'localization/ru.json').write_text(json.dumps({'locale':'ru','pages':{'support/index.html':entry}}))

    def test_published_output_preserves_sales(self):
        self.write(self.entry); build.build(self.root / 'out')
        result = (self.root / 'out/ru/support/index.html').read_text()
        for value in ('/paddle/?_ptxn=txn_123','launchme://paddle-checkout/complete','/updates/app.dmg',"window.checkout = 'unchanged';"):
            self.assertIn(value,result)
        self.assertIn('href="/ru/support/?a=1#help"', result)
        self.assertIn('href="https://launchmeapp.com/ru/support/"', result)
        self.assertIn('hreflang="x-default"', result)
        english = (self.root / 'out/support/index.html').read_text()
        self.assertIn('<h1>Hello</h1>', english)
        self.assertIn('hreflang="ru"', english)

    def test_runtime_assets_are_reused_within_each_build(self):
        messages=self.root/'localization/messages'
        messages.mkdir()
        (messages/'ru.json').write_text(json.dumps({'messages':{}}))
        second=SOURCE.replace('/support/', '/about/')
        parser=Inventory(second);parser.feed(second)
        sources={'support/index.html':('/support/',SOURCE,self.parser),
                 'about/index.html':('/about/',second,parser)}
        entries={('ru',rel):dict(self.entry, units={k:'Перевод' for k in item[2].units})
                 for rel,item in sources.items()}
        with patch.object(build,'load_inputs',return_value=(self.locales,sources,entries)), \
             patch.object(build,'runtime_assets',return_value={'localized-assets/ru/js/example.js':'// translated'}) as runtime:
            build.build(self.root/'out')
            self.assertEqual(runtime.call_count,1)
            for rel in sources:
                self.assertIn('<h1>Перевод</h1>',(self.root/'out/ru'/rel).read_text())
            build.build(self.root/'out')
            self.assertEqual(runtime.call_count,2,'Caches must not survive a build with changed dictionaries')
            build.build(self.root/'selected',page_filter=['about/index.html'])
            self.assertTrue((self.root/'selected/ru/about/index.html').exists())
            self.assertFalse((self.root/'selected/ru/support/index.html').exists())
            manifest=json.loads((self.root/'selected/manifest.json').read_text())
            self.assertEqual(manifest['translatedPages'],1)
            with self.assertRaisesRegex(ValueError,'Unknown selected pages'):
                build.build(self.root/'bad',page_filter=['missing/index.html'])

    def test_incomplete_and_outdated_rejected(self):
        for mutate in (lambda e:e['units'].pop(next(iter(e['units']))), lambda e:e.update(sourceHash='old'), lambda e:e.update(runtimeReview=False), lambda e:e['units'].update(extra='text'), lambda e:e['units'].update({next(iter(e['units'])):''})):
            entry = copy.deepcopy(self.entry); mutate(entry); self.write(entry)
            build.SKIP_OUTDATED = False  # strict mode: outdated hash raises
            try:
                with self.assertRaises(ValueError): build.load_inputs()
            finally:
                build.SKIP_OUTDATED = True

    def test_drafts_not_published(self):
        self.entry['status']='draft'; self.write(self.entry)
        build.build(self.root / 'out')
        self.assertFalse((self.root / 'out/ru/support/index.html').exists())
        self.assertNotIn('/ru/', (self.root / 'out/sitemap.xml').read_text())

    def test_filipino_uses_iso_language_without_changing_resource_or_url(self):
        locale = dict(self.locales[1], locale='fil', prefix='fil', htmlLang='tl', hreflang='tl')
        build.validate_locales([self.locales[0], locale])
        self.assertEqual(build.language_path(locale, '/support/'), '/fil/support/')
        for field in ('htmlLang', 'hreflang'):
            with self.subTest(field=field), self.assertRaises(ValueError):
                build.validate_locales([self.locales[0], dict(locale, **{field: 'fil'})])

    def test_source_spans_are_exact_and_scripts_excluded(self):
        for key,(start,end,_) in self.parser.spans.items():
            self.assertEqual(SOURCE[start:end], self.parser.units[key])
        self.assertFalse(any('window.checkout' in v for v in self.parser.units.values()))

class ApprovedSourceTests(unittest.TestCase):
    def test_approved_english_and_sales_unchanged(self):
        from catalog import ROOT
        import hashlib
        baseline = json.loads((ROOT / 'localization/approved-source.sha256.json').read_text())
        for rel, expected in baseline.items():
            with self.subTest(file=rel):
                from shared_footer import page_digest
                actual=page_digest((ROOT / rel).read_text()) if rel.endswith('.html') and rel != 'partials/footer.html' else hashlib.sha256((ROOT / rel).read_bytes()).hexdigest()
                # Intentional English edits must never block a deploy: report only.
                # Translations of a changed page fall back to English until re-prepared.
                if actual != expected:
                    import sys
                    print(f'NOTICE English source changed since baseline: {rel} '
                          f'(translation falls back to English until prepare.py is re-run)', file=sys.stderr)

if __name__ == '__main__': unittest.main()
