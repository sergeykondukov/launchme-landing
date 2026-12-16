"""Python bridge to the same footer template/config consumed by Node generators."""
import hashlib
import json
import re
import subprocess
from functools import lru_cache
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
FOOTER_RE=re.compile(r'[^\S\r\n]*<footer\s+class="site-footer"[^>]*>[\s\S]*?</footer>')

@lru_cache(maxsize=1)
def footer_markup():
    return json.loads(subprocess.check_output(['node',str(ROOT/'scripts/shared-footer.mjs'),'--json'],text=True))['markup']

def replace_footer(source, footer):
    indented='\n'.join('    '+line if line.strip() else '' for line in footer.splitlines())
    return FOOTER_RE.sub(lambda _: indented, source, count=1)

def page_digest(source):
    from blog_catalog import without_generated
    # Shared component edits do not invalidate translations of independent page copy.
    body=FOOTER_RE.sub('<!-- SHARED_SITE_FOOTER -->',without_generated(source))
    return hashlib.sha256(body.encode()).hexdigest()
