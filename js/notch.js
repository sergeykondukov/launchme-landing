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

// Pocket slides crossfade without scaling or shifting.
(() => {
  const root = document.querySelector('.notch-page .dock-workflow');
  if (!root || !Element.prototype.animate) return;
  const scenes = [...root.querySelectorAll('[data-workflow-scene]')];
  const reduceMotion = matchMedia('(prefers-reduced-motion: reduce)');
  const running = new Map();
  root.classList.add('has-pocket-motion');

  function clear() {
    running.forEach(animation => animation.cancel());
    running.clear();
    scenes.forEach(scene => { scene.style.zIndex = ''; scene.style.willChange = ''; });
  }
  root.addEventListener('workflow:change', ({ detail }) => {
    const outgoing = scenes.find(scene => scene.dataset.workflowScene === detail.previous);
    const incoming = scenes.find(scene => scene.dataset.workflowScene === detail.next);
    if (!outgoing || !incoming) return;
    // Capture the current visual state before canceling an interrupted transition.
    const states = new Map(scenes.map(scene => {
      const style = getComputedStyle(scene);
      return [scene, { opacity: style.opacity, transform: style.transform }];
    }));
    clear();
    if (reduceMotion.matches) return;
    outgoing.style.zIndex = '1';
    incoming.style.zIndex = '2';
    [outgoing, incoming].forEach(scene => { scene.style.willChange = 'transform, opacity'; });
    const incomingState = states.get(incoming);
    const visibleIncoming = Number(incomingState.opacity) > .01;
    const options = { duration: 780, easing: 'cubic-bezier(.22,.61,.36,1)', fill: 'both' };
    const exit = outgoing.animate([
      states.get(outgoing),
      { opacity: 0, transform: 'translate3d(0, 0, 0) scale(1)' }
    ], options);
    const enter = incoming.animate([
      visibleIncoming ? incomingState : { opacity: 0, transform: 'translate3d(0, 0, 0) scale(1)' },
      { opacity: 1, transform: 'translate3d(0, 0, 0) scale(1)' }
    ], options);
    running.set(outgoing, exit);
    running.set(incoming, enter);
    enter.onfinish = () => { if (running.get(incoming) === enter) clear(); };
  });
  reduceMotion.addEventListener('change', clear);
})();

// iMac colors, in the same order as the segmented control.
(() => {
  const root = document.querySelector('.notch-imac');
  if (!root) return;
  const buttons = [...root.querySelectorAll('[data-imac-color]')];
  const panels = [...root.querySelectorAll('[data-imac-panel]')];
  buttons.forEach(button => button.addEventListener('click', () => {
    buttons.forEach(other => other.setAttribute('aria-pressed', String(other === button)));
    panels.forEach(panel => {
      const selected = panel.dataset.imacPanel === button.dataset.imacColor;
      panel.classList.toggle('is-active', selected);
      panel.setAttribute('aria-hidden', String(!selected));
    });
  }));
})();
