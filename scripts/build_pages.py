#!/usr/bin/env python3
"""Package public Pages files without build sources or unused source media."""
import argparse
import html
import importlib.util
import os
import re
import shutil
from build_cache import fingerprint
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit

ROOT = Path(__file__).resolve().parents[1]
PRIVATE = {'node_modules', 'localization', 'scripts', 'src', 'docs', 'exports', 'partials'}
TEXT = {'.html', '.css', '.js', '.json', '.svg', '.xml'}
MEDIA = {'.png', '.jpg', '.jpeg', '.webp', '.gif', '.svg', '.mp4', '.webm', '.mov', '.avif', '.ico'}
MAX_BYTES = 1024 ** 3  # Keep the complete tar estimate within a 1 GiB budget.
spec = importlib.util.spec_from_file_location('site_preview', Path(__file__).with_name('site-preview.py'))
preview = importlib.util.module_from_spec(spec)
spec.loader.exec_module(preview)


def media_references(rel,text):
    prefixes,names=set(),set()
    decoded = unquote(html.unescape(text)).replace('\\/', '/')
    for match in re.finditer(r'''/?images/[^\s"'`<>()]*''', decoded):
        prefixes.add(match[0].split('${')[0].split('?')[0].split('#')[0].lstrip('/'))
    if re.search(r'''["'`]/?images["'`]''', decoded):
        prefixes.add('images/')  # Conservatively preserve dynamic image roots.
    for match in re.finditer(r'''(?<![^\s"'`<>()])[^\s"'`<>()]+\.(?:png|jpe?g|svg|webp|gif|mp4|webm|mov|avif|ico)\b''', decoded, re.I):
        value = match[0]
        url = urlsplit(urljoin('https://launchmeapp.com/' + rel, value))
        if url.netloc == 'launchmeapp.com' and url.path.startswith('/images/'):
            prefixes.add(url.path.lstrip('/'))
        if rel.endswith(('.js', '.json')):
            names.add(value.rsplit('/', 1)[-1])
    return prefixes,names


def build_pages(root=ROOT, output=None, overlay=None, dry_run=False, max_bytes=MAX_BYTES, cache=None):
    root = Path(root).resolve()
    output = Path(output or root / '.pages-build').resolve()
    if output.parent != root or not output.name.startswith('.pages-'):
        raise ValueError('Pages output must be a .pages-* directory directly inside the site root')
    files = {}
    for directory, dirs, names in os.walk(root):
        dirs[:] = [d for d in dirs if not d.startswith('.') and not (Path(directory) == root and d in PRIVATE)]
        for name in names:
            path = Path(directory) / name
            if not name.startswith('.') and path.suffix != '.md':
                files[path.relative_to(root).as_posix()] = path
    if overlay:
        for path in Path(overlay).rglob('*'):
            rel = path.relative_to(overlay)
            if (path.is_file() and path.name != 'manifest.json' and path.suffix != '.md'
                    and rel.parts[0] not in PRIVATE and not any(p.startswith('.') for p in rel.parts)):
                files[rel.as_posix()] = path
    texts = {rel: path.read_text() for rel, path in files.items() if path.suffix in TEXT}
    runtime = '\n'.join(text for rel, text in texts.items() if rel.endswith('.js'))
    # These fields/manifest are used by the image generator, not the browser.
    strip_originals = 'originalSrc' not in runtime and 'original-src' not in runtime
    if 'dock-manifest' not in runtime:
        files.pop('images/optimized/dock-manifest.json', None)
        texts.pop('images/optimized/dock-manifest.json', None)
    prefixes, names = set(), set()
    if cache:
        cache.stats.setdefault('normalized',0)
        cache.stats.setdefault('normalizationReused',0)
    for rel, text in list(texts.items()):
        if rel.endswith('.html'):
            key=fingerprint([cache.engine, fingerprint(text.encode()), strip_originals]) if cache else None
            normalized=cache.get('pack-html',rel,key) if cache else None
            if normalized is None:
                text = preview.normalize(text)
                if strip_originals:
                    text = re.sub(r'''\sdata-original-src=(["']).*?\1''', '', text)
                if cache:
                    cache.put('pack-html',rel,key,text)
                    cache.stats['normalized']+=1
            else:
                text=normalized
                cache.stats['normalizationReused']+=1
            texts[rel] = text
        key=fingerprint([cache.engine,fingerprint(text.encode())]) if cache else None
        references=cache.get_value('media-refs',rel,key) if cache else None
        if references is None:
            ref_prefixes,ref_names=media_references(rel,text)
            references=[sorted(ref_prefixes),sorted(ref_names)]
            if cache:cache.put_value('media-refs',rel,key,references)
        prefixes.update(references[0]);names.update(references[1])
    prefixes = tuple(prefixes)
    unused = [rel for rel, path in files.items()
              if rel.startswith('images/') and path.suffix.lower() in MEDIA
              and not rel.startswith(prefixes) and path.name not in names]
    for rel in unused:
        files.pop(rel)
        texts.pop(rel, None)
    if cache:
        for section in ('pack-html','media-refs'):
            cache.records[section]={p:v for p,v in cache.records.get(section,{}).items() if p in files}
    sizes = [len(texts[rel].encode()) if rel.endswith('.html') else path.stat().st_size for rel, path in files.items()]
    # Include conservative room for tar headers, padding and extended path metadata.
    estimate = sum(sizes) + 4096 * len(files)
    if estimate > max_bytes:
        raise ValueError(f'Pages artifact exceeds size budget: {estimate:,} > {max_bytes:,} bytes')
    if not dry_run:
        if output.exists():
            shutil.rmtree(output)
        output.mkdir()
        for rel, path in files.items():
            target = output / rel
            target.parent.mkdir(parents=True, exist_ok=True)
            if rel.endswith('.html'):
                target.write_text(texts[rel])
            else:
                shutil.copyfile(path, target)
    print(f'Pages artifact: {len(files)} files, {sum(sizes):,} bytes; {len(unused)} unused media files omitted. Sources unchanged.')
    return {'files': len(files), 'bytes': sum(sizes), 'estimatedTarBytes': estimate, 'omittedMedia': unused}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=ROOT)
    parser.add_argument('--output', type=Path)
    parser.add_argument('--overlay', type=Path)
    parser.add_argument('--dry-run', action='store_true')
    options = parser.parse_args()
    build_pages(options.root, options.output, options.overlay, options.dry_run)
