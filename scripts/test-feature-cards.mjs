import assert from 'node:assert/strict';
import fs from 'node:fs';
import test from 'node:test';
import { sourceCardMarkup } from './feature-card-markup.mjs';
import { categories } from './features-catalog.mjs';

test('adding AI cards leaves launcher card indexes unchanged', () => {
  const first = '<article class="lm-card"><h3>Folders</h3></article>';
  const last = '<article class="lm-card"><h3>Custom icons</h3></article>';
  const ai = '<!-- HOME AI START --><section><article class="lm-card"><h3>AskAI</h3></article></section><!-- HOME AI END -->';
  assert.deepEqual(sourceCardMarkup(first + ai + last), sourceCardMarkup(first + last));
});

test('real launcher catalog uses only launcher cards from the home page', () => {
  const launcher = categories.find(category => category.id === 'launcher');
  const html = fs.readFileSync(new URL('../index.html', import.meta.url), 'utf8');
  const cards = sourceCardMarkup(html);
  assert.equal(cards.length, launcher.cards.length);
  assert.ok(cards[launcher.cards.find(card => card.id === 'custom-icons').index].includes('/images/custom-icons.png'));
  assert.ok(cards[launcher.cards.find(card => card.id === 'folder-styles').index].includes('/images/custom-folders.png'));
});
