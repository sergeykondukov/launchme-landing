import tempfile
import unittest
from pathlib import Path

from build_download import build_download


class StableDownloadTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        (self.root / 'updates').mkdir()
        (self.root / 'CNAME').write_text('launchmeapp.com\n')
        self.feed('4.00.0', b'first signed release')

    def feed(self, version, payload, url=None, length=None):
        source = self.root / 'updates' / f'LaunchMeDirect-{version}.dmg'
        source.write_bytes(payload)
        self.url = url or f'https://launchmeapp.com/updates/{source.name}'
        (self.root / 'updates/appcast.xml').write_text(
            f'<rss><channel><item><enclosure url="{self.url}" length="{len(payload) if length is None else length}"/></item></channel></rss>')
        return source

    def test_new_release_changes_only_the_alias_contents(self):
        page = self.root / 'index.html'
        page.write_text('<a href="/updates/LaunchMe.dmg">Download</a>')
        before = page.read_bytes()
        source = self.root / 'updates/LaunchMeDirect-4.00.0.dmg'
        feed_before = (self.root / 'updates/appcast.xml').read_bytes()
        alias = build_download(self.root)
        self.assertEqual(alias.read_bytes(), source.read_bytes())
        self.assertEqual((self.root / 'updates/appcast.xml').read_bytes(), feed_before)
        next_source = self.feed('4.01.0', b'next signed release')
        self.assertEqual(build_download(self.root), alias)
        self.assertEqual(alias.read_bytes(), next_source.read_bytes())
        self.assertEqual(source.read_bytes(), b'first signed release')
        self.assertEqual(page.read_bytes(), before)

    def test_invalid_length_preserves_last_working_alias(self):
        alias = build_download(self.root)
        before = alias.read_bytes()
        self.feed('4.01.0', b'broken release', length=99)
        with self.assertRaises(ValueError): build_download(self.root)
        self.assertEqual(alias.read_bytes(), before)
        self.assertEqual(list((self.root / 'updates').glob('.download-*')), [])

    def test_rejects_external_traversal_and_unversioned_feed_urls(self):
        for url in ('https://example.com/updates/LaunchMeDirect-4.00.0.dmg',
                    'https://launchmeapp.com/updates/../LaunchMeDirect-4.00.0.dmg',
                    'https://launchmeapp.com/updates/LaunchMe.dmg',
                    'https://launchmeapp.com/updates/LaunchMeDirect-4.00.0.dmg?x=1'):
            with self.subTest(url=url):
                self.feed('4.00.0', b'first signed release', url=url)
                with self.assertRaises(ValueError): build_download(self.root)

    def test_missing_latest_release_does_not_silently_choose_an_older_one(self):
        (self.root / 'updates/LaunchMeDirect-4.00.0.dmg').unlink()
        with self.assertRaises(ValueError): build_download(self.root)


if __name__ == '__main__':
    unittest.main()
