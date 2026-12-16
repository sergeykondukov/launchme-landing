import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { categories } from './features-catalog.mjs';
import { extraCardMarkup } from './feature-card-markup.mjs';
import { getFooterMarkup } from './shared-footer.mjs';
import { DMG_PATH } from './site-config.mjs';

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const read = file => fs.readFileSync(path.join(root, file), 'utf8');
const escape = text => text.replaceAll('&', '&amp;').replaceAll('"', '&quot;').replaceAll('<', '&lt;').replaceAll('>', '&gt;');
const plain = html => html.replace(/<[^>]*>/g, ' ').replace(/\s+/g, ' ').trim();
const indent = markup => markup.trim().split('\n').map(line => line.trim() ? `    ${line}` : '').join('\n');
const articlePattern = /<article\b[^>]*class="[^"]*\blm-card\b[^"]*"[^>]*>[\s\S]*?<\/article>/g;
const pageSearchCache = new Map();

function linkedPageText(href) {
  if (pageSearchCache.has(href)) return pageSearchCache.get(href);
  const html = read(path.join(href.replace(/^\//, ''), 'index.html'));
  // Index the feature itself, excluding navigation, related features and download copy.
  const main = html.match(/<main\b[^>]*>([\s\S]*?)<\/main>/i)?.[1] || '';
  const text = plain(main
    .replace(/<(script|style)\b[^>]*>[\s\S]*?<\/\1>/gi, '')
    .replace(/<section\b[^>]*(?:class="[^"]*\bfeature-explore\b[^"]*"|id="download")[^>]*>[\s\S]*?<\/section>/gi, ''))
    .replace(/&(?:amp|quot|apos|lt|gt|nbsp);/g, entity => ({ '&amp;': '&', '&quot;': '"', '&apos;': "'", '&lt;': '<', '&gt;': '>', '&nbsp;': ' ' })[entity])
    .replace(/&#(x[\da-f]+|\d+);/gi, (_, code) => String.fromCodePoint(code[0].toLowerCase() === 'x' ? parseInt(code.slice(1), 16) : Number(code)));
  pageSearchCache.set(href, text);
  return text;
}
let count = 0;

function renderCard(card, category, original) {
  const id = `${category.id}-${card.id}`;
  // Any card that points at a dedicated feature page is clickable, including
  // overview cards (e.g. Dock business widgets) that lead to one service's page.
  const hasOwnPage = card.linked === true || card.href.startsWith('/features/');
  if (!fs.existsSync(path.join(root, card.href, 'index.html'))) throw new Error(`Missing feature destination: ${card.href}`);
  let markup = original || extraCardMarkup(card);
  if (!markup) throw new Error(`Missing source card: ${id}`);
  // Remove the old CTA before installing a single, accessible link over the card.
  markup = markup.replace(/<a\b[^>]*>[\s\S]*?<\/a>/g, '');
  const search = escape(`${card.title} ${category.title} ${card.plan} ${card.description || ''} ${(card.tags || []).join(' ')} ${plain(markup)} ${linkedPageText(card.href)}`);
  markup = markup.replace(/<article\b/, `<article id="${id}" data-feature data-search="${search}" aria-label="${escape(card.title)}"`)
    .replace(/class="/, `class="features-card ${hasOwnPage ? 'features-card--linked ' : ''}`)
    .replace(/<img\b([^>]*)>/g, (tag, attrs) => {
      // Dock uses tiny preview images until its own loader runs. Use the existing
      // optimized full source here, without loading the Dock page's interactions.
      const full = attrs.match(/data-dock-src="([^"]+)"/)?.[1];
      if (full) tag = tag.replace(/\bsrc="[^"]*"/, `src="${full}"`);
      const srcset = attrs.match(/data-dock-srcset="([^"]+)"/)?.[1];
      if (srcset) tag = tag.replace('>', ` srcset="${srcset}" sizes="(max-width: 767px) calc(100vw - 40px), 530px">`);
      // These newer square exports do not yet carry intrinsic dimensions on
      // the Dock page. Reserve their space even before lazy loading starts.
      if (/business-(?:widgets|stats)-dock-card\.png/.test(tag) && !/\bwidth=/.test(tag)) {
        tag = tag.replace('>', ' width="544" height="544">');
      }
      if (!/\bloading=/.test(tag)) tag = tag.replace('>', ' loading="lazy" decoding="async">');
      return tag;
    })
    .replace(/<video\b([^>]*)>/g, (tag, attrs) => /data-dock-video/.test(attrs) ? tag : tag.replace('<video', '<video data-dock-video'));
  // Use h3 for card headings underneath category h2 headings.
  markup = markup.replace(/<h2\b/g, '<h3').replace(/<\/h2>/g, '</h3>');
  const overlay = hasOwnPage ? `<span class="features-plan features-plan--${card.plan.toLowerCase()}">${card.plan} Feature</span><a class="features-card__link" href="${card.href}" aria-label="Learn more about ${escape(card.title)}"><span class="features-card__button">Learn More <span aria-hidden="true">↗</span></span></a>` : "";
  count++;
  return markup.replace('</article>', `${overlay}</article>`);
}

const sections = categories.map(category => {
  const originals = [...read(category.source).matchAll(articlePattern)].map(match => match[0]);
  const cards = category.cards.map(card => {
    if (!originals[card.index]) throw new Error(`Source card ${category.source}:${card.index} missing`);
    return renderCard(card, category, originals[card.index]);
  }).concat((category.extraCards || []).map(card => renderCard(card, category)));
  return `<section class="features-category features-category--${category.id}${category.id === 'notch' ? ' notch-page' : ''}" aria-labelledby="${category.id}-title" data-feature-category>
    <div class="features-category__intro"><h2 id="${category.id}-title">${category.title}</h2><p>${category.description}</p></div>
    <div class="features-grid${category.id === 'notch' ? ' notch-grid notch-customize' : ''}">${cards.join('\n')}</div>
  </section>`;
}).join('\n');
const header = read('partials/header-marketing.html').replaceAll('__HOME_HREF__', '/')
  .replaceAll('__DMG_URL__', DMG_PATH).replaceAll('__DOWNLOAD_GA_AREA__', 'features-header')
  .replaceAll('__FEATURES_ARIA__', ' aria-current="page"').replace(/__[A-Z_]+_ARIA__/g, '');
const page = `<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>LaunchMe Features — Notch, Dock, Apps Launcher &amp; Music for Mac</title>
  <meta name="description" content="Explore LaunchMe features for Mac: Notch and Dynamic Island, a customizable Dock, full screen apps launcher and music widgets. Search Free and PRO features.">
  <link rel="canonical" href="https://launchmeapp.com/features/">
  <meta property="og:type" content="website">
  <meta property="og:title" content="Explore LaunchMe Features for Mac">
  <meta property="og:description" content="Discover Free and PRO features for your Mac workspace: Notch, Dock, Apps Launcher and Music.">
  <meta property="og:url" content="https://launchmeapp.com/features/">
  <meta property="og:image" content="https://launchmeapp.com/images/website-preview.jpg">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="icon" href="/images/favicon.ico">
  <link rel="stylesheet" href="/css/style.css">
  <link rel="stylesheet" href="/css/dock.css">
  <link rel="stylesheet" href="/css/music.css">
  <link rel="stylesheet" href="/css/notch.css">
  <link rel="stylesheet" href="/css/features.css">
  <link rel="stylesheet" href="/css/cookie-consent.css">
  <script src="/js/cookie-consent.js" defer></script>
  <script src="/js/video-playback.js" defer></script>
  <script src="/js/features.js" defer></script>
</head>
<body class="features-page" id="top">
${indent(header)}
<main id="main">
  <section class="features-hero container" aria-labelledby="features-title">
    <img src="/images/logo-icon.png" alt="" width="88" height="88" fetchpriority="high">
    <h1 id="features-title">Features</h1>
    <p>Discover 450+ Free and PRO features and settings in LaunchMe Notch, Dynamic Island, Dock, Full Screen Apps Launcher, Music and more.<br>Your Mac workspace, made yours.</p>
    <form class="features-search" role="search" aria-label="Search features">
      <label class="features-sr-only" for="features-search">Search features</label>
      <svg viewBox="0 0 24 24" width="22" height="22" fill="none" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5" stroke="currentColor" stroke-width="1.8"/><path d="m16 16 4.5 4.5" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>
      <input id="features-search" type="search" placeholder="Search features" autocomplete="off" spellcheck="false" aria-controls="features-catalog">
      <button class="features-search__clear" type="button" aria-label="Clear search" hidden>×</button>
    </form>
    <div class="features-category-nav" data-category-nav>
      <nav class="features-category-nav__inner" aria-label="Feature categories">
        ${categories.map(category => `<a href="#${category.id}-title">${category.title}</a>`).join('\n        ')}
      </nav>
    </div>
    <p class="features-progress-note">We’re actively adding features and their dedicated pages. While this note is visible, this page does not yet include every LaunchMe feature, and some features do not yet have their own page.</p>
  </section>
  <div class="features-catalog container" id="features-catalog">
    <h2 class="features-results-title" id="features-results-title" role="status" aria-live="polite" aria-atomic="true" hidden></h2>
    <div class="features-results-grid features-grid notch-page notch-customize" id="features-results" hidden></div>
    <div class="features-empty" id="features-empty" hidden><p>No features match your search.</p><button type="button" class="lp-btn" data-clear-search>Show all features</button></div>
    ${sections}
  </div>
</main>
<a class="features-back-to-top" href="#top" aria-label="Back to top" title="Back to top">
  <svg viewBox="0 0 24 24" width="24" height="24" fill="none" aria-hidden="true"><path d="M12 19V5m-6 6 6-6 6 6" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>
</a>
${indent(getFooterMarkup())}
</body>
</html>
`;
fs.mkdirSync(path.join(root, 'features'), { recursive: true });
fs.writeFileSync(path.join(root, 'features/index.html'), page);
console.log(`Features: generated ${count} cards in ${categories.length} categories.`);
