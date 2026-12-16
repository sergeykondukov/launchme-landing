import json
import re
import unittest
from collections import Counter
from catalog import ROOT


class BreaksLocalizationTests(unittest.TestCase):
    def test_breaks_complete_with_current_source_and_numeric_settings(self):
        rel = 'features/breaks/index.html'
        source = json.loads((ROOT / 'localization/source.en.json').read_text())['pages'][rel]
        locales = json.loads((ROOT / 'localization/locales.json').read_text())['locales']
        for locale in locales:
            if locale['locale'] == 'en':
                continue
            code = locale['locale']
            entry = json.loads((ROOT / f'localization/{code}.json').read_text())['pages'][rel]
            with self.subTest(locale=code):
                self.assertEqual(entry['sourceHash'], source['sourceHash'])
                self.assertEqual(set(entry['units']), set(source['units']))
                for key, text in source['units'].items():
                    translated = entry['units'][key]
                    self.assertTrue(translated.strip())
                    self.assertNotIn(chr(0x2014), translated, (code, key))
                    if any(phrase in text for phrase in ('5–120 minutes', '5–120 seconds', 'regularity contributes 70%', '18 interface languages')):
                        required = Counter(re.findall(r'\d+', text))
                        actual = Counter(re.findall(r'\d+', translated))
                        self.assertFalse(required - actual, (code, key, translated))
                self.assertNotIn('400', ' '.join(entry['units'].values()))

    def test_owner_confirmed_russian_feature_terminology(self):
        messages = json.loads((ROOT / 'localization/messages/ru.json').read_text())['messages']
        for source, translated in {
            'Features': 'Функции', 'All features': 'Все функции',
            'Search features': 'Поиск функций', 'PRO Feature': 'PRO-функция',
            'Feature details': 'Подробнее о функции',
        }.items():
            self.assertEqual(messages[source], translated)
