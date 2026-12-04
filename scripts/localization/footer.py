"""One translated footer component per locale, reused by every generated page."""
import html
from catalog import Inventory, digest
from shared_footer import footer_markup, replace_footer, FOOTER_RE


def source_component():
    source=footer_markup()
    parser=Inventory(source);parser.feed(source);parser.close()
    return {'sourceHash':digest(source),'units':parser.units}


def translated_footer(source, locale, messages):
    if locale=='en':return source
    parser=Inventory(source);parser.feed(source);parser.close()
    result=source
    for key,(start,end,kind) in sorted(parser.spans.items(),key=lambda item:item[1][0],reverse=True):
        value=parser.units[key]
        text=value.strip()
        translated=messages.get(text)
        if not isinstance(translated,str) or not translated.strip():
            raise ValueError(f'Missing shared footer translation: {locale}: {text}')
        prefix=value[:len(value)-len(value.lstrip())];suffix=value[len(value.rstrip()):]
        result=result[:start]+html.escape(prefix+translated+suffix,quote=kind=='attribute')+result[end:]
    return result
