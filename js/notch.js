// The display picker shares Dock's segmented control and moving capsule styling.
(() => {
  const buttons = [...document.querySelectorAll('[data-notch-display]')];
  const screens = [...document.querySelectorAll('[data-notch-screen]')];
  buttons.forEach(button => button.addEventListener('click', () => {
    buttons.forEach(other => other.setAttribute('aria-pressed', String(other === button)));
    screens.forEach(screen => { screen.hidden = screen.dataset.notchScreen !== button.dataset.notchDisplay; });
  }));
})();

// A stable wrapper keeps the page layout unchanged as Notch folds into the top center.
(() => {
  const hero = document.querySelector('.notch-intro__hero');
  const artwork = document.querySelector('.notch-intro__artwork');
  if (!hero || !artwork) return;
  const reduceMotion = matchMedia('(prefers-reduced-motion: reduce)');
  let pending = false;

  function render() {
    pending = false;
    const bounds = artwork.getBoundingClientRect();
    const headerHeight = document.querySelector('.lp-header').offsetHeight;
    const distance = Math.max(160, artwork.offsetHeight + headerHeight);
    const scrolled = Math.max(0, headerHeight - bounds.top);
    const progress = Math.min(1, scrolled / distance);
    const eased = progress * progress * (3 - 2 * progress);
    if (reduceMotion.matches) {
      hero.style.transform = '';
      hero.style.opacity = '';
      hero.style.visibility = '';
      document.body.classList.toggle('notch-hero-visible', bounds.bottom > 0 && bounds.top < innerHeight);
      return;
    }
    // Compensate part of the page movement while drawing the image up into a tiny capsule.
    const pixelRatio = window.devicePixelRatio || 1;
    const offset = Math.round(Math.min(Math.min(scrolled, distance) * .55, artwork.offsetHeight * .98 * eased) * pixelRatio) / pixelRatio;
    hero.style.transform = `translate3d(0, ${offset}px, 0) scale3d(${1 - .96 * eased}, ${1 - .98 * eased}, 1)`;
    hero.style.visibility = progress >= 1 ? 'hidden' : 'visible';
    hero.style.opacity = String(1 - Math.max(0, (progress - .45) / .55));
    document.body.classList.toggle('notch-hero-visible', progress < 1 && bounds.top < innerHeight);
  }
  function requestRender() {
    if (!pending) { pending = true; requestAnimationFrame(render); }
  }
  addEventListener('scroll', requestRender, { passive: true });
  addEventListener('resize', requestRender);
  hero.addEventListener('load', requestRender);
  reduceMotion.addEventListener('change', requestRender);
  render();
})();
