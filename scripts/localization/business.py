"""Regression signatures for protected commerce surfaces in generated copies."""
import json
from html.parser import HTMLParser
from urllib.parse import urlsplit, urljoin
from catalog import ORIGIN

class BusinessFacts(HTMLParser):
    def __init__(self, source, route):
        super().__init__()
        self.route=route;self.links=[];self.downloads=[];self.prices=[];self.price_depth=0;self.price=''
        self.script=False;self.jsonld=False;self.script_text='';self.inline_scripts=[];self.offers=[]
        self.feed(source)
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if self.price_depth:self.price_depth+=1
        if 'dock-plan__price' in a.get('class','').split():self.price_depth=1;self.price=''
        if tag=='a' and a.get('href'):
            url=urljoin(ORIGIN+self.route,a['href']);parsed=urlsplit(url)
            if 'download' in a:self.downloads.append((url,a['download']))
            if parsed.scheme=='launchme' or parsed.netloc in ('apps.apple.com','checkout.paddle.com','buy.paddle.com') or (parsed.netloc=='launchmeapp.com' and (parsed.path.startswith('/updates/') or parsed.path.rstrip('/') in ('/paddle','/account'))):
                self.links.append(url)
        if tag=='script' and not a.get('src'):
            self.script=True;self.jsonld=a.get('type')=='application/ld+json';self.script_text=''
    def handle_endtag(self,tag):
        if self.price_depth:
            self.price_depth-=1
            if not self.price_depth:self.prices.append(self.price.strip())
        if tag=='script' and self.script:
            if self.jsonld:self.collect_offers(json.loads(self.script_text))
            else:self.inline_scripts.append(self.script_text)
            self.script=False
    def handle_data(self,data):
        if self.price_depth:self.price+=data
        if self.script:self.script_text+=data
    def collect_offers(self,value):
        if isinstance(value,dict):
            if 'offers' in value:self.offers.append(value['offers'])
            for item in value.values():self.collect_offers(item)
        elif isinstance(value,list):
            for item in value:self.collect_offers(item)
    def signature(self):
        return {'links':sorted(self.links),'downloads':sorted(self.downloads),'prices':self.prices,'inlineScripts':self.inline_scripts,'offers':self.offers}


def assert_business_unchanged(source, localized, route):
    before=BusinessFacts(source,route).signature()
    after=BusinessFacts(localized,route).signature()
    for key in before:
        if before[key]!=after[key]:raise ValueError(f'Commerce regression ({key}): {route}')
