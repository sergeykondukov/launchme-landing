import assert from 'node:assert/strict';
import fs from 'node:fs';
import vm from 'node:vm';

class Element {
  constructor(id = '') { this.id = id; this.children = []; this.listeners = {}; this.hidden = false; this.dataset = {}; this.classList = { toggle() {} }; }
  addEventListener(event, callback) { this.listeners[event] = callback; }
  setAttribute() {}
  get nextSibling() { const siblings = this.parentElement?.children || []; return siblings[siblings.indexOf(this) + 1] || null; }
  append(child) { this.insertBefore(child, null); }
  insertBefore(child, next) {
    if (child.parentElement) child.parentElement.children.splice(child.parentElement.children.indexOf(child), 1);
    const index = next ? this.children.indexOf(next) : this.children.length;
    this.children.splice(index, 0, child); child.parentElement = this;
  }
  closest() { for (let node = this; node; node = node.parentElement) if (node.hidden) return node; return null; }
  querySelectorAll() { return []; }
  focus() {}
}
const input = new Element(); input.value = ''; input.form = new Element();
const results = new Element(); const title = new Element();
const groups = [new Element('notch'), new Element('dock')];
function card(group, id, label, href, search) {
  const node = new Element(id); node.dataset.search = search;
  node.getAttribute = name => name === 'aria-label' ? label : null;
  node.querySelector = () => ({ getAttribute: () => href });
  group.append(node); return node;
}
const cards = [
  card(groups[0], 'notch-breaks', 'Breaks', '/features/breaks/', 'Breaks rest'),
  card(groups[1], 'dock-breaks', 'Breaks', '/features/breaks/', 'Breaks rest'),
  card(groups[1], 'dock-business', 'Business overview', '/features/paddle-widget/', 'Business revenue'),
  card(groups[1], 'dock-paddle', 'Paddle Widget', '/features/paddle-widget/', 'Business revenue'),
];
const initial = groups.map(group => group.children.map(node => node.id));
const elements = new Map([['#features-search', input], ['#features-results', results], ['#features-results-title', title]]);
const document = {
  querySelector: selector => elements.get(selector) || (elements.set(selector, new Element()), elements.get(selector)),
  querySelectorAll: selector => selector === '[data-feature-category]' ? groups : selector === '[data-feature]' ? cards : [],
};
vm.runInNewContext(fs.readFileSync(new URL('../js/features.js', import.meta.url), 'utf8'), {
  document, matchMedia: () => ({ matches: true }), window: { addEventListener() {} },
});
function search(value) { input.value = value; input.listeners.input(); }
search('break');
assert.equal(results.children.length, 1, 'A feature in two categories should appear once in search');
assert.equal(title.textContent, 'Found 1 Feature');
search('business');
assert.equal(results.children.length, 2, 'Different cards sharing a destination should remain distinct');
search('missing');
assert.equal(results.children.length, 0);
search('');
assert.deepEqual(groups.map(group => group.children.map(node => node.id)), initial, 'Clearing search restores both categories and order');
assert(groups.every(group => !group.hidden));
console.log('Feature search: duplicate removal, distinct cards, result count and category restoration passed.');
