// One playback budget for decorative media. Readiness, visibility and scroll idle are independent.
(() => {
  const states = new Map();
  const phone = matchMedia('(max-width: 767px)');
  const reduce = matchMedia('(prefers-reduced-motion: reduce)');
  let scrolling = false;
  let scrollTimer;
  let scheduled = false;
  let frame = 0;
  const idle = callback => 'requestIdleCallback' in window
    ? requestIdleCallback(callback, { timeout: 250 }) : setTimeout(callback, 60);
  const allowed = () => !document.hidden && !reduce.matches && !navigator.connection?.saveData;

  function register(video) {
    if (states.has(video)) return states.get(video);
    const state = { video, ratio: 0, wanted: false, pending: null, blocked: false, manual: false, retry: 0 };
    states.set(video, state);
    video.muted = true;
    video.defaultMuted = true;
    video.playsInline = true;
    video.controls = false;
    video.setAttribute('muted', '');
    video.setAttribute('playsinline', '');
    const card = video.closest('.dock-card, .dock-feature__media, .vi-card__media, .music-style, .music-macbook__screen');
    ['loadeddata', 'canplay'].forEach(event => video.addEventListener(event, schedule));
    video.addEventListener('playing', () => {
      state.blocked = false;
      state.retry = 0;
      const reveal = () => { if (!video.paused) card?.classList.add('is-video-ready'); };
      if (video.requestVideoFrameCallback) video.requestVideoFrameCallback(reveal);
      else requestAnimationFrame(reveal);
    });
    ['emptied', 'error'].forEach(event => video.addEventListener(event, () => card?.classList.remove('is-video-ready')));
    return state;
  }
  function warm(video) {
    register(video);
    if (!allowed()) return;
    const sources = [...video.querySelectorAll('source[data-src]')];
    if (!sources.length) return;
    sources.forEach(source => { source.src = source.dataset.src; source.removeAttribute('data-src'); });
    video.preload = 'auto';
    video.load();
  }
  function reconcile() {
    scheduled = false;
    const eligible = [...states.values()].filter(state => state.ratio >= .2 && !state.video.error
      && !state.blocked && !document.hidden && (state.manual || allowed()));
    eligible.sort((a, b) => Number(b.manual) - Number(a.manual) || b.ratio - a.ratio);
    const selected = new Set(eligible.slice(0, phone.matches ? 1 : 2));
    states.forEach(state => {
      const video = state.video;
      state.wanted = selected.has(state);
      if (!state.wanted) {
        if (!video.paused) video.pause();
        return;
      }
      warm(video);
      if (scrolling || video.readyState < 3 || !video.paused || state.pending) return;
      const token = {};
      state.pending = token;
      video.muted = true;
      video.defaultMuted = true;
      video.playsInline = true;
      video.play().then(() => {
        if (state.pending === token && !state.wanted) video.pause();
      }).catch(error => {
        if (state.pending !== token) return;
        if (error.name === 'NotAllowedError') {
          state.blocked = true;
          video.dispatchEvent(new CustomEvent('media:autoplay-blocked', { bubbles: true }));
          schedule(); // A blocked video must not occupy another video's playback slot.
        } else if (error.name === 'AbortError' && state.retry++ < 1) {
          schedule();
        }
      }).finally(() => { if (state.pending === token) state.pending = null; });
    });
  }
  function schedule() {
    if (scheduled) return;
    scheduled = true;
    idle(reconcile);
  }
  function setVisibility(video, ratio) {
    const state = register(video);
    state.ratio = ratio;
    if (ratio < .2) state.manual = false;
    schedule();
  }
  // Scroll only delays new starts; media already playing stays smooth while in view.
  document.addEventListener('scroll', () => {
    scrolling = true;
    clearTimeout(scrollTimer);
    scrollTimer = setTimeout(() => { scrolling = false; schedule(); }, 160);
  }, { capture: true, passive: true });
  document.addEventListener('media:manual-play', event => {
    if (!(event.target instanceof HTMLVideoElement)) return;
    const state = register(event.target);
    state.manual = true;
    state.blocked = false;
    state.ratio = Math.max(.2, state.ratio);
    // Honor a direct click synchronously and free a decoder before the button calls play().
    states.forEach(other => { if (other !== state && !other.video.paused) other.video.pause(); });
    schedule();
  });
  function resume() {
    if (!document.hidden) states.forEach(state => { state.pending = null; state.retry = 0; });
    schedule();
  }
  document.addEventListener('visibilitychange', resume);
  window.addEventListener('pageshow', resume);
  window.addEventListener('focus', resume);
  phone.addEventListener('change', schedule);
  reduce.addEventListener('change', schedule);
  window.LaunchMeVideoPlayback = { register, warm, setVisibility };

  const videos = [...document.querySelectorAll('[data-dock-video]')];
  if ('IntersectionObserver' in window) {
    const preload = new IntersectionObserver(entries => {
      entries.forEach(entry => { if (entry.isIntersecting) warm(entry.target); });
    }, { rootMargin: '400px' });
    const visibility = new IntersectionObserver(entries => {
      entries.forEach(entry => setVisibility(entry.target, entry.intersectionRatio));
    }, { threshold: [0, .1, .2, .35, .5, .75, 1] });
    videos.forEach(video => { register(video); preload.observe(video); visibility.observe(video); });
  } else {
    // Read geometry on scroll when intersection observation is unavailable.
    function measure() {
      frame = 0;
      videos.forEach(video => {
        const r = video.getBoundingClientRect();
        const area = Math.max(0, Math.min(innerWidth, r.right) - Math.max(0, r.left))
          * Math.max(0, Math.min(innerHeight, r.bottom) - Math.max(0, r.top));
        setVisibility(video, area / Math.max(1, r.width * r.height));
      });
    }
    document.addEventListener('scroll', () => { if (!frame) frame = requestAnimationFrame(measure); }, { passive: true });
    window.addEventListener('resize', measure);
    measure();
  }
})();
