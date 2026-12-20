"""Content-addressed, disposable build cache. Never contains browser credentials."""
import hashlib
import json
import re
import sys
import platform
import subprocess
from functools import lru_cache
from pathlib import Path

VERSION = 1


@lru_cache(maxsize=1)
def runtime_version():
    return [list(sys.version_info[:3]), platform.system(),
            subprocess.check_output(['node','--version'],text=True).strip()]


def fingerprint(value):
    raw = value if isinstance(value, bytes) else json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(',', ':')).encode()
    return hashlib.sha256(raw).hexdigest()


def safe_relative(name):
    p = Path(name)
    return bool(name) and not p.is_absolute() and not any(part in ('.', '..') or part.startswith('.') for part in p.parts)


class BuildCache:
    def __init__(self, root, directory=None, force=False):
        self.root = Path(root).resolve()
        self.directory = Path(directory or self.root / '.site-cache').resolve()
        code = {p.relative_to(self.root).as_posix(): fingerprint(p.read_bytes())
                                   for p in sorted((self.root / 'scripts').rglob('*'))
                                   if p.suffix == '.py' and '__pycache__' not in p.parts}
        workflow=self.root/'.github/workflows/deploy-github-pages.yml'
        self.engine = fingerprint([code,runtime_version(),fingerprint(workflow.read_bytes()) if workflow.exists() else None])
        self.records = {}
        self.cold = True
        if not force:
            try:
                state = json.loads((self.directory / 'state.json').read_text())
                records=state['records']
                valid=(isinstance(records,dict) and all(isinstance(group,dict) and all(
                    isinstance(r,dict) and isinstance(r.get('inputs'),str) and
                    isinstance(r.get('digest'),str) and re.fullmatch('[a-f0-9]{64}',r['digest'])
                    for r in group.values()) for group in records.values()))
                if state['version'] == VERSION and state['engine'] == self.engine and valid:
                    self.records = state['records']
                    self.cold = False
            except (OSError, ValueError, KeyError, TypeError):
                pass
        self.reads = {}
        self.stats = {'rendered': 0, 'reused': 0, 'validated': 0, 'validationReused': 0}

    def file_hash(self, path):
        path = Path(path)
        try:
            stat = path.stat()
            stamp = (stat.st_mtime_ns, stat.st_size, stat.st_ino)
            previous = self.reads.get(path)
            if previous and previous[0] == stamp:
                return previous[1]
            value = fingerprint(path.read_bytes())
            self.reads[path] = (stamp, value)
            return value
        except FileNotFoundError:
            return None

    def get(self, section, key, inputs):
        record = self.records.get(section, {}).get(key)
        if not isinstance(record, dict) or record.get('inputs') != inputs:
            return None
        digest = record.get('digest', '')
        if not isinstance(digest, str) or not re.fullmatch('[a-f0-9]{64}', digest):
            return None
        try:
            raw = (self.directory / 'blobs' / digest).read_bytes()
            if fingerprint(raw) != digest:
                return None
            return raw.decode()
        except (OSError, UnicodeError):
            return None

    def put(self, section, key, inputs, text):
        raw = text.encode()
        digest = fingerprint(raw)
        destination = self.directory / 'blobs' / digest
        destination.parent.mkdir(parents=True, exist_ok=True)
        # Replace even if the blob exists: a damaged restored blob must be repaired.
        if not destination.exists() or destination.read_bytes() != raw:
            temporary = destination.with_suffix('.tmp')
            temporary.write_bytes(raw)
            temporary.replace(destination)
        self.records.setdefault(section, {})[key] = {'inputs': inputs, 'digest': digest}

    def get_value(self, section, key, inputs):
        value = self.get(section, key, inputs)
        try:
            return json.loads(value) if value is not None else None
        except (ValueError, TypeError):
            return None

    def put_value(self, section, key, inputs, value):
        self.put(section, key, inputs, json.dumps(value, ensure_ascii=False, sort_keys=True))

    def save(self):
        self.directory.mkdir(parents=True, exist_ok=True)
        temporary = self.directory / 'state.tmp'
        temporary.write_text(json.dumps({'version': VERSION, 'engine': self.engine, 'records': self.records}, sort_keys=True))
        temporary.replace(self.directory / 'state.json')
        # Keep only blobs referenced by the successful build, not failed or superseded pages.
        live = {r['digest'] for records in self.records.values() for r in records.values()}
        for path in (self.directory / 'blobs').glob('*'):
            if path.name not in live:
                path.unlink()
