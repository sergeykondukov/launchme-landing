"""Keep the icon workflow and AI catalogue complete across supported languages."""
import json
import unittest
from catalog import ROOT


class ChatGPTPluginLocalizationTests(unittest.TestCase):
    def test_plugin_and_ai_card_are_complete_and_current(self):
        sources = json.loads((ROOT / 'localization/source.en.json').read_text())['pages']
        locales = json.loads((ROOT / 'localization/locales.json').read_text())['locales']
        plugin = 'features/chatgpt-plugin/index.html'
        catalogue = 'features/index.html'
        card_sources = {'AI', 'MCP Plugin', 'Connect ChatGPT', 'Customize LaunchMe',
                        'Learn more about ChatGPT Plugin'}
        for locale in locales:
            code = locale['locale']
            if code == 'en':
                continue
            pages = json.loads((ROOT / f'localization/{code}.json').read_text())['pages']
            with self.subTest(locale=code):
                for rel in (plugin, catalogue):
                    entry = pages[rel]
                    self.assertEqual(entry['sourceHash'], sources[rel]['sourceHash'])
                    self.assertEqual(set(entry['units']), set(sources[rel]['units']))
                    self.assertTrue(all(v.strip() for v in entry['units'].values()))
                for key, source in sources[plugin]['units'].items():
                    translated = pages[plugin]['units'][key]
                    self.assertNotIn('\u2014', translated)
                    self.assertNotIn('LaunchMe Direct', translated)
                    self.assertEqual(source.count('@LaunchMe'), translated.count('@LaunchMe'))
                    if 'Connect ChatGPT' in source and not source.startswith('Connect ChatGPT to LaunchMe'):
                        self.assertIn('Connect ChatGPT', translated)
                    if 'Reset icon' in source:
                        self.assertIn('Reset icon', translated)
                card_units = {k for k, v in sources[catalogue]['units'].items()
                              if v.strip() in card_sources}
                self.assertGreaterEqual(len(card_units), 5)
                for key in card_units:
                    self.assertTrue(pages[catalogue]['units'][key].strip())
                self.assertIsNot(pages[plugin]['linguisticReview'], True)
