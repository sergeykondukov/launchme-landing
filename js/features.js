(() => {
  const input = document.querySelector('#features-search');
  if (!input) return;
  const reduceMotion = matchMedia('(prefers-reduced-motion: reduce)');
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
      const seen = new Set();
      const found = cards.filter(card => {
        if (!terms.every(term => searchable.get(card).includes(term))) return false;
        const link = card.querySelector('.features-card__link');
        const key = link ? `${card.getAttribute('aria-label')}|${link.getAttribute('href')}` : card.id;
        if (seen.has(key)) return false;
        seen.add(key);
        return true;
      });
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

  // Softer, longer eased scrolling for the category jump-links and the back-to-top control.
  const headerOffset = 96;
  const easeInOut = t => (t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2);
  function smoothScrollTo(targetY) {
    const startY = window.scrollY;
    const distance = targetY - startY;
    if (reduceMotion.matches || Math.abs(distance) < 4) { window.scrollTo(0, targetY); return; }
    const root = document.documentElement;
    const previousBehavior = root.style.scrollBehavior;
    root.style.scrollBehavior = 'auto';
    const duration = Math.min(900, Math.max(450, Math.abs(distance) * 0.5));
    let start = null;
    function step(timestamp) {
      if (start === null) start = timestamp;
      const progress = Math.min(1, (timestamp - start) / duration);
      window.scrollTo(0, startY + distance * easeInOut(progress));
      if (progress < 1) requestAnimationFrame(step);
      else root.style.scrollBehavior = previousBehavior;
    }
    requestAnimationFrame(step);
  }
  document.querySelectorAll('.features-category-nav__inner a[href*="#"]').forEach(link => {
    link.addEventListener('click', event => {
      const id = (link.getAttribute('href') || '').split('#')[1];
      const target = id && document.getElementById(id);
      if (!target) return;
      event.preventDefault();
      const top = target.getBoundingClientRect().top + window.scrollY - headerOffset;
      smoothScrollTo(Math.max(0, top));
      history.replaceState(null, '', '#' + id);
    });
  });
  const backToTop = document.querySelector('.features-back-to-top');
  if (backToTop) {
    backToTop.addEventListener('click', event => {
      event.preventDefault();
      smoothScrollTo(0);
      history.replaceState(null, '', location.pathname + location.search);
    });
  }
})();
