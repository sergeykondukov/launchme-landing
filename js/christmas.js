(() => {
  const hero = document.querySelector('.xmas');
  if (!hero || document.body.dataset.season !== 'christmas') return;
  const button = hero.querySelector('.xmas__code');
  const status = hero.querySelector('.xmas__status');
  let resetTimer;
  button.addEventListener('click', async () => {
    try {
      if (!navigator.clipboard?.writeText) throw new Error('Clipboard unavailable');
      await navigator.clipboard.writeText('XMAS40');
      button.classList.add('is-copied');
      status.textContent = 'Copied! Your Christmas treat is ready.';
      button.setAttribute('aria-label', 'Discount code XMAS40 copied. Copy again');
      clearTimeout(resetTimer);
      resetTimer = setTimeout(() => {
        button.classList.remove('is-copied');
        status.textContent = 'Click to copy · Use the code on checkout';
        button.setAttribute('aria-label', 'Copy discount code XMAS40');
      }, 3000);
    } catch {
      const selection = window.getSelection();
      const range = document.createRange();
      range.selectNodeContents(hero.querySelector('.xmas__code-value'));
      selection.removeAllRanges();
      selection.addRange(range);
      status.textContent = 'Select XMAS40 and copy to use at checkout.';
    }
  });

  function createSnow(surface, canvas) {
  const ctx = canvas.getContext('2d');
  if (!ctx) return;
  const reduced = matchMedia('(prefers-reduced-motion: reduce)');
  let width, height, flakes = [], frame = 0, last = 0, visible = false;
  let wind = 0, targetWind = 0, pointer = { x: -1000, y: -1000 };
  // Pre-render soft bokeh once; avoid per-particle canvas blur every frame.
  const sprites = [0, 1, 2].map(layer => {
    const sprite = document.createElement('canvas');
    sprite.width = sprite.height = 64;
    const paint = sprite.getContext('2d');
    const glow = paint.createRadialGradient(32, 32, 0, 32, 32, 32);
    glow.addColorStop(0, 'rgba(239,247,255,1)');
    glow.addColorStop(layer === 1 ? .55 : .12, 'rgba(228,241,255,.65)');
    glow.addColorStop(1, 'rgba(228,241,255,0)');
    paint.fillStyle = glow;
    paint.fillRect(0, 0, 64, 64);
    return sprite;
  });
  function resize() {
    width = surface.clientWidth; height = surface.clientHeight;
    const ratio = Math.min(devicePixelRatio || 1, 2);
    canvas.width = Math.round(width * ratio); canvas.height = Math.round(height * ratio);
    ctx.setTransform(ratio, 0, 0, ratio, 0, 0);
    flakes = Array.from({ length: Math.min(650, Math.round(width * height / 1900)) }, () => {
      const layer = Math.random() < .15 ? 2 : Math.random() < .5 ? 1 : 0;
      return { x: Math.random() * width, y: Math.random() * height, layer,
        radius: layer === 2 ? 9 + Math.random() * 15 : layer === 1 ? 1.5 + Math.random() * 3 : 2 + Math.random() * 4,
        speed: [12, 26, 46][layer] + Math.random() * 18,
        alpha: [.28, .75, .22][layer] * (.4 + Math.random() * .6), phase: Math.random() * Math.PI * 2 };
    });
    if (reduced.matches || !visible) draw(0);
  }
  function draw(delta) {
    ctx.clearRect(0, 0, width, height);
    wind += (targetWind - wind) * Math.min(1, delta * 5);
    for (const flake of flakes) {
      const depth = (flake.layer + 1) / 3;
      const dx = flake.x - pointer.x, dy = flake.y - pointer.y;
      const distance = Math.hypot(dx, dy);
      const gust = distance < 320 ? (1 - distance / 320) ** 2 * 220 * depth : 0;
      flake.x += (wind * depth + Math.sin(flake.phase) * 8 + gust * (dx / (distance || 1))) * delta;
      flake.y += (flake.speed + gust * .55 * (dy / (distance || 1))) * delta;
      flake.phase += delta * .45;
      if (flake.y < -30) flake.y = height + 30;
      if (flake.y > height + 30) { flake.y = -30; flake.x = Math.random() * width; }
      if (flake.x > width + 30) flake.x = -30;
      if (flake.x < -30) flake.x = width + 30;
      ctx.globalAlpha = flake.alpha;
      ctx.drawImage(sprites[flake.layer], flake.x - flake.radius, flake.y - flake.radius, flake.radius * 2, flake.radius * 2);
    }
    ctx.globalAlpha = 1;
  }
  function tick(time) {
    draw(last ? Math.min((time - last) / 1000, .05) : 0);
    last = time;
    frame = requestAnimationFrame(tick);
  }
  function sync() {
    cancelAnimationFrame(frame); last = 0;
    if (visible && !document.hidden && !reduced.matches) frame = requestAnimationFrame(tick);
    else draw(0);
  }
  surface.addEventListener('pointermove', event => {
    if (event.pointerType === 'touch') return;
    const box = surface.getBoundingClientRect();
    const x = event.clientX - box.left;
    // The sweep adds a gust in the direction of movement, then settles.
    const sweep = pointer.x < 0 ? 0 : Math.max(-90, Math.min(90, (x - pointer.x) * 4));
    pointer = { x, y: event.clientY - box.top };
    targetWind = (pointer.x / width - .5) * 180 + sweep;
  }, { passive: true });
  surface.addEventListener('pointerleave', () => { targetWind = 0; pointer = { x: -1000, y: -1000 }; });
  new ResizeObserver(resize).observe(surface);
  new IntersectionObserver(entries => { visible = entries[0].isIntersecting; sync(); }).observe(surface);
  document.addEventListener('visibilitychange', sync);
  reduced.addEventListener('change', sync);
  resize();
  }
  createSnow(hero, hero.querySelector('canvas'));
  const header = document.querySelector('.lp-header');
  if (header) {
    const snow = document.createElement('canvas');
    snow.className = 'xmas-header-snow';
    snow.setAttribute('aria-hidden', 'true');
    header.prepend(snow);
    createSnow(header, snow);
  }
})();
