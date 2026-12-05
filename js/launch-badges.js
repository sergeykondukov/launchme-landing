(() => {
    const list = document.querySelector('.launch-badges__list');
    if (!list) return;
    const carousel = list.parentElement;
    const previous = carousel.querySelector('.launch-badges__arrow--previous');
    const next = carousel.querySelector('.launch-badges__arrow--next');
    const update = () => {
        const overflowing = list.scrollWidth > list.clientWidth + 1;
        carousel.classList.toggle('is-overflowing', overflowing);
        previous.hidden = next.hidden = !overflowing;
        previous.disabled = list.scrollLeft <= 1;
        next.disabled = list.scrollLeft + list.clientWidth >= list.scrollWidth - 1;
    };
    const move = (direction) => list.scrollBy({
        left: direction * Math.max(240, list.clientWidth * 0.8),
        behavior: window.matchMedia('(prefers-reduced-motion: reduce)').matches ? 'instant' : 'smooth'
    });
    previous.addEventListener('click', () => move(-1));
    next.addEventListener('click', () => move(1));
    list.addEventListener('scroll', update, { passive: true });
    new ResizeObserver(update).observe(list);
    update();
})();
