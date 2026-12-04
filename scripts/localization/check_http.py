#!/usr/bin/env python3
"""Check every generated review page and dependency against the local overlay."""
import argparse
import json
from urllib.request import Request, urlopen
from urllib.error import HTTPError
from urllib.parse import urljoin, urlsplit
from catalog import ROOT
from validate_output import Metadata

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--origin',default='http://127.0.0.1:3001')
    origin=parser.parse_args().origin
    if urlsplit(origin).hostname not in ('127.0.0.1','localhost','::1'):
        raise ValueError('This check targets local review servers only')
    manifest=json.loads((ROOT/'.localization-build/manifest.json').read_text())
    checked=set()
    def check(path):
        url=urljoin(origin+'/',path)
        if url in checked:return
        with urlopen(Request(url,method='HEAD'),timeout=10) as response:
            assert response.status==200,(url,response.status)
            assert 'noindex' in response.headers.get('X-Robots-Tag',''),url
        checked.add(url)
    for file in manifest['files']:
        if file.endswith('.html'):
            route='/' + (file[:-len('index.html')] if file.endswith('index.html') else file)
            check(route)
            m=Metadata((ROOT/'.localization-build'/file).read_text())
            for asset in m.assets:
                if not urlsplit(asset).scheme:check(urljoin(route,asset))
    for path in ('/.env','/.git/config','/localization/source.en.json','/de/missing-page/'):
        try:urlopen(origin+path,timeout=10)
        except HTTPError as error:
            assert error.code==404,(path,error.code)
        else:raise AssertionError(f'Private or missing path unexpectedly accessible: {path}')
    print(f'HTTP 200 and noindex verified for {len(checked)} local pages/dependencies; private and missing routes return 404.')
