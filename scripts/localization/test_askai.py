"""AskAi translation completeness, product facts, and app-query reuse."""
import json
import unittest
from collections import defaultdict
from catalog import ROOT, Inventory, page_digest
from build import placeholders

class AskAiTranslationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.source=(ROOT/'ask-ai/index.html').read_text()
        cls.parser=Inventory(cls.source,skip_footer=True)
        cls.parser.feed(cls.source);cls.parser.close()
        cls.locales=[l['locale'] for l in json.loads((ROOT/'localization/locales.json').read_text())['locales'] if l['locale']!='en']
        cls.queries=json.loads((ROOT/'docs/ask-ai-app-query-sources.json').read_text())['queries']

    def test_every_locale_is_complete_and_current(self):
        for code in self.locales:
            with self.subTest(locale=code):
                entry=json.loads((ROOT/f'localization/{code}.json').read_text())['pages']['ask-ai/index.html']
                self.assertEqual(entry['sourceHash'],page_digest(self.source))
                self.assertEqual(set(entry['units']),set(self.parser.units))
                seen=defaultdict(set)
                for key,source in self.parser.units.items():
                    target=entry['units'][key]
                    self.assertTrue(target.strip())
                    self.assertNotIn('\ufffd',target)
                    self.assertEqual(placeholders(source),placeholders(target))
                    seen[source.strip()].add(target.strip())
                self.assertTrue(all(len(values)==1 for values in seen.values()),'Visible FAQ and JSON-LD must use the same translations')

    def test_product_requirements_and_model_names_survive_translation(self):
        model_source='Choose ChatGPT through Apple Intelligence, Apple Cloud, Apple Cloud Pro or Apple On-Device. Cloud models require internet. Apple On-Device works offline and needs no setup. Each answer is labelled with the model used.'
        for code in self.locales:
            with self.subTest(locale=code):
                messages=json.loads((ROOT/f'localization/messages/{code}.json').read_text())['messages']
                for model in ('ChatGPT','Apple Intelligence','Apple Cloud','Apple Cloud Pro','Apple On-Device'):
                    self.assertIn(model,messages[model_source])
                self.assertIn('27',messages['AskAi requires macOS 27+ and Apple Intelligence.'])
                self.assertIn('Apple Intelligence',messages['AskAi requires macOS 27+ and Apple Intelligence.'])
                self.assertIn('18',messages['AskAi supports 18 languages. Instant answers understand different word orders and phrasings, and example questions and the list of available actions appear in your language.'])

    def test_app_query_translations_are_used_in_page_resources(self):
        self.assertEqual(len(self.queries),63)
        for code in self.locales:
            messages=json.loads((ROOT/f'localization/messages/{code}.json').read_text())['messages']
            units=json.loads((ROOT/f'localization/{code}.json').read_text())['pages']['ask-ai/index.html']['units']
            for source in self.queries:
                for key,value in self.parser.units.items():
                    if value.strip()==source:
                        self.assertEqual(units[key].strip(),messages[source],f'{code}: {source}')

if __name__=='__main__':unittest.main()
