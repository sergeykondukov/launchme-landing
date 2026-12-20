#!/usr/bin/env python3
"""Audit generated localized HTML without claiming HTTP or linguistic review."""
import argparse
import json
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, urljoin
from xml.etree import ElementTree
from catalog import ROOT, ORIGIN
from blog_catalog import validate_catalogs
from build_cache import fingerprint

class Metadata(HTMLParser):
    def __init__(self, source):
        super().__init__()
        self.lang=None; self.canonical=[]; self.description=[]; self.alternates={}; self.robots=[]
        self.title=''; self.in_title=False; self.assets=[]
        self.feed(source)
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag=='html':self.lang=a.get('lang')
        if tag=='title':self.in_title=True
        if tag=='link' and a.get('rel')=='canonical':self.canonical.append(a.get('href'))
        if tag=='link' and a.get('rel')=='alternate':self.alternates[a.get('hreflang')]=a.get('href')
        if tag=='meta' and a.get('name')=='description':self.description.append(a.get('content'))
        if tag=='meta' and a.get('name')=='robots':self.robots.append(a.get('content',''))
        if tag=='script' and a.get('src'):self.assets.append(a['src'])
        if tag=='link' and a.get('rel')=='stylesheet':self.assets.append(a.get('href',''))
    def handle_endtag(self,tag):
        if tag=='title':self.in_title=False
    def handle_data(self,value):
        if self.in_title:self.title+=value

def validate(out, cache=None):
    manifest=json.loads((out/'manifest.json').read_text())
    metadata={}
    page_hashes={}
    for rel in manifest['files']:
        file=out/rel
        if not file.is_file():raise ValueError(f'Missing generated output: {rel}')
        if not rel.endswith('.html'):continue
        digest=cache.file_hash(file) if cache else None
        previous=cache.get_value('metadata',rel,fingerprint([cache.engine,digest])) if cache else None
        # Recheck pages if a dependency changed or disappeared, even when their HTML did not.
        required={'lang','canonical','description','alternates','robots','title','assets'}
        if (isinstance(previous,dict) and isinstance(previous.get('data'),dict)
                and required<=previous['data'].keys() and isinstance(previous.get('assets'),dict)):
            assets={p:cache.file_hash((out if p.startswith('output/') else ROOT)/p.split('/',1)[1])
                    for p in previous['assets']}
            if assets==previous['assets']:
                m=Metadata.__new__(Metadata)
                m.__dict__.update(previous['data'])
                cache.stats['validationReused']+=1
            else:
                previous=None
        else:
            previous=None
        if previous is None:
            m=Metadata(file.read_text())
            if cache:cache.stats['validated']+=1
        if cache:page_hashes[rel]=digest
        route='/' + (str(Path(rel).parent)+'/' if rel.endswith('/index.html') else '' if rel=='index.html' else rel)
        if not m.lang or not m.title.strip() or len(m.description)!=1 or not m.description[0]:
            raise ValueError(f'Missing language/title/description: {rel}')
        if m.canonical!=[ORIGIN+route]:raise ValueError(f'Non-self canonical: {rel}')
        if 'fil' in m.alternates or (rel.startswith('fil/') and m.lang!='tl'):
            raise ValueError(f'Invalid Filipino language annotation: {rel}')
        if manifest.get('previewOnly') and not any('noindex' in r for r in m.robots):
            raise ValueError(f'Indexable draft: {rel}')
        if not manifest.get('previewOnly') and any('noindex' in r for r in m.robots):
            raise ValueError(f'Accidental noindex: {rel}')
        dependencies={}
        for asset in m.assets:
            parsed=urlsplit(asset)
            if parsed.scheme or parsed.netloc:continue
            if not asset.startswith('/') and m.lang != 'en':raise ValueError(f'Relative dependency: {rel}: {asset}')
            path=urlsplit(urljoin(ORIGIN+route,asset)).path.lstrip('/')
            if not (out/path).is_file() and not (ROOT/path).is_file():
                raise ValueError(f'Missing dependency: {rel}: {asset}')
            if cache:
                # Track both candidates: an output asset can disappear and fall back to the root.
                for name,candidate in (('output/'+path,out/path),('source/'+path,ROOT/path)):
                    dependencies[name]=cache.file_hash(candidate)
        metadata[ORIGIN+route]=m
        if cache and previous is None:
            fields={k:getattr(m,k) for k in ('lang','canonical','description','alternates','robots','title','assets')}
            cache.put_value('metadata',rel,fingerprint([cache.engine,digest]),{'data':fields,'assets':dependencies})
    for url,m in metadata.items():
        if manifest.get('previewOnly'):
            if m.alternates:raise ValueError('Preview drafts must not advertise hreflang')
            continue
        if m.alternates.get(m.lang)!=url or 'x-default' not in m.alternates:
            raise ValueError(f'Missing self hreflang or x-default: {url}')
        for lang,target in m.alternates.items():
            if target not in metadata or metadata[target].alternates!=m.alternates:
                raise ValueError(f'Nonreciprocal alternate: {url}: {lang}')
    tree=ElementTree.parse(out/'sitemap.xml')
    urls=[node.text for node in tree.iter('{http://www.sitemaps.org/schemas/sitemap/0.9}loc')]
    if len(urls)!=len(set(urls)):raise ValueError('Duplicate sitemap URLs')
    if manifest.get('previewOnly') and urls:raise ValueError('Draft preview included in sitemap')
    for url in urls:
        parsed=urlsplit(url)
        if not url.startswith(ORIGIN+'/') or parsed.query or parsed.fragment:
            raise ValueError(f'Invalid sitemap URL: {url}')
        rel=parsed.path.lstrip('/')
        if not rel or rel.endswith('/'):rel+='index.html'
        if not (out/rel).is_file() and not (ROOT/rel).is_file():raise ValueError(f'Sitemap target missing: {url}')
    blog_paths = [rel for rel in manifest['files'] if rel.endswith('.html') and '/blog/' in '/'+rel]
    prefixes = {rel[:-len('blog/index.html')] for rel in blog_paths if rel.endswith('blog/index.html')}
    for prefix in prefixes:
        paths=[p for p in blog_paths if p.startswith(prefix+'blog/')]
        key=fingerprint([cache.engine,manifest.get('previewOnly'),[(p,page_hashes[p]) for p in sorted(paths)]]) if cache else None
        if not cache or cache.get_value('blog-check',prefix,key) is not True:
            blog_files={p:(out/p).read_text() for p in paths}
            validate_catalogs(blog_files,[prefix],preview=manifest.get('previewOnly',False))
            if cache:cache.put_value('blog-check',prefix,key,True)
    print(f'Validated {len(metadata)} generated pages, assets, hreflang, sitemap and blog catalogs.')
    return len(metadata)

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path,default=ROOT/'.localization-build')
    validate(parser.parse_args().output)
