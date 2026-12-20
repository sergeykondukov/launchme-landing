#!/usr/bin/env python3
"""One production build, content-based invalidation, and checks of its actual output."""
import argparse
import json
import os
import shutil
import subprocess
import sys
import time
import unittest
from pathlib import Path

from build_cache import BuildCache, fingerprint, safe_relative
from build_pages import build_pages

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts/localization'))
import build
import publish
from unit_dependencies import signatures as unit_signatures

BROWSER_CONFIG = {'js/account.bundle.js', 'js/paddle-config.js'}
PUBLIC_TEXT = {'.html', '.js', '.css', '.json', '.xml', '.txt'}
NORMALIZERS = {'build:download-badges', 'build:headers', 'build:footers', 'build:cookie-consent', 'build:social-previews'}


def inventory(root, cache):
    locales = json.loads((root / 'localization/locales.json').read_text())['locales']
    exclude = {'node_modules'} | {l['prefix'] for l in locales if l['prefix']}
    result = {}
    for directory, dirs, names in os.walk(root):
        dirs[:] = [d for d in dirs if not d.startswith('.') and not (Path(directory) == root and d in exclude)]
        for name in names:
            path = Path(directory) / name
            rel = path.relative_to(root).as_posix()
            if name.startswith('.') or '__pycache__' in path.parts or rel in BROWSER_CONFIG or rel == 'updates/LaunchMe.dmg':
                continue
            result[rel] = cache.file_hash(path)
    return result


def choose_tasks(changed, full=False):
    """Conservative generator groups; page rendering below is independently precise."""
    tasks = {'build:download-file', 'build:account', 'build:paddle'}
    if full:
        return None
    for name in changed:
        if name.startswith(('docs/', 'exports/')) or name in {'AGENTS.md', 'README.md'}:
            continue
        if name.startswith('updates/'):
            continue
        if name.startswith(('scripts/', 'partials/', 'src/')) or name in {'package.json', 'pnpm-lock.yaml', 'CNAME'}:
            return None
        if name == 'localization/locales.json':
            return None
        if name.startswith('localization/'):
            continue  # Per-entry, footer and runtime content fingerprints choose affected locale pages.
        if name.startswith('changelog/') or name.startswith('images/changelog/'):
            tasks.add('build:changelog')
        elif name.startswith('blog/'):
            tasks.update({'build:blog', 'build:faq'})
        elif name.startswith('spaces/'):
            tasks.add('build:spaces')
        elif name.startswith(('js/', 'css/')):
            continue  # Validate the pages referencing changed assets, without regenerating their HTML.
        elif name in {'robots.txt', 'sitemap.xml', '_redirects'}:
            continue
        else:
            # Feature/launcher/Dock media and help pages feed multiple marketing generators.
            return None
    if tasks - {'build:download-file', 'build:account', 'build:paddle'}:
        tasks.update(NORMALIZERS)
    return tasks


def restore_generators(root, cache, current):
    previous = cache.get_value('pipeline', 'inputs', cache.engine)
    outputs = cache.get_value('pipeline', 'outputs', cache.engine)
    if not isinstance(previous, dict) or not isinstance(outputs, dict):
        return current, set(current), True
    normalized = dict(current)
    for name, digest in outputs.items():
        if not safe_relative(name):
            return current, set(current), True
        if current.get(name) == digest:
            if name in previous:
                normalized[name] = previous[name]
            else:
                normalized.pop(name, None)
    changed = {p for p in set(previous) | set(normalized) if previous.get(p) != normalized.get(p)}
    broken = False
    for name, digest in outputs.items():
        if name in previous and name not in normalized:
            continue  # Explicit source deletion must not be resurrected from the cache.
        if name in changed:
            continue  # Never overwrite a user edit.
        text = cache.get('generator-output', name, digest)
        if text is None:
            broken = True
            continue
        target = root / name
        target.parent.mkdir(parents=True, exist_ok=True)
        if not target.exists() or target.read_text() != text:
            target.write_text(text)
    return normalized, changed, broken


def affected_pages(changed,tasks):
    if tasks is None:
        return None
    pages={p for p in changed if p.endswith('.html') and not p.startswith(('localization/','partials/'))}
    if 'build:changelog' in tasks:pages.add('changelog/index.html')
    if 'build:blog' in tasks:pages.add('blog/index.html')
    if 'build:spaces' in tasks:pages.add('spaces-themes/index.html')
    return sorted(pages)


def run_command(command, root, environment=None):
    print('+ ' + command, flush=True)
    subprocess.run(command, cwd=root, shell=True, check=True,env=environment)


def unit_checks(root, changed, full, cache, current):
    commands = []
    dependencies=unit_signatures(root,cache,current)
    # Reuse unit/corpus checks only when their actual data dependencies still match.
    suite = unittest.TestLoader().discover(str(root / 'scripts/localization'), pattern='test_*.py')
    def flatten(items):
        for item in items:
            if isinstance(item, unittest.TestSuite):
                yield from flatten(item)
            elif not item.id().startswith('test_publish.'):
                yield item
    selected_tests=[]
    selected_modules=set()
    for test in flatten(suite):
        module=test.id().split('.')[0]
        key=dependencies.get(module,dependencies['__fallback__'])
        if full or cache.get_value('unit-check',module,key) is not True:
            selected_tests.append(test);selected_modules.add(module)
    if selected_tests:
        print('Localization checks: '+', '.join(sorted(selected_modules)),flush=True)
        result = unittest.TextTestRunner(verbosity=1).run(unittest.TestSuite(selected_tests))
        if not result.wasSuccessful():
            raise RuntimeError('Localization unit tests failed')
        for module in selected_modules:
            cache.put_value('unit-check',module,dependencies.get(module,dependencies['__fallback__']),True)
    if full:
        commands += ['python3 -m unittest discover -s scripts -p "test_incremental.py"',
                     'python3 -m unittest discover -s scripts -p "test_pages.py"',
                     'node --test scripts/test-feature-cards.mjs', 'node scripts/test-spaces.mjs']
    if full or any(p.startswith('updates/') for p in changed):
        commands += ['python3 -m unittest discover -s scripts -p "test_download.py"']
    if full or any(p.startswith('blog/') for p in changed):
        commands += ['python3 -m unittest discover -s scripts -p "test_blog_catalog.py"']
    if not full and any(p.startswith('spaces/') for p in changed):
        commands += ['node scripts/test-spaces.mjs']
    for command in commands:
        run_command(command, root)


def run(root=ROOT, force=False, package=True, checks=True):
    root = Path(root).resolve()
    if root != ROOT:
        raise ValueError('Run the script from its own checkout to keep generator roots consistent')
    start = time.monotonic()
    cache = BuildCache(root, force=force)
    original = inventory(root, cache)
    inputs, changed, broken = restore_generators(root, cache, original)
    tested = cache.get_value('pipeline', 'tested', cache.engine) is True
    full = cache.cold or broken or force or (checks and not tested)
    selected = choose_tasks(changed, full)
    full = full or selected is None
    print(f'Build mode: {"full" if full else "incremental"}; changed inputs: {len(changed)}', flush=True)
    if checks:
        unit_checks(root, changed, full, cache, original)
    scripts = json.loads((root / 'package.json').read_text())['scripts']
    environment=dict(os.environ)
    environment.pop('SITE_BUILD_PAGES',None)
    scope=affected_pages(changed,selected)
    if scope is not None:environment['SITE_BUILD_PAGES']=json.dumps(scope)
    ran = []
    for command in scripts['build'].split(' && '):
        task = command.removeprefix('pnpm run ')
        if selected is None or task in selected:
            run_command(scripts[task], root,environment)
            ran.append(task)
    for name in BROWSER_CONFIG | {'spaces/catalog.json','updates/LaunchMe.dmg'}:
        if not (root/name).is_file():
            raise ValueError('Missing required generated file: '+name)
    # Save only generated public text differing from source inputs; never cache current env config.
    after = inventory(root, cache)
    generated = {}
    for name, digest in after.items():
        if (Path(name).suffix in PUBLIC_TEXT and not name.startswith(('scripts/', 'src/', 'localization/', 'partials/', 'docs/', 'exports/'))
                and digest != inputs.get(name)):
            generated[name] = digest
            cache.put('generator-output', name, digest, (root / name).read_text())
    build.SKIP_OUTDATED = False
    approved = build.load_inputs(False, cache=cache)  # Includes source changes made by generators.
    for code, rel in approved[2]:
        if rel.startswith(('privacy/', 'terms/', 'refunds/', 'paddle/', 'account/')):
            raise ValueError(f'Protected English-only route cannot be localized: {code}/{rel}')
    stage = publish.run(root / '.localization-publish', cache=cache, inputs=approved, download=False, keep_stage=True)
    if checks:
        environment = dict(os.environ, LOCALIZATION_TEST_BUILD=str(stage))
        if full:
            command=[sys.executable, '-m', 'unittest', 'discover', '-s', 'scripts/localization', '-p', 'test_publish.py']
        else:
            # Keep cheap release contracts on every build. The all-page Filipino/blog
            # checks already run through cached metadata and derived catalog validation.
            names=('test_sitemap_index_lists_each_language_and_files_exist',
                   'test_sitemaps_contain_only_published_localized_pages',
                   'test_localized_page_seo','test_english_pages_get_alternates_and_legal_pages_do_not',
                   'test_protected_routes_are_not_localized','test_robots_references_localized_sitemap_index')
            command=[sys.executable,'-m','unittest',*('test_publish.PublishBuildTests.'+name for name in names)]
            environment['PYTHONPATH']=str(root/'scripts/localization')+os.pathsep+str(root/'scripts')
        subprocess.run(command,cwd=root,env=environment,check=True)
    artifact = build_pages(root, overlay=root / '.localization-publish', cache=cache) if package else None
    report = dict(cache.stats, mode='full' if full else 'incremental', generators=ran,
                  changedInputs=sorted(changed), seconds=round(time.monotonic() - start, 3), artifact=artifact)
    cache.put_value('pipeline', 'inputs', cache.engine, inputs)
    cache.put_value('pipeline', 'outputs', cache.engine, generated)
    cache.put_value('pipeline', 'tested', cache.engine, checks and (tested or full))
    active=set(json.loads((stage/'manifest.json').read_text())['files'])
    keep={'pages':active,'metadata':active,'derived':active,'route-refs':active,'generator-output':set(generated),
          'translation-check':{code+'/'+rel for code,rel in approved[2]}}
    for section,keys in keep.items():
        cache.records[section]={k:v for k,v in cache.records.get(section,{}).items() if k in keys}
    cache.save()  # Failed checks never become the next build's baseline.
    shutil.rmtree(stage)
    (cache.directory / 'report.json').write_text(json.dumps(report, indent=2) + '\n')
    summary={k:v for k,v in report.items() if k not in {'changedInputs','artifact'}}
    summary['changedInputCount']=len(changed)
    if artifact:summary['artifact']={k:artifact[k] for k in ('files','bytes')}
    print('Build result: ' + json.dumps(summary, ensure_ascii=False), flush=True)
    return report


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--full', action='store_true', default=os.environ.get('SITE_FULL_REBUILD') == 'true', help='Ignore cached results and check every page')
    parser.add_argument('--no-package', action='store_true', help='Local benchmarking: omit the final Pages artifact')
    parser.add_argument('--no-tests', action='store_true', help='Local benchmarking: omit unit/contract tests; page/global validation still runs')
    options = parser.parse_args()
    run(force=options.full, package=not options.no_package, checks=not options.no_tests)
