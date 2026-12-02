/* Progressive enhancement only: never redirects or touches checkout/authentication. */
(() => {
  const links = [...document.querySelectorAll('[data-site-language]')];
  if (!links.length) return;
  let saved;
  try { saved = localStorage.getItem('launchme-site-language'); } catch (_) { /* storage optional */ }
  const current = document.documentElement.lang;
  for (const link of links) {
    const url = new URL(link.getAttribute('href'), window.location.origin);
    url.search = window.location.search;
    url.hash = window.location.hash;
    link.href = url.href;
    link.addEventListener('click', () => {
      try { localStorage.setItem('launchme-site-language', link.dataset.siteLanguage); } catch (_) { /* storage optional */ }
      if (typeof window.gtag === 'function') {
        window.gtag('event', 'language_switch', { previous_language: current, target_language: link.dataset.siteLanguage });
      }
    });
  }
  const pickers = [...document.querySelectorAll('[data-language-picker]')];
  document.addEventListener('click', event => {
    for (const picker of pickers) if (!picker.contains(event.target)) picker.open = false;
  });
  document.addEventListener('keydown', event => {
    if (event.key !== 'Escape') return;
    for (const picker of pickers) if (picker.open) {
      picker.open = false;
      picker.querySelector('summary')?.focus();
    }
  });
  // An explicit language URL always wins. Suggest a published alternative on English only.
  if (current !== 'en') return;
  const preferences = saved ? [saved] : (navigator.languages || [navigator.language]);
  let preferred;
  for (const preference of preferences) {
    const code = (preference || '').toLowerCase();
    preferred = links.find(link => link.dataset.siteLanguage.toLowerCase() === code);
    if (!preferred) preferred = links.find(link => link.dataset.siteLanguage.toLowerCase().split('-')[0] === code.split('-')[0]);
    if (preferred) break;
  }
  if (preferred && preferred.dataset.siteLanguage !== 'en') {
    preferred.classList.add('site-language-preferred');
  }
})();
