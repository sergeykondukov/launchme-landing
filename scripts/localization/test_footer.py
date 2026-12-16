import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from catalog import ROOT, Inventory, pages
from footer import translated_footer, footer_markup
from shared_footer import FOOTER_RE, page_digest, replace_footer

class SharedFooterTests(unittest.TestCase):
    def test_all_marketing_footers_use_the_single_source(self):
        expected=re.sub(r'\s+',' ',footer_markup()).strip()
        count=0
        for rel,route,source,parser in pages():
            match=FOOTER_RE.search(source)
            self.assertIsNotNone(match,rel)
            self.assertEqual(re.sub(r'\s+',' ',match[0]).strip(),expected,rel)
            count+=1
        self.assertGreater(count,80)

    def test_body_translation_hash_ignores_shared_component_changes(self):
        source='<main>Hello</main><footer class="site-footer">One</footer>'
        self.assertEqual(page_digest(source),page_digest(source.replace('One','Two')))
        self.assertNotEqual(page_digest(source),page_digest(source.replace('Hello','Changed')))

    def test_page_units_exclude_shared_footer(self):
        source='<main>Body</main><footer class="site-footer"><p>Footer copy</p></footer>'
        parser=Inventory(source,skip_footer=True);parser.feed(source);parser.close()
        self.assertEqual(list(parser.units.values()),['Body'])

    def test_component_translation_requires_every_shared_string(self):
        dmg_path = json.loads(subprocess.check_output(
            ['node', str(ROOT / 'scripts/shared-footer.mjs'), '--json'], text=True
        ))['dmgPath']
        with self.assertRaisesRegex(ValueError,'shared footer translation'):
            translated_footer(footer_markup(),'ru',{})
        for file in (ROOT/'localization/messages').glob('*.json'):
            data=json.loads(file.read_text())
            component=translated_footer(footer_markup(),data['locale'],data['messages'])
            self.assertIn('class="site-footer"',component)
            self.assertIn(f'href="{dmg_path}"',component)
            self.assertIn('data-cookie-settings',component)

    def test_generator_discovers_all_pages_without_mutating_source(self):
        result=subprocess.run(['node',str(ROOT/'scripts/build-footers.mjs'),'--check'],capture_output=True,text=True)
        self.assertEqual(result.returncode,0,result.stderr)
        # Noindex feature drafts also receive the shared footer, but are not in
        # the canonical localization inventory.
        checked=int(re.search(r'checked (\d+) file\(s\)',result.stdout).group(1))
        self.assertGreaterEqual(checked,sum(1 for _ in pages()))

    def test_help_generator_consumes_same_footer_without_changing_english(self):
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory)
            files=['help/direct/build.py','help/direct/index.html','help/direct/help-center.en.md','help/direct/legacy-aliases.json','scripts/shared_footer.py','scripts/shared-footer.mjs','scripts/site-config.mjs','partials/footer.html']
            for rel in files:
                destination=root/rel;destination.parent.mkdir(parents=True,exist_ok=True)
                shutil.copyfile(ROOT/rel,destination)
            result=subprocess.run([sys.executable,str(root/'help/direct/build.py')],capture_output=True,text=True)
            self.assertEqual(result.returncode,0,result.stderr)
            generated=list((root/'help/direct').rglob('*.html'))
            self.assertGreater(len(generated),50)
            for file in generated:
                rel=file.relative_to(root)
                self.assertEqual(file.read_bytes(),(ROOT/rel).read_bytes(),str(rel))

if __name__=='__main__':unittest.main()
