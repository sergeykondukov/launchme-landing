#!/usr/bin/env python3
"""Generate FAQ JSON-LD from the rendered accordion text (no dependencies)."""
from html.parser import HTMLParser
from pathlib import Path
import json
import re
import os

ROOT = Path(__file__).resolve().parent.parent
PAGES = ('index.html', 'dock/index.html', 'landing/index.html', 'notch/index.html', 'blog/launchme-update-3-0-dock.html', 'blog/launchme-update-3-03.html')
VOID = {'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link', 'meta', 'param', 'source', 'track', 'wbr'}

class Node:
    def __init__(self, tag='', attrs=()):
        self.tag, self.attrs, self.children = tag, dict(attrs), []

    def find(self, classes):
        if classes.intersection(self.attrs.get('class', '').split()):
            yield self
        for child in self.children:
            if isinstance(child, Node):
                yield from child.find(classes)

    def text(self):
        value = ''.join(child.text() if isinstance(child, Node) else child for child in self.children)
        return value + (' ' if self.tag in {'p', 'li', 'br', 'div'} else '')

class Parser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = Node()
        self.stack = [self.root]

    def handle_starttag(self, tag, attrs):
        node = Node(tag, attrs)
        self.stack[-1].children.append(node)
        if tag not in VOID:
            self.stack.append(node)

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in VOID:
            self.handle_endtag(tag)

    def handle_endtag(self, tag):
        for i in range(len(self.stack) - 1, 0, -1):
            if self.stack[i].tag == tag:
                del self.stack[i:]
                break

    def handle_data(self, data):
        self.stack[-1].children.append(data)

def normalize(node):
    return ' '.join(node.text().split())

scope=json.loads(os.environ['SITE_BUILD_PAGES']) if 'SITE_BUILD_PAGES' in os.environ else None
for name in PAGES:
    if scope is not None and name not in scope: continue;
    path = ROOT / name
    html = path.read_text()
    parser = Parser()
    parser.feed(html)
    questions = []
    for item in parser.root.find({'accordion-item', 'faq__item'}):
        question = list(item.find({'accordion-trigger', 'faq__q'}))
        answer = list(item.find({'accordion-panel', 'faq__a'}))
        if len(question) != 1 or len(answer) != 1:
            raise ValueError(f'{name}: incomplete FAQ item')
        questions.append({'@type': 'Question', 'name': normalize(question[0]),
                          'acceptedAnswer': {'@type': 'Answer', 'text': normalize(answer[0])}})
    if name.startswith('blog/'):
        section = re.search(r'<h2 id="(?:faq|dock-questions)">.*?(?=<section)', html, re.S)
        fragment = Parser()
        fragment.feed(section.group(0))
        nodes = [n for n in fragment.root.children if isinstance(n, Node)]
        for i, node in enumerate(nodes):
            if node.tag == 'h3':
                answer = nodes[i + 1]
                if answer.tag != 'p':
                    raise ValueError(f'{name}: missing FAQ answer')
                questions.append({'@type': 'Question', 'name': normalize(node),
                                  'acceptedAnswer': {'@type': 'Answer', 'text': normalize(answer)}})
    if not questions:
        raise ValueError(f'{name}: no FAQ questions')
    schema = {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': questions}
    data = json.dumps(schema, ensure_ascii=False, indent=2).replace('<', '\\u003c')
    block = f'<script id="faq-schema" type="application/ld+json">\n{data}\n</script>'
    pattern = r'<script id="faq-schema" type="application/ld\+json">.*?</script>'
    # Keep an existing FAQ inside its page's JSON-LD graph in sync as well.
    if name == 'notch/index.html' or name.startswith('blog/'):
        def sync_graph(match):
            graph = json.loads(match.group(1))
            nodes = graph.get('@graph', [])
            existing = next(node for node in nodes if node.get('@type') == 'FAQPage')
            existing['mainEntity'] = questions
            return '<script type="application/ld+json">\n' + json.dumps(graph, ensure_ascii=False, indent=2).replace('<', '\\u003c') + '\n</script>'
        updated = re.sub(r'<script type="application/ld\+json">(.*?)</script>', sync_graph, html, flags=re.S)
    else:
        updated = re.sub(pattern, lambda _: block, html, flags=re.S) if re.search(pattern, html, re.S) else html.replace('</head>', block + '\n</head>', 1)
    if updated != html:
        path.write_text(updated)
    print(f'{name}: {len(questions)} FAQ questions')
