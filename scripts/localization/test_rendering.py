import html
import json
import unittest
import subprocess
import tempfile
from pathlib import Path
from catalog import ROOT, Inventory, catalog
from rendering import URLRenderer, runtime_assets

class RenderingTests(unittest.TestCase):
    def test_entities_are_one_translation_unit(self):
        source='<p>Hello &amp; goodbye &#169; LaunchMe</p><img alt="Apps &amp; files">'
        parser=Inventory(source);parser.feed(source);parser.close()
        self.assertEqual(list(parser.units.values()), ['Hello & goodbye © LaunchMe', 'Apps & files'])
        for key,(start,end,_) in parser.spans.items():
            self.assertEqual(html.unescape(source[start:end]),parser.units[key])

    def test_comments_and_scripts_never_become_copy(self):
        parser=Inventory('<p>One<!-- note -->Two</p><script>"Secret"</script><style>a{color:red}</style><p>Three</p>')
        parser.feed(parser.source);parser.close()
        self.assertEqual(list(parser.units.values()),['One','Two','Three'])

    def test_asset_urls_remain_local_without_base(self):
        source='<link href="../css/style.css"><img src="../images/a.png" srcset="../images/a.png 1x, ../images/b.png 2x"><video poster="../images/p.png"></video>'
        rendered=URLRenderer(source,'/support/','/ru/support/',{}).render()
        self.assertIn('href="/css/style.css"',rendered)
        self.assertIn('src="/images/a.png"',rendered)
        self.assertIn('srcset="/images/a.png 1x, /images/b.png 2x"',rendered)
        self.assertIn('poster="/images/p.png"',rendered)
        self.assertNotIn('<base',rendered)

    def test_rewrites_tags_only_and_respects_external_protocols(self):
        source='''<script>const x = '<a href="/support/">x</a>';</script><a href="mailto:team@launchmeapp.com">mail</a><a href="launchme://complete">app</a><a href="https://example.com/support/">external</a><a href="/support/?x=1&amp;y=2#contact">help</a>'''
        result=URLRenderer(source,'/support/','/ru/support/',{'/support/':'/ru/support/'}).render()
        self.assertIn("const x = '<a href=\"/support/\">x</a>';",result)
        self.assertIn('href="/ru/support/?x=1&amp;y=2#contact"',result)
        for value in ('mailto:team@launchmeapp.com','launchme://complete','https://example.com/support/'):
            self.assertIn(value,result)

    def test_relative_fragment_targets_current_translation(self):
        source='<a href="#help">help</a><a href="?x=1">filter</a>'
        result=URLRenderer(source,'/support/','/ru/support/',{'/support/':'/ru/support/'}).render()
        self.assertIn('href="/ru/support/#help"',result)
        self.assertIn('href="/ru/support/?x=1"',result)

    def test_runtime_coverage_and_integrity_for_all_locales(self):
        locales=json.loads((ROOT/'localization/locales.json').read_text())['locales']
        for locale in locales:
            code=locale['locale']
            if code=='en':continue
            with self.subTest(locale=code):
                messages=json.loads((ROOT/f'localization/messages/{code}.json').read_text())['messages']
                scripts=runtime_assets(code,messages)
                cookie=scripts[f'localized-assets/{code}/js/cookie-consent.js']
                for invariant in ("const KEY = 'launchme-cookie-consent'", "const VERSION = 1", "const GA_ID = 'G-0FCPNZRQH0'", 'if (loaded || preference?.analytics !== true) return;', 'data-consent-reject', 'data-consent-accept', 'clearAnalyticsCookies()', 'location.reload()'):
                    self.assertIn(invariant,cookie)
                self.assertIn(html.escape(messages['Accept analytics'],quote=False),cookie)
                self.assertIn(json.dumps(messages['Open menu'],ensure_ascii=False),scripts[f'localized-assets/{code}/js/header-menu.js'])

    def test_cookie_consent_behavior_original_and_all_locales(self):
        files = [str(ROOT / 'js/cookie-consent.js')]
        with tempfile.TemporaryDirectory() as directory:
            for file in sorted((ROOT/'localization/messages').glob('*.json')):
                messages=json.loads(file.read_text())
                generated=runtime_assets(messages['locale'],messages['messages'])
                target=Path(directory)/(messages['locale']+'.js')
                target.write_text(generated[f'localized-assets/{messages["locale"]}/js/cookie-consent.js'])
                files.append(str(target))
            result=subprocess.run(['node',str(ROOT/'scripts/localization/test-runtime.mjs'),*files],capture_output=True,text=True)
            self.assertEqual(result.returncode,0,result.stdout+result.stderr)

    def test_generated_music_and_slider_scripts_parse_for_all_locales(self):
        with tempfile.TemporaryDirectory() as directory:
            for file in sorted((ROOT/'localization/messages').glob('*.json')):
                data=json.loads(file.read_text())
                generated=runtime_assets(data['locale'],data['messages'],paths={'js/music.js','js/sections.js'})
                music=generated[f'localized-assets/{data["locale"]}/js/music.js']
                self.assertIn(json.dumps(data['messages']['Pause slideshow'],ensure_ascii=False),music)
                self.assertNotIn('`Go to widget style ${index + 1}`',music)
                self.assertIn('.replace("{number}", String(index + 1))',music)
                for path,source in generated.items():
                    target=Path(directory)/Path(path).name
                    target.write_text(source)
                    result=subprocess.run(['node','--check',str(target)],capture_output=True,text=True)
                    self.assertEqual(result.returncode,0,result.stderr)

    def test_no_fake_reviews_or_partial_page_resources(self):
        sources=catalog()['pages']
        for file in (ROOT/'localization').glob('*.json'):
            if file.stem not in {'de','es','pt-BR','tr','fr','pt-PT','ko','zh-Hans','ja','hi','ru','it','vi','id','uk','fil','pl'}:continue
            data=json.loads(file.read_text())
            page=data['pages']['support/index.html']
            self.assertIn(page['status'],('translated','published'))
            # A native linguistic review must never be claimed: false, or an explicit owner waiver string.
            review=page['linguisticReview']
            self.assertTrue(review is False or (isinstance(review,str) and review.startswith('owner-waived')),review)
            self.assertEqual(set(page['units']),set(sources['support/index.html']['units']))

if __name__=='__main__':unittest.main()
