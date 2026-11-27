// Safari does not expose Low Power Mode. Offer manual playback only after autoplay denial.
(() => {
  const states = new WeakMap();
  document.addEventListener('media:autoplay-blocked', event => {
    const video = event.target;
    if (!(video instanceof HTMLVideoElement)) return;
    let state = states.get(video);
    if (!state) {
      const host = video.closest('.dock-card, .dock-feature__media, .vi-card__media, .music-card, .music-style, .music-macbook__screen') || video.parentElement;
      host.classList.add('video-play-fallback-host');
      const button = document.createElement('button');
      button.type = 'button';
      button.className = 'video-play-fallback';
      button.setAttribute('aria-label', 'Play animation');
      button.title = 'Play animation';
      button.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5.5v13L19 12Z" fill="currentColor"/></svg>';
      state = { button, timer: null };
      states.set(video, state);
      function position() {
        const frame = host.getBoundingClientRect();
        const media = video.getBoundingClientRect();
        const scaleX = frame.width / host.offsetWidth || 1;
        const scaleY = frame.height / host.offsetHeight || 1;
        button.style.left = ((media.left - frame.left + media.width / 2) / scaleX) + 'px';
        button.style.top = ((media.top - frame.top + media.height / 2) / scaleY) + 'px';
      }
      function confirmPlayback() {
        clearTimeout(state.timer);
        const start = video.currentTime;
        // Safari may emit playing then immediately pause under Low Power Mode.
        // Hide only after the playback clock actually advances and remains unpaused.
        state.timer = setTimeout(() => {
          button.hidden = !video.paused && video.currentTime !== start;
        }, 350);
      }
      button.addEventListener('click', () => {
        video.dispatchEvent(new CustomEvent('media:manual-play', { bubbles: true }));
        video.muted = true;
        video.playsInline = true;
        video.play().then(confirmPlayback).catch(() => { button.hidden = false; });
      });
      video.addEventListener('playing', confirmPlayback);
      video.addEventListener('pause', () => {
        clearTimeout(state.timer);
        button.hidden = false;
      });
      host.append(button);
      position();
      video.addEventListener('loadedmetadata', position);
      if ('ResizeObserver' in window) {
        const observer = new ResizeObserver(position);
        observer.observe(host);
        observer.observe(video);
      } else window.addEventListener('resize', position);
    }
    state.button.hidden = false;
  });
})();
