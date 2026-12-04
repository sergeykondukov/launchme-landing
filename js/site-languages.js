/* Progressive enhancement only: never redirects or touches checkout/authentication. */
(() => {
  const SUGGESTION = {"de": ["Diese Seite ist auch verfügbar in:", "Schließen"], "es": ["Esta página también está disponible en:", "Cerrar"], "pt-BR": ["Esta página também está disponível em:", "Fechar"], "pt-PT": ["Esta página também está disponível em:", "Fechar"], "tr": ["Bu sayfa şu dilde de mevcut:", "Kapat"], "fr": ["Cette page est aussi disponible en :", "Fermer"], "ko": ["이 페이지는 다음 언어로도 볼 수 있습니다:", "닫기"], "zh-Hans": ["此页面还提供以下语言版本：", "关闭"], "ja": ["このページは次の言語でもご覧いただけます:", "閉じる"], "hi": ["यह पेज इस भाषा में भी उपलब्ध है:", "बंद करें"], "ru": ["Эта страница также доступна на языке:", "Закрыть"], "it": ["Questa pagina è disponibile anche in:", "Chiudi"], "vi": ["Trang này cũng có sẵn bằng:", "Đóng"], "id": ["Halaman ini juga tersedia dalam:", "Tutup"], "uk": ["Ця сторінка також доступна мовою:", "Закрити"], "fil": ["Available rin ang page na ito sa:", "Isara"], "pl": ["Ta strona jest dostępna także w języku:", "Zamknij"]};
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
    suggest(preferred);
  }

  // Non-blocking suggestion: never redirects, never changes the page language by itself.
  function suggest(link) {
    const target = link.dataset.siteLanguage;
    const text = SUGGESTION[target];
    if (!text) return;
    try { if (localStorage.getItem('launchme-locale-suggestion-dismissed') === '1') return; } catch (_) { /* storage optional */ }
    const bar = document.createElement('div');
    bar.className = 'site-language-suggestion';
    bar.setAttribute('role', 'region');
    bar.setAttribute('lang', link.getAttribute('lang') || target);
    bar.setAttribute('aria-label', text[0]);
    const label = document.createElement('span');
    label.textContent = text[0];
    const go = document.createElement('a');
    go.href = link.href;
    go.textContent = link.textContent.trim() || target;
    go.setAttribute('hreflang', target);
    go.addEventListener('click', () => {
      try { localStorage.setItem('launchme-site-language', target); } catch (_) { /* storage optional */ }
      if (typeof window.gtag === 'function') {
        window.gtag('event', 'locale_suggestion_accepted', { previous_language: current, target_language: target });
      }
    });
    const close = document.createElement('button');
    close.type = 'button';
    close.textContent = '\u00d7';
    close.setAttribute('aria-label', text[1]);
    close.addEventListener('click', () => {
      try { localStorage.setItem('launchme-locale-suggestion-dismissed', '1'); } catch (_) { /* storage optional */ }
      bar.remove();
    });
    const accept = document.createElement('button');
    accept.type = 'button';
    accept.className = 'site-language-suggestion__accept';
    accept.textContent = '\u2713';
    accept.setAttribute('aria-label', text[0] + ' ' + go.textContent);
    accept.addEventListener('click', () => go.click());
    bar.append(label, go, accept, close);
    document.body.appendChild(bar);
    // Sit flush against the fixed header, whatever its height on this page.
    const header = document.querySelector('header');
    // The header slides away on scroll: follow its visible bottom edge frame by frame
    // (never above the top of the screen), so the strip rises with it and returns with it.
    let lastTop = null;
    const place = () => {
      // Tuck 1px under the header (it sits above the strip) so fractional pixels never leave a gap.
      const top = header ? Math.max(0, Math.floor(header.getBoundingClientRect().bottom) - 1) : 0;
      if (top !== lastTop) { bar.style.top = top + 'px'; lastTop = top; }
      if (bar.isConnected) requestAnimationFrame(place);
    };
    place();
    if (typeof window.gtag === 'function') {
      window.gtag('event', 'locale_suggestion_shown', { previous_language: current, target_language: target });
    }
  }
})();
