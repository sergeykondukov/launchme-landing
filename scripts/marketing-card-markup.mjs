/** Shared full-bleed marketing cards. Load style.css and marketing-cards.css. */
const escape = value => String(value).replaceAll('&', '&amp;').replaceAll('<', '&lt;').replaceAll('>', '&gt;').replaceAll('"', '&quot;');
export const MARKETING_CARD_SIZES = Object.freeze({
  vertical: Object.freeze({ width: 508, height: 806 }),
  square: Object.freeze({ width: 544, height: 544 }),
  horizontal: Object.freeze({ width: 1046, height: 475 }),
});

/** headline: plain text or array of lines; image: {src, alt, width?, height?}. */
export function marketingCard({ size = 'square', eyebrow = '', headline = [], image, placeholder = '', id, tone = image ? 'light' : 'dark' } = {}) {
  const dimensions = MARKETING_CARD_SIZES[size];
  if (!dimensions) throw new Error(`Unknown marketing card size: ${size}`);
  if (!['light', 'dark'].includes(tone)) throw new Error(`Unknown marketing card tone: ${tone}`);
  if (image && (!image.src || typeof image.alt !== 'string')) throw new Error('Card image requires src and alt');
  const lines = (Array.isArray(headline) ? headline : [headline]).map(escape).join('<br>');
  const width = image?.width ?? dimensions.width;
  const height = image?.height ?? dimensions.height;
  const inset = image?.inset ?? 0;
  if (![width, height].every(n => Number.isFinite(n) && n > 0) || !Number.isFinite(inset) || inset < 0 || inset * 2 >= Math.min(width, height)) throw new Error('Invalid card image dimensions or inset');
  const surfaceStyle = `--card-image-width:${width};--card-image-height:${height};--card-image-inset:${inset};--card-canvas-width:${width - 2 * inset};--card-canvas-height:${height - 2 * inset}`;
  const media = image
    ? `<div class="marketing-card__artwork" style="${surfaceStyle}"><img class="marketing-card__image" src="${escape(image.src)}" alt="${escape(image.alt)}" width="${escape(width)}" height="${escape(height)}" loading="lazy" decoding="async"></div>`
    : `<div class="marketing-card__placeholder"${id ? ` data-media-slot="${escape(id)}"` : ''}><p>${escape(placeholder)}</p></div>`;
  return `<article class="lm-card marketing-card marketing-card--${size} marketing-card--${tone}${image ? ' marketing-card--has-image' : ''}">${media}<div class="lm-card__content">${eyebrow ? `<p class="lm-card__title">${escape(eyebrow)}</p>` : ''}${lines ? `<h3 class="lm-card__subtitle">${lines}</h3>` : ''}</div></article>`;
}
export const verticalCard = props => marketingCard({ ...props, size: 'vertical' });
export const squareCard = props => marketingCard({ ...props, size: 'square' });
export const horizontalCard = props => marketingCard({ ...props, size: 'horizontal' });
