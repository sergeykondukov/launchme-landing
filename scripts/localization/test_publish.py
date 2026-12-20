import re
import shutil
import unittest
import os
import json
from pathlib import Path
from xml.etree import ElementTree

import publish
from catalog import ROOT, ORIGIN

NS = {'s': 'http://www.sitemaps.org/schemas/sitemap/0.9'}


class PublishBuildTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        existing=os.environ.get('LOCALIZATION_TEST_BUILD')
        cls.existing=bool(existing)
        if existing:
            cls.out=Path(existing).resolve()
            manifest=json.loads((cls.out/'manifest.json').read_text())
            if manifest.get('previewOnly'):
                raise ValueError('Publication tests require the actual production build')
            return
        cls.out = ROOT / '.localization-publish-test'
        publish.run(cls.out)

    @classmethod
    def tearDownClass(cls):
        if not cls.existing:
            shutil.rmtree(cls.out, ignore_errors=True)

    def test_sitemap_index_lists_each_language_and_files_exist(self):
        index = ElementTree.parse(self.out / 'sitemaps/index.xml').getroot()
        locs = [e.text for e in index.findall('s:sitemap/s:loc', NS)]
        self.assertEqual(len(locs), 18)
        for loc in locs:
            self.assertTrue(loc.startswith(ORIGIN + '/sitemaps/sitemap-'))
            self.assertTrue((self.out / loc[len(ORIGIN) + 1:]).is_file(), loc)

    def test_sitemaps_contain_only_published_localized_pages(self):
        urls = []
        for file in (self.out / 'sitemaps').glob('sitemap-*.xml'):
            if file.name == 'sitemap-en.xml':
                continue
            urls += [e.text for e in ElementTree.parse(file).getroot().findall('s:url/s:loc', NS)]
        self.assertEqual(len(urls), len(set(urls)))
        self.assertGreater(len(urls), 1500)
        for url in urls:
            path = url[len(ORIGIN):]
            self.assertRegex(path, r'^/[a-z-]+/')           # always under a language prefix
            self.assertTrue((self.out / path.lstrip('/') / 'index.html').is_file() or (self.out / path.lstrip('/')).is_file(), url)
            self.assertNotRegex(path, r'/(privacy|terms|refunds|paddle|account)/')  # legal/checkout stay English-only

    def test_english_sitemap_covers_every_canonical_source(self):
        import build
        _, sources, _ = build.load_inputs()
        urls = {e.text for e in ElementTree.parse(self.out / 'sitemaps/sitemap-en.xml').getroot().findall('s:url/s:loc', NS)}
        self.assertEqual(urls, {ORIGIN + route for route, _, _ in sources.values()})
        self.assertIn(ORIGIN + '/blog/launchme-vs-alfred.html', urls)

    def test_localized_page_seo(self):
        page = (self.out / 'de/pricing/index.html').read_text()
        self.assertIn('<html lang="de"', page)
        self.assertIn(f'<link rel="canonical" href="{ORIGIN}/de/pricing/">', page)
        self.assertNotIn('noindex', page)
        self.assertEqual(len(re.findall(r'rel="alternate" hreflang=', page)), 19)  # English + 17 languages + x-default
        self.assertIn('hreflang="x-default"', page)

    def test_english_pages_get_alternates_and_legal_pages_do_not(self):
        pricing = (self.out / 'pricing/index.html').read_text()
        self.assertIn(f'hreflang="de" href="{ORIGIN}/de/pricing/"', pricing)
        legal = (self.out / 'privacy/index.html').read_text()
        self.assertNotIn('hreflang="de"', legal)

    def test_filipino_annotations_use_tl_across_all_pages(self):
        pages = list(self.out.rglob('*.html'))
        self.assertGreater(len(pages), 1500)
        for path in pages:
            page = path.read_text()
            self.assertNotIn('hreflang="fil"', page, str(path))
            self.assertNotIn('<html lang="fil"', page, str(path))
        page = (self.out / 'fil/pricing/index.html').read_text()
        self.assertIn('<html lang="tl"', page)
        self.assertIn(f'hreflang="tl" href="{ORIGIN}/fil/pricing/"', page)
        self.assertIn(f'<link rel="canonical" href="{ORIGIN}/fil/pricing/">', page)

    def test_protected_routes_are_not_localized(self):
        for locale in ('de', 'ja'):
            for route in ('paddle', 'account', 'privacy', 'terms', 'refunds'):
                self.assertFalse((self.out / locale / route).exists(), f'{locale}/{route}')

    def test_robots_references_localized_sitemap_index(self):
        robots = (ROOT / 'robots.txt').read_text()
        self.assertIn(f'Sitemap: {ORIGIN}/sitemaps/index.xml', robots)
        self.assertIn(f'Sitemap: {ORIGIN}/sitemap.xml', robots)

    def test_blog_catalogs_cover_all_articles_in_each_language(self):
        import json
        from blog_catalog import articles, validate_catalogs
        import build
        files = {p.relative_to(self.out).as_posix(): p.read_text() for p in self.out.rglob('*.html') if '/blog/' in '/' + p.relative_to(self.out).as_posix()}
        locales = json.loads((ROOT / 'localization/locales.json').read_text())['locales']
        prefixes = [l['prefix'] + '/' if l['prefix'] else '' for l in locales]
        validate_catalogs(files, prefixes)
        english_count = len(articles(files))
        self.assertGreaterEqual(english_count, 83)
        _, _, translations = build.load_inputs(False)
        for locale, prefix in zip(locales, prefixes):
            with self.subTest(prefix=prefix):
                expected = english_count if not prefix else sum(
                    code == locale['locale'] and rel.startswith('blog/') and rel != 'blog/index.html'
                    for code, rel in translations)
                self.assertEqual(len(articles(files, prefix)), expected)
                source = files[prefix + 'blog/index.html']
                self.assertEqual(source.count('class="blog-card"'), expected)
                self.assertIn('href="/' + prefix + 'blog/launchme-vs-alfred.html"', source)
                self.assertNotIn('comparison-drafts.html', source)


if __name__ == '__main__':
    unittest.main()
