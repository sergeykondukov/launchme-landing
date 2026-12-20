import copy
import json
import sys
import tempfile
import shutil
import os
import subprocess
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent / 'localization'))
import build
import validate_output
from build_cache import BuildCache, fingerprint
from build_incremental import choose_tasks, restore_generators, affected_pages
from build_pages import build_pages
from catalog import Inventory, page_digest
from unit_dependencies import signatures


class IncrementalTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        (self.root/'localization').mkdir()
        for rel in ('css/site-languages.css','js/site-languages.js'):
            path=self.root/rel;path.parent.mkdir(exist_ok=True);path.write_text('/* fixture */')
        self.locales = [dict(locale='en',prefix='',htmlLang='en',hreflang='en',nativeName='English',dir='ltr'),
                        dict(locale='ru',prefix='ru',htmlLang='ru',hreflang='ru',nativeName='Русский',dir='ltr')]
        (self.root/'localization/locales.json').write_text(json.dumps({'locales':self.locales}))
        self.data = {'locale':'ru','pages':{}}
        self.sources = {}
        self.add_page('about/index.html','/about/','About')
        self.add_page('support/index.html','/support/','Support', '<a href="/about/">About</a>')
        self.patches = [patch.object(build,'ROOT',self.root), patch.object(validate_output,'ROOT',self.root),
                        patch.object(build,'pages',lambda:iter((rel,*parts) for rel,parts in self.sources.items()))]
        for p in self.patches:p.start();self.addCleanup(p.stop)
        self.out=self.root/'out'

    def add_page(self,rel,route,title,extra=''):
        source=f'<html lang="en"><head><title>{title}</title><link rel="canonical" href="https://launchmeapp.com{route}"><meta name="description" content="{title}"></head><body><h1>{title}</h1>{extra}</body></html>'
        self.set_source(rel,route,source)

    def set_source(self,rel,route,source):
        parser=Inventory(source,skip_footer=True);parser.feed(source);parser.close()
        self.sources[rel]=(route,source,parser)
        self.data['pages'][rel]=dict(status='published',sourceHash=page_digest(source),units={k:'Перевод '+v for k,v in parser.units.items()},
                                   linguisticReview=True,runtimeReview=True,structuredDataReview=True,businessDataReview=True,layoutReview=True)
        self.write_data()

    def write_data(self):
        (self.root/'localization/ru.json').write_text(json.dumps(self.data))

    def run_build(self,force=False):
        cache=BuildCache(self.root,force=force)
        build.build(self.out,cache=cache)
        validate_output.validate(self.out,cache=cache)
        cache.save()
        pages={p.relative_to(self.out).as_posix():p.read_bytes() for p in self.out.rglob('*.html')}
        return cache,pages

    def test_warm_build_renders_and_revalidates_no_unchanged_pages(self):
        first,expected=self.run_build()
        self.assertEqual(first.stats['rendered'],4)
        with patch('cache_dependencies.referenced_routes',side_effect=AssertionError('unchanged HTML scanned again')):
            second,actual=self.run_build()
        self.assertEqual(actual,expected)
        self.assertEqual(second.stats,dict(rendered=0,reused=4,validated=0,validationReused=4))
        # A release payload is not an input to page rendering.
        (self.root/'updates').mkdir();(self.root/'updates/appcast.xml').write_text('new release')
        third,actual=self.run_build()
        self.assertEqual(actual,expected);self.assertEqual(third.stats['rendered'],0)

    def test_one_translation_only_rebuilds_one_page(self):
        self.run_build()
        entry=self.data['pages']['about/index.html']
        key=next(iter(entry['units']));entry['units'][key]='Новое название';self.write_data()
        cache,result=self.run_build()
        self.assertEqual(cache.stats['rendered'],1)
        self.assertEqual(cache.stats['validated'],1)
        _,full=self.run_build(force=True)
        self.assertEqual(result,full)

    def test_source_change_rebuilds_its_languages_not_unrelated_pages(self):
        self.run_build()
        self.add_page('about/index.html','/about/','Changed')
        cache,result=self.run_build()
        self.assertEqual(cache.stats['rendered'],2)
        _,full=self.run_build(force=True);self.assertEqual(result,full)

    def test_publication_change_updates_linking_pages_and_hreflang(self):
        self.run_build()
        self.data['pages']['about/index.html']['status']='draft';self.write_data()
        cache,result=self.run_build()
        self.assertEqual(cache.stats['rendered'],2)  # English alternate and Russian incoming link.
        self.assertNotIn('ru/about/index.html',result)
        self.assertIn(b'href="/about/"',result['ru/support/index.html'])
        _,full=self.run_build(force=True);self.assertEqual(result,full)

    def test_deleted_page_is_removed_and_global_sitemap_stays_valid(self):
        self.run_build()
        del self.sources['about/index.html'];del self.data['pages']['about/index.html'];self.write_data()
        _,result=self.run_build()
        self.assertNotIn('about/index.html',result)
        self.assertNotIn('ru/about/index.html',result)
        self.assertNotIn('/about/',(self.out/'sitemap.xml').read_text())

    def test_asset_change_rechecks_only_referencing_pages(self):
        route,source,_=self.sources['about/index.html']
        self.set_source('about/index.html',route,source.replace('</head>','<link rel="stylesheet" href="/test.css"></head>'))
        (self.root/'test.css').write_text('a{}')
        self.run_build()
        (self.root/'test.css').write_text('b{}')
        cache,_=self.run_build()
        self.assertEqual(cache.stats['rendered'],0)
        self.assertEqual(cache.stats['validated'],2)
        (self.root/'test.css').unlink()
        with self.assertRaisesRegex(ValueError,'Missing dependency'):self.run_build()

    def test_footer_change_invalidates_all_consuming_pages(self):
        for rel,(route,source,_) in list(self.sources.items()):
            self.set_source(rel,route,source.replace('</body>','<footer class="site-footer">Footer</footer></body>'))
        with patch.object(build,'footer_markup',return_value='<footer class="site-footer">Footer</footer>'), \
             patch.object(build,'translated_footer',side_effect=lambda s,*_:s):
            self.run_build()
        with patch.object(build,'footer_markup',return_value='<footer class="site-footer">New footer</footer>'), \
             patch.object(build,'translated_footer',side_effect=lambda s,*_:s):
            cache,_=self.run_build()
        self.assertEqual(cache.stats['rendered'],4)

    def test_corrupt_blob_and_missing_state_rebuild_safely(self):
        cache,_=self.run_build()
        record=cache.records['pages']['about/index.html']
        (cache.directory/'blobs'/record['digest']).write_text('corrupt')
        repaired,_=self.run_build();self.assertEqual(repaired.stats['rendered'],1)
        (cache.directory/'state.json').write_text('{broken')
        cold,_=self.run_build();self.assertEqual(cold.stats['rendered'],4)

    def test_preview_and_production_never_share_page_results(self):
        self.run_build()
        cache=BuildCache(self.root)
        build.build(self.out,include_translated=True,cache=cache)
        self.assertEqual(cache.stats['rendered'],4)
        self.assertIn('noindex',(self.out/'about/index.html').read_text())

    def test_unused_messages_do_not_rebuild_pages_but_runtime_dependencies_do(self):
        route,source,_=self.sources['about/index.html']
        self.set_source('about/index.html',route,source.replace('</head>','<script src="/js/feature-page.js"></script></head>'))
        (self.root/'js/feature-page.js').write_text('/* source */')
        directory=self.root/'localization/messages';directory.mkdir()
        messages=directory/'ru.json'
        def write(value):messages.write_text(json.dumps({'messages':value}))
        def runtime(code,values,paths=None):
            return {'localized-assets/ru/js/feature-page.js':values['feature']} if 'js/feature-page.js' in paths else {}
        with patch.object(build,'runtime_assets',side_effect=runtime):
            write({'feature':'one'});self.run_build()
            write({'feature':'one','unused':'new changelog note'})
            unchanged,_=self.run_build();self.assertEqual(unchanged.stats['rendered'],0)
            write({'feature':'two','unused':'new changelog note'})
            changed,_=self.run_build();self.assertEqual(changed.stats['rendered'],1)

    def test_validator_cache_is_portable_between_checkouts(self):
        route,source,_=self.sources['about/index.html']
        self.set_source('about/index.html',route,source.replace('</head>','<link rel="stylesheet" href="/test.css"></head>'))
        (self.root/'test.css').write_text('old{}');self.run_build()
        moved=self.root/'copy'
        shutil.copytree(self.root,moved,ignore=shutil.ignore_patterns('copy'))
        (moved/'test.css').write_text('new{}')
        cache=BuildCache(moved)
        with patch.object(validate_output,'ROOT',moved):validate_output.validate(moved/'out',cache=cache)
        self.assertEqual(cache.stats['validated'],2)

    def test_engine_change_and_failed_review_cannot_reuse_success(self):
        self.run_build()
        self.data['pages']['about/index.html']['runtimeReview']=False;self.write_data()
        with self.assertRaisesRegex(ValueError,'runtimeReview'):self.run_build()
        self.data['pages']['about/index.html']['runtimeReview']=True;self.write_data()
        (self.root/'scripts').mkdir();(self.root/'scripts/data.mjs').write_text('// generator input')
        unchanged,_=self.run_build();self.assertEqual(unchanged.stats['rendered'],0)
        (self.root/'scripts/new.py').write_text('# changed engine')
        cache,_=self.run_build();self.assertEqual(cache.stats['rendered'],4)

    def test_new_article_updates_catalogs_without_rebuilding_unrelated_pages(self):
        regions='<template id="blog-read-label">Read article</template><!-- BLOG_CARDS START --><!-- BLOG_CARDS END --><!-- BLOG_SIDEBAR START --><!-- BLOG_SIDEBAR END -->'
        self.add_page('blog/index.html','/blog/','Blog',regions)
        extra='<script type="application/ld+json">{"@type":"Article","datePublished":"2026-12-11","dateModified":"2026-12-16","image":"/images/test.jpg"}</script><p class="blog-meta"><time datetime="2026-12-16">Updated</time> · 3 min read</p>'
        self.add_page('blog/one.html','/blog/one.html','One',extra)
        self.run_build()
        self.add_page('blog/two.html','/blog/two.html','Two',extra)
        cache,result=self.run_build()
        self.assertEqual(cache.stats['rendered'],2)
        self.assertEqual(cache.stats['validated'],4)
        self.assertEqual(result['ru/blog/index.html'].count(b'class="blog-card"'),2)
        _,full=self.run_build(force=True);self.assertEqual(result,full)

    def test_packaging_reuses_normalization_but_updates_assets_and_global_budget(self):
        site=self.root/'pack';(site/'images').mkdir(parents=True)
        (site/'index.html').write_text('<html><head></head><body><img src="/images/a.jpg"></body></html>')
        (site/'images/a.jpg').write_bytes(b'first')
        cache=BuildCache(site);build_pages(site,cache=cache);cache.save()
        before={p.relative_to(site/'.pages-build').as_posix():p.read_bytes() for p in (site/'.pages-build').rglob('*') if p.is_file()}
        cache=BuildCache(site);build_pages(site,cache=cache);cache.save()
        self.assertEqual(cache.stats['normalized'],0);self.assertEqual(cache.stats['normalizationReused'],1)
        after={p.relative_to(site/'.pages-build').as_posix():p.read_bytes() for p in (site/'.pages-build').rglob('*') if p.is_file()}
        self.assertEqual(before,after)
        (site/'images/a.jpg').write_bytes(b'changed image')
        cache=BuildCache(site);build_pages(site,cache=cache)
        self.assertEqual(cache.stats['normalized'],0)
        self.assertEqual((site/'.pages-build/images/a.jpg').read_bytes(),b'changed image')
        with self.assertRaisesRegex(ValueError,'size budget'):build_pages(site,cache=cache,max_bytes=1)

    def test_runtime_change_invalidates_packaging_reference_decisions(self):
        site=self.root/'pack';(site/'images').mkdir(parents=True);(site/'js').mkdir()
        (site/'index.html').write_text('<html><head></head><body><img src="/images/a.jpg" data-original-src="/images/original.jpg"></body></html>')
        for name in ('a.jpg','original.jpg'):(site/'images'/name).write_bytes(b'image')
        (site/'js/loader.js').write_text('// no original image loader')
        cache=BuildCache(site);build_pages(site,cache=cache);cache.save()
        self.assertFalse((site/'.pages-build/images/original.jpg').exists())
        (site/'js/loader.js').write_text('// originalSrc loader')
        cache=BuildCache(site);build_pages(site,cache=cache)
        self.assertEqual(cache.stats['normalized'],1)
        self.assertTrue((site/'.pages-build/images/original.jpg').exists())

    def test_generator_selection_and_deleted_source_restore(self):
        tasks=choose_tasks({'updates/appcast.xml','updates/app.dmg'})
        self.assertEqual(tasks,{'build:download-file','build:account','build:paddle'})
        self.assertIn('build:changelog',choose_tasks({'changelog/releases.md'}))
        self.assertNotIn('build:features',choose_tasks({'changelog/releases.md'}))
        self.assertEqual(choose_tasks({'localization/ru.json'}),tasks)
        self.assertIsNone(choose_tasks({'partials/footer.html'}))
        self.assertIsNone(choose_tasks({'scripts/localization/build.py'}))
        self.assertEqual(affected_pages({'changelog/releases.md'},choose_tasks({'changelog/releases.md'})),['changelog/index.html'])
        self.assertEqual(affected_pages({'blog/a.html'},choose_tasks({'blog/a.html'})),['blog/a.html','blog/index.html'])
        cache=BuildCache(self.root)
        digest=fingerprint(b'generated')
        cache.put_value('pipeline','inputs',cache.engine,{'about.html':'original'})
        cache.put_value('pipeline','outputs',cache.engine,{'about.html':digest})
        cache.put('generator-output','about.html',digest,'generated')
        _,changed,_=restore_generators(self.root,cache,{})
        self.assertIn('about.html',changed)
        self.assertFalse((self.root/'about.html').exists())

    def test_shared_normalizers_obey_the_selected_page_scope(self):
        module=(Path(__file__).resolve().parent/'build-targets.mjs').as_uri()
        script='import {shouldBuildPage} from '+json.dumps(module)+'; console.log(JSON.stringify([shouldBuildPage("blog/a.html"),shouldBuildPage("features/index.html")]));'
        environment=dict(os.environ,SITE_BUILD_PAGES='["blog/a.html"]')
        result=subprocess.check_output(['node','--input-type=module','-e',script],env=environment,text=True)
        self.assertEqual(json.loads(result),[True,False])
        environment.pop('SITE_BUILD_PAGES')
        result=subprocess.check_output(['node','--input-type=module','-e',script],env=environment,text=True)
        self.assertEqual(json.loads(result),[True,True])
        environment['SITE_BUILD_PAGES']='["../bad.html"]'
        result=subprocess.run(['node','--input-type=module','-e',script],env=environment,capture_output=True)
        self.assertNotEqual(result.returncode,0)

    def test_corpus_checks_follow_page_and_message_dependencies(self):
        self.add_page('changelog/index.html','/changelog/','Changelog')
        source={rel:{'sourceHash':page_digest(s),'units':p.units} for rel,(_,s,p) in self.sources.items()}
        (self.root/'localization/source.en.json').write_text(json.dumps({'pages':source}))
        directory=self.root/'localization/messages';directory.mkdir()
        messages=directory/'ru.json';messages.write_text(json.dumps({'messages':{}}))
        cache=BuildCache(self.root);inventory={'support/index.html':'source hash'}
        before=signatures(self.root,cache,inventory)
        entry=self.data['pages']['changelog/index.html'];entry['units'][next(iter(entry['units']))]='Новая запись';self.write_data()
        after=signatures(self.root,cache,inventory)
        for module in ('test_askai','test_breaks','test_features','test_translation_facts','test_rendering'):
            self.assertEqual(before[module],after[module],module)
        self.data['pages']['support/index.html']['linguisticReview']=False;self.write_data()
        review=signatures(self.root,cache,inventory)
        self.assertNotEqual(after['test_rendering'],review['test_rendering'])
        messages.write_text(json.dumps({'messages':{'Use up to 3 Macs':'Use two Macs'}}))
        facts=signatures(self.root,cache,inventory)
        self.assertNotEqual(review['test_translation_facts'],facts['test_translation_facts'])
        self.assertEqual(review['test_rendering'],facts['test_rendering'])


if __name__=='__main__':unittest.main()
