import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { featurePages } from './feature-pages.mjs';
import { categories } from './features-catalog.mjs';
import { extraCardMarkup } from './feature-card-markup.mjs';
import { DMG_PATH, SITE_ORIGIN } from './site-config.mjs';
import { getFooterMarkup } from './shared-footer.mjs';

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const read = file => fs.readFileSync(path.join(root, file), 'utf8');
const esc = value => String(value).replaceAll('&', '&amp;').replaceAll('"', '&quot;').replaceAll('<', '&lt;').replaceAll('>', '&gt;');
const indent = markup => markup.trim().split('\n').map(line => line.trim() ? `    ${line}` : '').join('\n');
const template = read('partials/feature-page.html');
const home = read('index.html');
const cta = home.match(/<section id="download" class="section cta">[\s\S]*?<\/section>/)?.[0];
if (!cta) throw new Error('Shared download CTA not found');
const apple = cta.match(/<svg class="apple-glyph"[\s\S]*?<\/svg>/)[0];
function relatedMarkup(ids) {
  const articles = [...read('features/index.html').matchAll(/<article\b[^>]*>[\s\S]*?<\/article>/g)].map(match => match[0]);
  return ids.map(id => {
    const extra = categories.flatMap(category => (category.extraCards || []).map(card => ({ ...card, category: category.id }))).find(card => `${card.category}-${card.id}` === id);
    const article = extra ? extraCardMarkup(extra)
      .replace('<article ', `<article id="${esc(id)}" aria-label="${esc(extra.title)}" `)
      .replace('class="', 'class="features-card features-card--linked ')
      .replace('</article>', `<span class="features-plan features-plan--pro">PRO Feature</span><a class="features-card__link" href="${esc(extra.href)}" aria-label="Learn more about ${esc(extra.title)}"><span class="features-card__button">Learn More <span aria-hidden="true">↗</span></span></a></article>`)
      : articles.find(markup => markup.includes(`id="${id}"`));
    if (!article) throw new Error(`Missing related feature card: ${id}`);
    return article.replace(/<video\b([^>]*)>[\s\S]*?<\/video>/g, (_, attrs) => {
      const poster = attrs.match(/poster="([^"]+)"/)?.[1];
      return poster ? `<img src="${poster}" alt="" loading="lazy" decoding="async">` : '';
    });
  }).join('\n');
}

function controls(label) {
  return `<div class="container feature-carousel-controls" aria-label="${label}"><button type="button" data-carousel-prev aria-label="Previous slide"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m14 5-7 7 7 7"/></svg></button><button type="button" data-carousel-next aria-label="Next slide"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m10 5 7 7-7 7"/></svg></button></div>`;
}

function promptMarkup(prompt) {
  if (!prompt) return '';
  return `<blockquote class="feature-copy__prompt" lang="en" translate="no">${prompt.paragraphs.map(text => `<p>${esc(text)}</p>`).join('')}<p>${esc(prompt.action)} <a href="plugin://launchme@launchme-local">@LaunchMe</a></p></blockquote>`;
}

function inlineVideoMarkup(video) {
  if (!video) return '';
  return `<figure class="feature-copy__figure"><video controls muted loop playsinline preload="metadata" width="${esc(video.width)}" height="${esc(video.height)}" aria-label="${esc(video.label)}"><source src="${esc(video.src)}" type="video/mp4"></video><figcaption>${esc(video.caption)}</figcaption></figure>`;
}

export function buildFeaturePages(pages = featurePages) {
for (const page of pages) {
  const url = `${SITE_ORIGIN}/features/${page.slug}/`;
  for (const file of [page.video, page.poster, page.screenImage, ...page.details.map(detail => detail.image), ...page.sections.map(section => section.video?.src), ...page.sections.flatMap(section => (section.screenshots || []).map(shot => shot.image))].filter(Boolean)) {
    if (!fs.existsSync(path.join(root, file))) throw new Error(`Missing feature media: ${file}`);
  }
  const header = read('partials/header-marketing.html').replaceAll('__HOME_HREF__', '/')
    .replaceAll('__DMG_URL__', DMG_PATH).replaceAll('__DOWNLOAD_GA_AREA__', `${page.slug}-header`)
    .replace(/__[A-Z_]+_ARIA__/g, '');
  const schema = {
    '@context': 'https://schema.org', '@type': 'WebPage', name: page.metaTitle,
    url, description: page.metaDescription, inLanguage: 'en',
    isPartOf: { '@type': 'WebSite', name: 'LaunchMe', url: SITE_ORIGIN },
    breadcrumb: { '@type': 'BreadcrumbList', itemListElement: [
      { '@type': 'ListItem', position: 1, name: 'Features', item: `${SITE_ORIGIN}/features/` },
      { '@type': 'ListItem', position: 2, name: page.title, item: url },
    ] },
  };
  const values = {
    title: esc(page.title), plan: esc(page.plan), description: esc(page.description),
    pageTitle: esc(page.metaTitle), metaDescription: esc(page.metaDescription), url, schema: JSON.stringify(schema).replaceAll('<', '\\u003c'),
    header: indent(header), footer: indent(getFooterMarkup()), cta,
    download: `<a class="lp-btn lp-btn--lg feature-hero__download" href="${DMG_PATH}" data-ga="direct-dmg" data-ga-area="${page.slug}-hero">${apple} Download for macOS</a>`,
    screenMedia: page.screenImage ? `<img class="feature-device__poster" src="${esc(page.screenImage)}" alt="${esc(page.title)} preview in a MacBook Pro" width="2242" height="1450" fetchpriority="high">` : page.debugScreen ? '<div class="feature-device__poster feature-device__debug" role="img" aria-label="Screen boundary preview"></div>' : `${page.poster ? `<img class="feature-device__poster" src="${esc(page.poster)}" alt="${esc(page.posterAlt)}" width="3456" height="2234">` : `<div class="feature-device__placeholder${page.neutralScreen ? ' feature-device__placeholder--neutral' : ''}" aria-hidden="true"></div>`}<video class="feature-device__video" width="3456" height="2234" muted loop playsinline preload="none" data-dock-video aria-label="${esc(page.title)} screen recording"${page.poster ? ` poster="${esc(page.poster)}"` : ''}${page.video ? '' : ' hidden'}>${page.video ? `<source data-src="${esc(page.video)}" type="video/mp4">` : ''}</video>`,
    videoControl: page.video ? '<button class="feature-video-control" type="button" data-video-toggle aria-label="Play screen recording">Play preview</button>' : '',
    sections: page.sections.map(section => `<section><h2>${esc(section.title)}</h2>${(section.paragraphs || [section.text]).map(text => `<p>${esc(text)}</p>`).join('')}${section.items?.length ? `<ul class="feature-copy__questions">${section.items.map(item => `<li>${esc(item)}</li>`).join('')}</ul>` : ''}${section.sources?.length ? `<ul class="feature-copy__sources">${section.sources.map(source => `<li><a href="${esc(source.url)}">${esc(source.title)}</a></li>`).join('')}</ul>` : ''}${section.note ? `<aside class="feature-copy__note">${esc(section.note)}</aside>` : ''}${promptMarkup(section.prompt)}${inlineVideoMarkup(section.video)}${section.screenshotLayout === 'pair' ? '<div class="feature-copy__screenshots--pair">' : ''}${(section.screenshots || []).map(shot => `<figure class="feature-copy__figure${shot.overlayTitle ? ' feature-copy__figure--overlay' : ''}">${shot.overlayTitle ? `<strong class="feature-copy__overlay-title">${esc(shot.overlayTitle)}</strong>` : ''}${shot.image ? `<img src="${esc(shot.image)}" alt="${esc(shot.alt || shot.title)}" width="${esc(shot.width)}" height="${esc(shot.height)}" loading="lazy" decoding="async">` : `<div class="feature-copy__placeholder"><span>Screenshot placeholder</span><strong>${esc(shot.title)}</strong><p>${esc(shot.description)}</p></div>`}<figcaption>${esc(shot.caption)}</figcaption></figure>`).join('')}${section.screenshotLayout === 'pair' ? '</div>' : ''}</section>`).join('\n'),
    details: page.details.map(detail => `<article class="feature-detail${['small', 'wide'].includes(detail.size) ? ` feature-detail--${detail.size}` : ''}"><div class="feature-detail__media">${detail.image ? `<img src="${esc(detail.image)}" alt="${esc(detail.alt || detail.title)}" loading="lazy" decoding="async">` : ''}</div><p><strong>${esc(detail.title)}</strong> ${esc(detail.text)}</p></article>`).join('\n'),
    metrics: page.metrics?.length ? `<section class="feature-metrics container" aria-labelledby="business-metrics-title"><h2 id="business-metrics-title">All ${page.metrics.length} ${esc(page.service)} metrics, explained</h2><p class="feature-metrics__intro">Every metric below can appear in ${esc(page.service)} Info, ${esc(page.service)} Trend and the expanded dashboard. In the dashboard, each card includes a small chart. MRR, active subscriptions and active trials use line charts; the other metrics use bar charts. Select a card to explore its larger chart.</p><div class="feature-metrics__grid">${page.metrics.map(metric => `<article><h3>${esc(metric.title)}</h3><p>${esc(metric.text)}</p></article>`).join('')}</div></section>` : '',
    trial: page.trial ? `<p class="feature-hero__trial">${esc(page.trial)}</p>` : '',
    setup: page.setup?.length ? `<section class="feature-setup container"><h2>${esc(page.setupTitle || `Connect ${page.service} to LaunchMe`)}</h2><ol>${page.setup.map(step => `<li>${esc(step)}</li>`).join('')}</ol><p>${esc(page.requirements || "You need LaunchMe PRO and a Paddle Billing account with access to create an API key.")}${esc(page.setupNote ?? ' An internet connection is required to sync new data.')}</p></section>` : '',
    faq: page.faqs?.length ? `<section class="section faq faq--cards"><div class="container"><h2 class="section-title">${esc(page.faqTitle || `${page.service} Widget FAQ`)}</h2><div class="accordion" data-accordion>${page.faqs.map(item => `<div class="accordion-item"><button class="accordion-trigger" aria-expanded="false">${esc(item.question)}</button><div class="accordion-panel" hidden><p>${esc(item.answer)}</p></div></div>`).join('')}</div></div></section>` : '',
    detailControls: controls('Feature details slides'), exploreControls: controls('More features slides'), related: relatedMarkup(page.related),
  };
  const html = template.replace(/\{\{(\w+)\}\}/g, (_, key) => {
    if (!(key in values)) throw new Error(`Unknown feature template field: ${key}`);
    return values[key];
  }).replace(/[ \t]+$/gm, '');
  const directory = path.join(root, 'features', page.slug);
  fs.mkdirSync(directory, { recursive: true });
  fs.writeFileSync(path.join(directory, 'index.html'), html);
  console.log(`Feature page: /features/${page.slug}/`);
}

}

if (process.argv[1] && path.resolve(process.argv[1]) === fileURLToPath(import.meta.url)) buildFeaturePages();
