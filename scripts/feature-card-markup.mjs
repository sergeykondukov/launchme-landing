const esc = value => String(value).replaceAll('&', '&amp;').replaceAll('"', '&quot;').replaceAll('<', '&lt;').replaceAll('>', '&gt;');

// Home AI cards belong to their own category, not the launcher's indexed cards.
export function sourceCardMarkup(html) {
  const source = html.replace(/<!-- HOME AI START -->[\s\S]*?<!-- HOME AI END -->/g, '');
  return [...source.matchAll(/<article\b[^>]*class="[^"]*\blm-card\b[^"]*"[^>]*>[\s\S]*?<\/article>/g)].map(match => match[0]);
}

// Business cards use the same top-aligned copy and image surface as the Dock cards.
export function extraCardMarkup(card) {
  if (card.eyebrow) {
    return `<article class="lm-card dock-card${card.lightText ? ' features-card--light-text' : ''}"><div class="lm-card__content"><p class="lm-card__title">${esc(card.eyebrow)}</p><h3 class="lm-card__subtitle">${card.headline.map(esc).join('<br>')}</h3></div><div class="dock-placeholder" aria-hidden="true">${card.image ? `<img src="${esc(card.image)}" alt="" width="544" height="544" loading="lazy" decoding="async">` : ''}</div></article>`;
  }
  return `<article class="lm-card features-carousel-card"><img src="${esc(card.image)}" alt="" loading="lazy" decoding="async"><div class="lm-card__content"><h3 class="lm-card__title">${esc(card.title)}</h3><p class="lm-card__subtitle">${esc(card.description)}</p></div></article>`;
}
