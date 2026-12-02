/** The only marketing footer source, shared by every static and localized generator. */
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { DMG_PATH } from './site-config.mjs';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
export const FOOTER_RE = /[^\S\r\n]*<footer\s+class="site-footer"[^>]*>[\s\S]*?<\/footer>/;
export function getFooterMarkup() {
  return fs.readFileSync(path.join(ROOT, 'partials/footer.html'), 'utf8').replaceAll('__DMG_URL__', DMG_PATH).trim();
}
if (process.argv[1] && path.resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  process.stdout.write(process.argv.includes('--json') ? JSON.stringify({ markup: getFooterMarkup(), dmgPath: DMG_PATH }) : getFooterMarkup());
}
