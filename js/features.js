(() => {
  const input = document.querySelector('#features-search');
  if (!input) return;
  const categories = [...document.querySelectorAll('[data-feature-category]')];
  const cards = [...document.querySelectorAll('[data-feature]')];
  const homes = new Map(cards.map(card => [card, { parent: card.parentElement, next: card.nextSibling }]));
  const results = document.querySelector('#features-results');
  const title = document.querySelector('#features-results-title');
  const empty = document.querySelector('#features-empty');
  const clear = document.querySelector('.features-search__clear');
  const categoryNav = document.querySelector('[data-category-nav]');
  const normalize = text => text.normalize('NFKD').replace(/[\u0300-\u036f]/g, '').toLowerCase();
  const searchable = new Map(cards.map(card => [card, normalize(card.dataset.search)]));
  let searching = false;

  function restore() {
    // Reverse order keeps original sibling positions without cloning IDs or videos.
    [...cards].reverse().forEach(card => {
      const home = homes.get(card);
      home.parent.insertBefore(card, home.next);
      card.hidden = false;
    });
  }
  function filter() {
    const terms = normalize(input.value.trim()).split(/\s+/).filter(Boolean);
    const active = terms.length > 0;
    categoryNav.classList.toggle('is-searching', active);
    categoryNav.inert = active;
    categoryNav.setAttribute('aria-hidden', String(active));
    clear.hidden = !input.value;
    if (searching) restore();
    categories.forEach(category => { category.hidden = active; });
    results.hidden = !active;
    title.hidden = !active;
    empty.hidden = true;
    if (active) {
      const found = cards.filter(card => terms.every(term => searchable.get(card).includes(term)));
      found.forEach(card => results.append(card));
      title.textContent = `Found ${found.length} ${found.length === 1 ? 'Feature' : 'Features'}`;
      empty.hidden = found.length !== 0;
    } else {
      title.textContent = '';
    }
    searching = active;
    // Immediately release playback slots held by cards hidden by search.
    cards.forEach(card => {
      if (card.closest('[hidden]')) card.querySelectorAll('video').forEach(video => {
        window.LaunchMeVideoPlayback?.setVisibility(video, 0);
      });
    });
  }
  function reset() { input.value = ''; filter(); input.focus(); }
  input.addEventListener('input', filter);
  input.addEventListener('keydown', event => {
    if (event.key === 'Escape') { event.preventDefault(); reset(); }
  });
  input.form.addEventListener('submit', event => { event.preventDefault(); filter(); });
  clear.addEventListener('click', reset);
  document.querySelector('[data-clear-search]').addEventListener('click', reset);
  // Restore values kept by the browser on back/forward navigation.
  window.addEventListener('pageshow', filter);
  filter();
})();
