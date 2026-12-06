(() => {
  const reduceMotion = matchMedia('(prefers-reduced-motion: reduce)');
  document.querySelectorAll('[data-feature-carousel]').forEach(section => {
    const track = section.querySelector('[data-carousel-track]');
    const previous = section.querySelector('[data-carousel-prev]');
    const next = section.querySelector('[data-carousel-next]');
    function sync() {
      previous.disabled = track.scrollLeft < 2;
      next.disabled = track.scrollLeft >= track.scrollWidth - track.clientWidth - 2;
    }
    function move(direction) {
      const slides = [...track.children];
      const inset = parseFloat(getComputedStyle(track).paddingLeft) || 0;
      const origin = track.getBoundingClientRect().left + inset;
      let index = 0;
      let distance = Infinity;
      slides.forEach((slide, i) => {
        const delta = Math.abs(slide.getBoundingClientRect().left - origin);
        if (delta < distance) { index = i; distance = delta; }
      });
      const target = slides[Math.max(0, Math.min(slides.length - 1, index + direction))];
      track.scrollTo({ left: track.scrollLeft + target.getBoundingClientRect().left - origin, behavior: reduceMotion.matches ? 'instant' : 'smooth' });
    }
    previous.addEventListener('click', () => move(-1));
    next.addEventListener('click', () => move(1));
    track.addEventListener('scroll', sync, { passive: true });
    window.addEventListener('resize', sync);
    sync();
  });
  const video = document.querySelector('.feature-device__video:not([hidden])');
  const toggle = document.querySelector('[data-video-toggle]');
  if (video && toggle) {
    video.addEventListener('play', () => { toggle.textContent = 'Pause preview'; toggle.setAttribute('aria-label', 'Pause screen recording'); });
    video.addEventListener('pause', () => { toggle.textContent = 'Play preview'; toggle.setAttribute('aria-label', 'Play screen recording'); });
    toggle.addEventListener('click', () => {
      if (!video.paused) { video.pause(); window.LaunchMeVideoPlayback?.setVisibility(video, 0); return; }
      video.querySelectorAll('source[data-src]').forEach(source => { source.src = source.dataset.src; source.removeAttribute('data-src'); });
      if (!video.currentSrc) video.load();
      video.dispatchEvent(new CustomEvent('media:manual-play', { bubbles: true }));
      video.play().catch(() => { toggle.textContent = 'Play preview'; });
    });
  }
})();
