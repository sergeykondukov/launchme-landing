"""Keep translated FAQ structured answers identical to the visible accordion copy."""
import html
import json
import re
from html.parser import HTMLParser
from catalog import Inventory

VOID={'area','base','br','col','embed','hr','img','input','link','meta','param','source','track','wbr'}

class Accordion(HTMLParser):
    def __init__(self, source):
        super().__init__(convert_charrefs=True)
        self.source=source;self.mode=None;self.depth=0;self.question='';self.start=0;self.panels=[]
        self.lines=[0]
        for line in source.splitlines(keepends=True):self.lines.append(self.lines[-1]+len(line))
        self.feed(source)
    def position_offset(self):
        line,col=self.getpos();return self.lines[line-1]+col
    def handle_starttag(self,tag,attrs):
        classes=dict(attrs).get('class','').split()
        if self.mode:
            if tag not in VOID:self.depth+=1
        elif 'accordion-trigger' in classes:
            self.mode='question';self.question='';self.depth=1
        elif 'accordion-panel' in classes:
            self.mode='panel';self.depth=1;self.start=self.position_offset()+len(self.get_starttag_text())
    def handle_endtag(self,tag):
        if not self.mode:return
        self.depth-=1
        if self.depth==0:
            if self.mode=='panel':self.panels.append((self.question.strip(),self.start,self.position_offset()))
            self.mode=None
    def handle_data(self,data):
        if self.mode=='question':self.question+=data

class PlainText(HTMLParser):
    def __init__(self,source):
        super().__init__(convert_charrefs=True);self.parts=[];self.feed(source)
    def handle_data(self,data):self.parts.append(data)
    def text(self):
        return re.sub(r'\s+([,.;:!?])',r'\1',re.sub(r'\s+',' ',' '.join(self.parts))).strip()


def derived_messages(source, messages, overrides=None):
    if 'accordion-trigger' not in source or 'application/ld+json' not in source:return {}
    overrides=overrides or {}
    inventory=Inventory(source);inventory.feed(source);inventory.close()
    translated={}
    for question,start,end in Accordion(source).panels:
        panel=source[start:end];changes=[];complete=True
        for key,(a,b,kind) in inventory.spans.items():
            if kind!='text' or a<start or b>end:continue
            text=inventory.units[key];override=overrides.get(key)
            value=override.get('translation') if override and override.get('source')==text.strip() else messages.get(text.strip())
            if value is None:complete=False;break
            prefix=text[:len(text)-len(text.lstrip())];suffix=text[len(text.rstrip()):]
            changes.append((a-start,b-start,html.escape(prefix+value+suffix)))
        if not complete or question not in messages:continue
        for a,b,value in sorted(changes,reverse=True):panel=panel[:a]+value+panel[b:]
        translated[question]=PlainText(panel).text()
    result={}
    def walk(value):
        if isinstance(value,list):
            for child in value:walk(child)
        elif isinstance(value,dict):
            if value.get('@type')=='Question' and value.get('name') in translated:
                answer=value.get('acceptedAnswer',{})
                if isinstance(answer,dict) and isinstance(answer.get('text'),str):result[answer['text']]=translated[value['name']]
            for child in value.values():walk(child)
    for match in re.finditer(r'''<script\b[^>]*type=["']application/ld\+json["'][^>]*>(.*?)</script>''',source,re.S|re.I):walk(json.loads(match.group(1)))
    return result
