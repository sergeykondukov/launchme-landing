import json
import unittest
from catalog import ROOT
from switcher import markup, insert, FooterMenu

class SwitcherTests(unittest.TestCase):
    def setUp(self):self.locales=json.loads((ROOT/'localization/locales.json').read_text())['locales']
    def test_last_item_in_menu_and_single_picker(self):
        source=(ROOT/'partials/footer.html').read_text()
        component=markup(self.locales,self.locales[0],{'en','de'},'/pricing/')
        result=insert(source,component)
        pos=result.index('<details')
        self.assertGreater(pos,result.index('>Blog</a>'))
        self.assertLess(pos,result.index('aria-label="Navigation"'))
        self.assertEqual(result.count('data-language-picker'),1)
        self.assertIn('</details>\n</nav>',result)
    def test_missing_translation_has_no_broken_link(self):
        result=markup(self.locales,self.locales[0],{'en','de'},'/pricing/')
        self.assertIn('href="/de/pricing/"',result)
        self.assertNotIn('href="/ru/pricing/"',result)
        self.assertEqual(result.count('aria-disabled="true"'),16)
        self.assertIn('aria-current="page"',result)
        self.assertIn('aria-label="Deutsch"',result)
    def test_flags_exist_and_are_decorative(self):
        for locale in self.locales:self.assertTrue((ROOT/locale['flag'].lstrip('/')).is_file())
        result=markup(self.locales,self.locales[0],{'en'},'/')
        self.assertEqual(result.count('class="site-language-flag"'),19)
        self.assertEqual(result.count('alt="" aria-hidden="true"'),19)
    def test_footerless_page_uses_safe_fallback(self):
        result=insert('<body><main>Help</main></body>','<details>Languages</details>')
        self.assertIn('</details>\n</body>',result)

if __name__=='__main__':unittest.main()
