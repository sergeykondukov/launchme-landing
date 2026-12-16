import json
import unittest
from pathlib import Path

from blog_catalog import articles, generate, validate_catalogs
from shared_footer import page_digest

TEMPLATE = '''<h1>Blog</h1><template id="blog-read-label">Read article</template>
<!-- BLOG_CARDS START --><!-- BLOG_CARDS END -->
<h2>Articles</h2><!-- BLOG_SIDEBAR START --><!-- BLOG_SIDEBAR END -->'''


def post(path, title='Article title', description='Article description', published='2026-12-11', noindex=False):
    schema = {'@type': 'Article', 'datePublished': published, 'dateModified': '2026-12-16', 'image': '/images/test.jpg'}
    return f'''<link rel="canonical" href="https://launchmeapp.com/{path}">
<meta name="description" content="{description}">{'<meta name="robots" content="noindex">' if noindex else ''}
<script type="application/ld+json">{json.dumps(schema)}</script><h1>{title}</h1>
<p class="blog-meta">Author <time datetime="2026-12-16">Updated December 16</time> · 9 min read</p>'''


class BlogCatalogTests(unittest.TestCase):
    def test_new_article_is_added_to_cards_and_sidebar_without_editing_template(self):
        files = {'blog/index.html': TEMPLATE, 'blog/old.html': post('blog/old.html')}
        generate(files, [''])
        old_hash = page_digest(files['blog/index.html'])
        files['blog/new.html'] = post('blog/new.html', title='New article', published='2026-12-17')
        generate(files, [''])
        validate_catalogs(files, [''])
        self.assertEqual(files['blog/index.html'].count('href="/blog/new.html"'), 2)
        self.assertLess(files['blog/index.html'].index('/blog/new.html'), files['blog/index.html'].index('/blog/old.html'))
        self.assertEqual(page_digest(files['blog/index.html']), old_hash)
        self.assertNotEqual(page_digest(files['blog/index.html'].replace('Read article', 'Open article')), old_hash)
        once = files['blog/index.html']
        generate(files, [''])
        self.assertEqual(files['blog/index.html'], once)

    def test_localized_metadata_and_links_come_from_localized_article(self):
        files = {'blog/index.html': TEMPLATE, 'blog/a.html': post('blog/a.html'),
                 'de/blog/index.html': TEMPLATE.replace('Read article', 'Artikel lesen'),
                 'de/blog/a.html': post('de/blog/a.html', title='Deutscher Titel', description='Deutsche Beschreibung'),
                 'blog/untranslated.html': post('blog/untranslated.html')}
        generate(files, ['', 'de/'])
        validate_catalogs(files, ['', 'de/'])
        de = files['de/blog/index.html']
        for value in ['Deutscher Titel', 'Deutsche Beschreibung', 'Artikel lesen', '/de/blog/a.html']: self.assertIn(value, de)
        self.assertNotIn('Article title', de)
        self.assertNotIn('untranslated.html', de)

    def test_draft_is_excluded_but_generated_preview_keeps_its_cards(self):
        files = {'blog/index.html': TEMPLATE, 'blog/a.html': post('blog/a.html'),
                 'blog/draft.html': post('blog/draft.html', noindex=True)}
        generate(files, [''])
        self.assertNotIn('/blog/draft.html', files['blog/index.html'])
        preview = {'blog/index.html': TEMPLATE, 'blog/a.html': post('blog/a.html', noindex=True)}
        generate(preview, [''], preview=True)
        validate_catalogs(preview, [''], preview=True)
        self.assertIn('/blog/a.html', preview['blog/index.html'])

    def test_update_headline_preserves_version_missing_from_visual_heading(self):
        source = post('blog/update.html', title='Hello Notch').replace(
            '"@type": "Article"', '"@type": "Article", "headline": "LaunchMe Update 2.0: Hello Notch"')
        files = {'blog/index.html': TEMPLATE, 'blog/update.html': source}
        generate(files, [''])
        self.assertIn('LaunchMe Update 2.0: Hello Notch', files['blog/index.html'])

    def test_missing_or_duplicate_card_fails_validation(self):
        files = {'blog/index.html': TEMPLATE, 'blog/a.html': post('blog/a.html')}
        generate(files, [''])
        files['blog/index.html'] = files['blog/index.html'].replace('href="/blog/a.html"', 'href="/blog/missing.html"', 1)
        with self.assertRaises(ValueError): validate_catalogs(files, [''])
        generate(files, [''])
        files['blog/index.html'] = files['blog/index.html'].replace('<!-- BLOG_CARDS END -->', '<a href="/blog/a.html">Duplicate</a><!-- BLOG_CARDS END -->')
        with self.assertRaises(ValueError): validate_catalogs(files, [''])

    def test_actual_english_catalog_contains_every_indexable_article(self):
        root = Path(__file__).resolve().parents[1]
        files = {p.relative_to(root).as_posix(): p.read_text() for p in (root / 'blog').glob('*.html')}
        self.assertGreaterEqual(len(articles(files)), 83)
        # CI runs tests before generators; a new article must not require a hand-edited index.
        generate(files, [''])
        validate_catalogs(files, [''])


if __name__ == '__main__': unittest.main()
