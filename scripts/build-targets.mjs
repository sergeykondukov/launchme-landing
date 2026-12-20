// The CI runner scopes shared normalizers to affected English pages.
// Ordinary authoring builds omit this variable and retain their full-site behavior.
const raw = process.env.SITE_BUILD_PAGES;
let selected = null;
if (raw !== undefined) {
  const pages = JSON.parse(raw);
  if (!Array.isArray(pages) || pages.some(page => typeof page !== 'string' || page.startsWith('/') || page.split('/').some(part => !part || part.startsWith('.')))) {
    throw new Error('SITE_BUILD_PAGES must contain safe relative page paths');
  }
  selected = new Set(pages);
}
export const shouldBuildPage = relative => selected === null || selected.has(relative.replaceAll('\\', '/'));
