"""Accessible flag/language disclosure, inserted as the last item in footer Menu."""
import html
from html.parser import HTMLParser
from urllib.parse import quote

class FooterMenu(HTMLParser):
    def __init__(self, source):
        super().__init__(convert_charrefs=False)
        self.source=source;self.footer=False;self.menu=False;self.position=None
        self.lines=[0]
        for line in source.splitlines(keepends=True):self.lines.append(self.lines[-1]+len(line))
        self.feed(source)
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag=='footer':self.footer=True
        if self.footer and tag=='nav' and 'footer-col' in a.get('class','').split() and self.position is None:
            self.menu=True
    def handle_endtag(self,tag):
        if tag=='nav' and self.menu:
            line,col=self.getpos();self.position=self.lines[line-1]+col;self.menu=False
        if tag=='footer':self.footer=False


def markup(locales, current, available, route):
    def flag(locale):
        src=locale.get('flag')
        return f'<img class="site-language-flag" src="{quote(src, safe="/")}" width="20" height="20" alt="" aria-hidden="true">' if src else ''
    items=[]
    for locale in locales:
        name=html.escape(locale['nativeName'])
        content=flag(locale)+f'<span>{name}</span>'
        if locale['locale'] in available:
            path=('/'+locale['prefix'] if locale['prefix'] else '')+route
            active=' aria-current="page"' if locale['locale']==current['locale'] else ''
            items.append(f'<a href="{path}" lang="{locale["htmlLang"]}" data-site-language="{locale["locale"]}" aria-label="{name}"{active}>{content}</a>')
        else:
            label=html.escape(current.get('unavailableLabel','Not translated yet'))
            items.append(f'<span class="site-language-unavailable" aria-disabled="true" lang="{locale["htmlLang"]}">{content}<small lang="{current["htmlLang"]}">{label}</small></span>')
    label=html.escape(current.get('languageLabel','Language'))
    return f'''<details class="site-languages" data-language-picker>
        <summary aria-label="{label}: {html.escape(current['nativeName'])}">{flag(current)}<span>{html.escape(current['nativeName'])}</span><svg class="site-language-chevron" width="12" height="12" viewBox="0 0 12 12" aria-hidden="true"><path d="m3 4.5 3 3 3-3" fill="none" stroke="currentColor" stroke-width="1.5"/></svg></summary>
        <div class="site-language-list">{''.join(items)}</div>
    </details>'''


def insert(source, component):
    menu=FooterMenu(source)
    if menu.position is not None:return source[:menu.position]+component+'\n'+source[menu.position:]
    if '</footer>' in source:return source.replace('</footer>',component+'\n</footer>',1)
    return source.replace('</body>',component+'\n</body>',1)
