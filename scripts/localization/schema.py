"""Extract translatable JSON-LD string values without touching commerce facts."""
import json
import re

TEXT_PROPERTIES = {'name', 'description', 'headline', 'text', 'caption', 'alternateName', 'articleSection', 'keywords', 'featureList'}
DECODER = json.JSONDecoder()


def product_snippet_issues(value, path='$'):
    """Find the missing alternatives reported by Google's Product snippets report.

    This checks that particular requirement, not every rich-result rule.
    Product nodes can also occur inside graphs, lists and article subjects.
    """
    issues = []
    if isinstance(value, dict):
        types = value.get('@type', [])
        if isinstance(types, str):
            types = [types]
        product_types = {'Product', 'https://schema.org/Product', 'http://schema.org/Product', 'schema:Product'}
        if any(t in product_types for t in types) and not any(value.get(k) for k in ('offers', 'review', 'aggregateRating')):
            issues.append(path + ': Product requires offers, review or aggregateRating for product snippets')
        for key, item in value.items():
            issues.extend(product_snippet_issues(item, path + '.' + key))
    elif isinstance(value, list):
        for index, item in enumerate(value):
            issues.extend(product_snippet_issues(item, f'{path}[{index}]'))
    return issues


def text_spans(source):
    json.loads(source)  # Fail on invalid source schema rather than emitting broken data.
    result=[]

    def space(pos):
        while pos < len(source) and source[pos].isspace():pos+=1
        return pos

    def walk(pos, key=None):
        pos=space(pos)
        if source[pos]=='{':
            pos=space(pos+1)
            while source[pos]!='}':
                name,end=DECODER.raw_decode(source,pos)
                pos=space(end)
                if source[pos]!=':':raise ValueError('Invalid JSON-LD object')
                pos=space(walk(pos+1,name))
                if source[pos]==',':pos=space(pos+1)
                elif source[pos]!='}':raise ValueError('Invalid JSON-LD delimiter')
            return pos+1
        if source[pos]=='[':
            pos=space(pos+1)
            while source[pos]!=']':
                pos=space(walk(pos,key))
                if source[pos]==',':pos=space(pos+1)
                elif source[pos]!=']':raise ValueError('Invalid JSON-LD array')
            return pos+1
        value,end=DECODER.raw_decode(source,pos)
        if key in TEXT_PROPERTIES and isinstance(value,str) and value.strip():
            result.append((pos,end,value))
        return end

    walk(0)
    return result


def encode_text(value):
    # Prevent script termination even when editorial text contains literal HTML.
    return json.dumps(value,ensure_ascii=False).replace('<','\\u003c').replace('>','\\u003e').replace('&','\\u0026')


def localize_page_metadata(value, locale, route_map):
    """Update page identities only; software/publisher/offer IDs remain stable."""
    if isinstance(value,list):
        return [localize_page_metadata(item,locale,route_map) for item in value]
    if not isinstance(value,dict):
        return value
    result={key:localize_page_metadata(item,locale,route_map) for key,item in value.items()}
    types=result.get('@type',[])
    if isinstance(types,str):types=[types]
    page_types={'WebPage','CollectionPage','AboutPage','ContactPage','Article','BlogPosting','FAQPage','HowTo'}
    if any(t in page_types for t in types):
        result['inLanguage']=locale
        for key in ('url','@id'):
            if isinstance(result.get(key),str) and result[key] in route_map:
                result[key]=route_map[result[key]]
        if isinstance(result.get('mainEntityOfPage'),str) and result['mainEntityOfPage'] in route_map:
            result['mainEntityOfPage']=route_map[result['mainEntityOfPage']]
    if 'ListItem' in types and isinstance(result.get('item'),str) and result['item'] in route_map:
        result['item']=route_map[result['item']]
    return result
