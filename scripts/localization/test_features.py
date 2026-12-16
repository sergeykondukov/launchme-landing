import json
import subprocess
import tempfile
import unittest
from pathlib import Path
from catalog import ROOT
from features import localize_search
from rendering import runtime_assets


class FeatureLocalizationTests(unittest.TestCase):
    def test_search_uses_localized_page_and_preserves_english_aliases(self):
        output = {
            'ru/features/index.html': '<article data-feature data-search="revenue"><h3>Виджет</h3><a class="features-card__link" href="/ru/features/paddle-widget/">Подробнее</a></article>',
            'ru/features/paddle-widget/index.html': '<main><p>Выручка и подписки</p><section class="feature-explore"><p>Чужие метрики</p></section></main>',
        }
        localize_search(output)
        card = output['ru/features/index.html']
        self.assertIn('data-search="revenue Виджет Подробнее Выручка и подписки"', card)
        self.assertNotIn('Чужие метрики', card)

    def test_runtime_search_and_preview_controls_for_every_locale(self):
        with tempfile.TemporaryDirectory() as directory:
            for file in (ROOT / 'localization/messages').glob('*.json'):
                data = json.loads(file.read_text())
                generated = runtime_assets(data['locale'], data['messages'], paths={'js/features.js', 'js/feature-page.js'})
                search = generated[f'localized-assets/{data["locale"]}/js/features.js']
                self.assertIn('.replace("{number}", String(found.length))', search)
                self.assertNotIn('`Found ${found.length}', search)
                for name in ('features.js', 'feature-page.js'):
                    target = Path(directory) / name
                    target.write_text(generated[f'localized-assets/{data["locale"]}/js/{name}'])
                    result = subprocess.run(['node', '--check', str(target)], capture_output=True, text=True)
                    self.assertEqual(result.returncode, 0, result.stderr)

    def test_six_pages_complete_in_every_locale(self):
        source = json.loads((ROOT / 'localization/source.en.json').read_text())['pages']
        # The six original feature pages are the published baseline. New feature
        # drafts (e.g. Breaks) have their own translation lifecycle.
        pages = ['features/index.html'] + [f'features/{slug}-widget/index.html'
                  for slug in ('paddle', 'stripe', 'polar', 'revenuecat', 'dodo-payments')]
        self.assertEqual(len(pages), 6)
        for file in (ROOT / 'localization/messages').glob('*.json'):
            code = file.stem
            entries = json.loads((ROOT / f'localization/{code}.json').read_text())['pages']
            for rel in pages:
                self.assertIn(rel, entries, f'{code}: {rel}')
                self.assertEqual(entries[rel]['sourceHash'], source[rel]['sourceHash'])
                self.assertEqual(set(entries[rel]['units']), set(source[rel]['units']))
