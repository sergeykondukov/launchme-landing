#!/usr/bin/env node
/**
 * Replaces the first <footer class="site-footer">…</footer> block in every public HTML file
 * with content from partials/footer.html (one source of truth for the whole site).
 *
 * Mirrors build-headers.mjs. Excludes account/* and paddle/* (they intentionally have no
 * marketing footer). DMG path comes from scripts/site-config.mjs.
 */
import fs from 'node:fs';
import { shouldBuildPage } from './build-targets.mjs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

import { getFooterMarkup, FOOTER_RE } from './shared-footer.mjs';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.join(__dirname, '..');

/** Discover pages recursively: new public pages inherit the footer automatically. */
function footerPages(dir = ROOT) {
  const localePrefixes = JSON.parse(fs.readFileSync(path.join(ROOT, 'localization/locales.json'), 'utf8')).locales.map(l => l.prefix).filter(Boolean);
  const excluded = new Set(['node_modules', 'exports', 'partials', 'landing', ...localePrefixes]);
  const result = [];
  for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
    if (entry.name.startsWith('.') || excluded.has(entry.name)) continue;
    if (dir === ROOT && ['account', 'paddle', 'spaces'].includes(entry.name)) continue;
    const file = path.join(dir, entry.name);
    if (entry.isDirectory()) result.push(...footerPages(file));
    else if (entry.name.endsWith('.html') && shouldBuildPage(path.relative(ROOT,file)) && FOOTER_RE.test(fs.readFileSync(file, 'utf8'))) result.push(file);
  }
  return result;
}

function indentPartial(raw, base = '    ') {
  let lines = raw.split('\n');
  while (lines.length && !lines[0].trim()) lines.shift();
  while (lines.length && !lines[lines.length - 1].trim()) lines.pop();
  const nonempty = lines.filter((l) => l.trim());
  if (nonempty.length === 0) return '';
  let minIndent = Infinity;
  for (const line of nonempty) minIndent = Math.min(minIndent, line.match(/^(\s*)/)[1].length);
  return lines.map((line) => (line.trim() ? base + line.slice(minIndent) : '')).join('\n');
}

function main() {
  const tpl = indentPartial(getFooterMarkup());

  let updated = 0;
  for (const filePath of footerPages()) {
    const rel = path.relative(ROOT, filePath);
    if (!fs.existsSync(filePath)) {
      console.warn(`skip (missing): ${rel}`);
      continue;
    }
    let html = fs.readFileSync(filePath, 'utf8');
    if (!FOOTER_RE.test(html)) {
      console.warn(`skip (no footer match): ${rel}`);
      continue;
    }
    html = html.replace(FOOTER_RE, tpl);
    if (process.argv.includes('--check')) {
      if (html !== fs.readFileSync(filePath, 'utf8')) throw new Error(`Footer is stale: ${rel}`);
    } else {
      fs.writeFileSync(filePath, html, 'utf8');
    }
    updated++;
    console.log(`ok: ${rel}`);
  }

  console.log(`\nbuild-footers: ${process.argv.includes('--check') ? 'checked' : 'updated'} ${updated} file(s).`);
}

main();
