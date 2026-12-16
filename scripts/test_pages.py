import tempfile
import unittest
from pathlib import Path

from build_pages import build_pages


class PublicArtifactTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)

    def write(self, name, value=b'image'):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(value.encode() if isinstance(value, str) else value)
        return path

    def test_public_assets_survive_and_sources_are_not_modified(self):
        page = self.write('index.html', '<img src="/images/active.webp" data-original-src="/images/source.png"><video><source data-src="/images/movie.mp4"></video>')
        self.write('images/active.webp')
        self.write('images/movie.mp4')
        original = self.write('images/source.png')
        self.write('images/unused.png')
        self.write('localization/de.json', '{}')
        self.write('docs/internal.json', '{}')
        self.write('updates/LaunchMe.dmg', b'signed payload')
        before = page.read_bytes()
        build_pages(self.root)
        out = self.root / '.pages-build'
        self.assertTrue((out / 'images/active.webp').is_file())
        self.assertTrue((out / 'images/movie.mp4').is_file())
        self.assertFalse((out / 'images/unused.png').exists())
        self.assertFalse((out / 'images/source.png').exists())
        self.assertFalse((out / 'localization').exists())
        self.assertFalse((out / 'docs').exists())
        self.assertEqual((out / 'updates/LaunchMe.dmg').read_bytes(), b'signed payload')
        self.assertEqual(page.read_bytes(), before)
        self.assertTrue(original.is_file())

    def test_dynamic_media_directories_and_runtime_originals_are_preserved(self):
        self.write('index.html', '<img src="/images/active.webp" data-original-src="/images/source.png">')
        self.write('js/app.js', "const base='/images/dynamic/'; const value=image.dataset.originalSrc;")
        for path in ['images/active.webp', 'images/source.png', 'images/dynamic/frame-1.png', 'images/dynamic/frame-2.png']:
            self.write(path)
        build_pages(self.root)
        out = self.root / '.pages-build'
        self.assertTrue((out / 'images/dynamic/frame-2.png').is_file())
        self.assertTrue((out / 'images/source.png').is_file())
        self.assertIn('data-original-src', (out / 'index.html').read_text())

    def test_preview_normalization_and_relative_svg_dependencies(self):
        self.write('index.html', '<html><head><meta property="og:image" content="/images/social-previews/en/old.jpg"></head><body><img src="/images/icon.svg"></body></html>')
        self.write('images/social-previews/en/old.jpg')
        self.write('images/website-preview.jpg')
        self.write('images/icon.svg', '<svg><image href="texture.png"/></svg>')
        self.write('images/texture.png')
        build_pages(self.root)
        out = self.root / '.pages-build'
        self.assertFalse((out / 'images/social-previews/en/old.jpg').exists())
        self.assertTrue((out / 'images/website-preview.jpg').is_file())
        self.assertTrue((out / 'images/texture.png').is_file())
        self.assertIn('website-preview.jpg', (out / 'index.html').read_text())

    def test_size_guard_preserves_prior_output_and_rejects_unsafe_destination(self):
        self.write('index.html', 'A page')
        marker = self.write('.pages-build/previous.html', 'previous artifact')
        with self.assertRaises(ValueError): build_pages(self.root, max_bytes=1)
        self.assertTrue(marker.is_file())
        with self.assertRaises(ValueError): build_pages(self.root, output=self.root)

    def test_overlay_uses_final_pages_and_excludes_private_files(self):
        self.write('index.html', '<img src="/images/old.png">')
        self.write('images/old.png')
        self.write('images/new.png')
        script = self.write('js/app.js', b'// keep exact bytes\r\n')
        overlay = self.root / '.localization-publish'
        self.write('.localization-publish/index.html', '<img src="/images/new.png">')
        self.write('.localization-publish/.env', 'private')
        self.write('.localization-publish/localization/de.json', '{}')
        build_pages(self.root, overlay=overlay)
        out = self.root / '.pages-build'
        self.assertFalse((out / 'images/old.png').exists())
        self.assertTrue((out / 'images/new.png').is_file())
        self.assertFalse((out / '.env').exists())
        self.assertFalse((out / 'localization').exists())
        self.assertEqual((out / 'js/app.js').read_bytes(), script.read_bytes())


if __name__ == '__main__':
    unittest.main()
