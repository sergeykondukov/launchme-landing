import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import vm from 'node:vm';

function exercise(source) {
  const storage = new Map();
  const appended = [];
  let reloads = 0;
  class Element {
    constructor() { this.listeners = {}; this.nodes = new Map(); this.dataset = {}; this.hidden = false; }
    setAttribute() {}
    appendChild(element) { appended.push(element); }
    addEventListener(type, callback) { this.listeners[type] = callback; }
    querySelector(selector) {
      if (!this.nodes.has(selector)) this.nodes.set(selector, new Element());
      return this.nodes.get(selector);
    }
    focus() {}
  }
  const body = new Element();
  const document = {
    body, head: new Element(), cookie: '', currentScript: { dataset: {} },
    createElement: () => new Element(), querySelector: () => null, addEventListener() {},
  };
  const window = { addEventListener() {}, matchMedia: () => ({ matches: true }) };
  const context = {
    window, document, localStorage: { getItem: key => storage.get(key) ?? null, setItem: (key, value) => storage.set(key, value) },
    location: { hostname: 'localhost', reload: () => reloads++ }, Date, Number, JSON,
  };
  vm.runInNewContext(source, context);
  const banner = appended.find(element => element.className === 'cookie-banner');
  assert.ok(banner, 'Consent banner should be created');
  assert.equal(banner.hidden, false);
  assert.equal(appended.filter(e => e.src).length, 0, 'No analytics before choice');
  banner.querySelector('[data-consent-reject]').listeners.click();
  assert.equal(JSON.parse(storage.get('launchme-cookie-consent')).analytics, false);
  assert.equal(banner.hidden, true);
  assert.equal(appended.filter(e => e.src).length, 0, 'Reject must not load analytics');
  window.launchMeCookieConsent.open();
  assert.equal(banner.hidden, false);
  banner.querySelector('[data-consent-accept]').listeners.click();
  assert.equal(JSON.parse(storage.get('launchme-cookie-consent')).analytics, true);
  assert.equal(appended.filter(e => /googletagmanager/.test(e.src)).length, 1);
  window.launchMeCookieConsent.open();
  banner.querySelector('[data-consent-reject]').listeners.click();
  assert.equal(JSON.parse(storage.get('launchme-cookie-consent')).analytics, false);
  assert.equal(window['ga-disable-G-0FCPNZRQH0'], true);
  assert.equal(reloads, 1, 'Withdrawal reload must stop loaded analytics');
}
for (const file of process.argv.slice(2)) exercise(readFileSync(file, 'utf8'));
console.log(`Consent behavior verified for ${process.argv.length - 2} scripts.`);
