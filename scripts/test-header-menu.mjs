import assert from 'node:assert/strict';
import fs from 'node:fs';
import vm from 'node:vm';

const listeners = () => ({
  handlers: {},
  addEventListener(name, callback) { (this.handlers[name] ||= []).push(callback); },
  emit(name, event = {}) { for (const callback of this.handlers[name] || []) callback(event); }
});
const classes = new Set();
const toggle = { ...listeners(), dataset: {}, attributes: {},
  setAttribute(name, value) { this.attributes[name] = value; }, focus() {} };
const link = listeners();
const nav = { querySelectorAll: () => [link] };
const header = { ...listeners(),
  querySelector: selector => selector === '.lp-nav-toggle' ? toggle : nav,
  contains: target => [toggle, nav, link].includes(target),
  classList: {
    toggle(name) { if (classes.has(name)) { classes.delete(name); return false; } classes.add(name); return true; },
    remove: name => classes.delete(name), contains: name => classes.has(name)
  }
};
const document = { ...listeners(), querySelector: () => header };
const context = vm.createContext({ document, window: { matchMedia: () => listeners() } });
const source = fs.readFileSync(new URL('../js/header-menu.js', import.meta.url), 'utf8');
vm.runInContext(source, context);
vm.runInContext(source, context);
assert.equal(toggle.handlers.click.length, 1, 'Repeated script loading must install only one click handler');
const expectOpen = value => {
  assert.equal(classes.has('is-menu-open'), value);
  assert.equal(toggle.attributes['aria-expanded'], String(value));
};
toggle.emit('click'); expectOpen(true);
toggle.emit('click'); expectOpen(false);
toggle.emit('click'); document.emit('keydown', { key: 'Escape' }); expectOpen(false);
toggle.emit('click'); link.emit('click'); expectOpen(false);
toggle.emit('click'); document.emit('click', { target: {} }); expectOpen(false);
toggle.emit('click'); header.emit('lp-header:close-menu'); expectOpen(false);
console.log('Header menu: repeated initialization, toggling, Escape, navigation, outside click, and scroll closing passed.');
