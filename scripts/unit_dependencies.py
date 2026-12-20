"""Input signatures for existing localization tests, including their corpus checks.

Keep corpus dependencies here when adding a test that reads authoring resources.
Unknown test modules conservatively depend on the complete input inventory.
"""
import json
from pathlib import Path

from build_cache import fingerprint

RUNTIME_KEYS = (
    'Features found: {number}', 'Open menu', 'Close menu', 'Cookie preferences', 'Cookie settings',
    'A little about cookies',
    'We use optional analytics to understand how our website is used. You can accept or reject analytics cookies.',
    'Privacy Policy', 'Reject analytics', 'Accept analytics', 'See less', 'See more',
    'Pause Dock slideshow', 'Play Dock slideshow', 'Go to slide ', 'Play slideshow', 'Pause slideshow',
    'Go to widget style {number}', 'Pause preview', 'Pause screen recording', 'Play preview', 'Play screen recording',
)
RUNTIME_FILES = ('js/header-menu.js','js/cookie-consent.js','js/dock.js','js/sections.js',
                 'js/music.js','js/feature-page.js','js/features.js')
INITIAL = ('support/index.html','pricing/index.html','press-assets/index.html','music/index.html',
           'spaces-themes/index.html','dock/index.html','notch/index.html','index.html')
FEATURES = ('features/index.html',) + tuple('features/'+slug+'-widget/index.html' for slug in ('paddle','stripe','polar','revenuecat','dodo-payments'))
FACTS = ('Use up to 3 Macs','14 days money back guarantee','7 days free try','18 languages','8 Styles, 4 sizes',
         'See more','See less','Pause Dock slideshow','Play Dock slideshow',
         'LaunchMe is built and designed for macOS 26–27, but we are working on optimization for macOS Sequoia, and support will be released soon.')
MODELS = ('Choose ChatGPT through Apple Intelligence, Apple Cloud, Apple Cloud Pro or Apple On-Device. Cloud models require internet. Apple On-Device works offline and needs no setup. Each answer is labelled with the model used.',
          'AskAi requires macOS 27+ and Apple Intelligence.',
          'AskAi supports 18 languages. Instant answers understand different word orders and phrasings, and example questions and the list of available actions appear in your language.')


def signatures(root, cache, inventory):
    root=Path(root)
    def read(rel,default):
        path=root/rel
        return json.loads(path.read_text()) if path.exists() else default
    locales=read('localization/locales.json',{}).get('locales',[])
    english=read('localization/source.en.json',{}).get('pages',{})
    resources={l['locale']:read('localization/'+l['locale']+'.json',{}).get('pages',{}) for l in locales if l['locale']!='en'}
    messages={code:read('localization/messages/'+code+'.json',{}).get('messages',{}) for code in resources}
    def files(names):return {name:cache.file_hash(root/name) for name in names}
    def words(keys,codes=None):
        keys=sorted(set(keys))
        return {code:{key:messages.get(code,{}).get(key) for key in keys} for code in (codes or resources)}
    def pages(names,extras=()):
        keys=set(extras)
        for name in names:keys.update(v.strip() for v in english.get(name,{}).get('units',{}).values())
        return [files(names),{n:english.get(n) for n in names},
                {code:{n:data.get(n) for n in names} for code,data in resources.items()},words(keys)]
    def key(value):return fingerprint([cache.engine,locales,value])
    runtime=[files(RUNTIME_FILES),words(RUNTIME_KEYS)]
    queries=read('docs/ask-ai-app-query-sources.json',{}).get('queries',[])
    # Include actual rendered footer translations, without making every unused dictionary entry a dependency.
    footer=''
    if (root/'partials/footer.html').exists():
        from shared_footer import footer_markup
        footer=footer_markup()
    from catalog import Inventory
    parser=Inventory(footer);parser.feed(footer);parser.close()
    footer_words=words(v.strip() for v in parser.units.values())
    public_html={p:d for p,d in inventory.items() if p.endswith('.html') and not p.startswith(('node_modules/','partials/'))}
    fixture=key('fixture tests, no corpus inputs')
    return {
        'test_business':fixture,'test_schema':fixture,'test_faq':fixture,'test_localization':fixture,
        'test_translation_facts':key(pages(INITIAL,FACTS)),
        'test_askai':key([pages(('ask-ai/index.html',),tuple(MODELS)+tuple(queries)),files(('docs/ask-ai-app-query-sources.json',))]),
        'test_breaks':key(pages(('features/breaks/index.html',),('Features','All features','Search features','PRO Feature','Feature details'))),
        'test_chatgpt_plugin':key(pages(('features/chatgpt-plugin/index.html','features/index.html'))),
        'test_features':key([pages(FEATURES),runtime]),
        'test_rendering':key([pages(('support/index.html',)),runtime]),
        'test_analytics':key([files(('js/site-languages.js','js/header-menu.js','js/cookie-consent.js')),words(RUNTIME_KEYS,['de'])]),
        'test_switcher':key([files(('partials/footer.html',)),files(l['flag'].lstrip('/') for l in locales if 'flag' in l)]),
        'test_footer':key([footer,footer_words,public_html]),
        '__fallback__':key(inventory),
    }
