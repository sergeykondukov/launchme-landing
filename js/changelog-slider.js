(function () {
  function initSlider(root) {
    var track = root.querySelector('.release-slider-track');
    var slides = Array.prototype.slice.call(root.querySelectorAll('.release-slide'));
    var prev = root.querySelector('.release-slider-prev');
    var next = root.querySelector('.release-slider-next');
    var dots = Array.prototype.slice.call(root.querySelectorAll('.release-slider-dot'));
    if (!track || slides.length < 2) return;

    var index = 0;

    function update() {
      track.style.transform = 'translateX(' + (-index * 100) + '%)';
      if (prev) prev.disabled = index === 0;
      if (next) next.disabled = index === slides.length - 1;
      dots.forEach(function (dot, i) {
        if (i === index) dot.setAttribute('aria-current', 'true');
        else dot.removeAttribute('aria-current');
      });
    }

    function go(i, instant) {
      index = Math.max(0, Math.min(slides.length - 1, i));
      if (instant) {
        root.setAttribute('data-no-anim', '');
        update();
        // Force reflow, then re-enable transitions.
        void track.offsetWidth;
        root.removeAttribute('data-no-anim');
      } else {
        update();
      }
    }

    if (prev) prev.addEventListener('click', function () { go(index - 1); });
    if (next) next.addEventListener('click', function () { go(index + 1); });
    dots.forEach(function (dot) {
      dot.addEventListener('click', function () { go(parseInt(dot.getAttribute('data-index'), 10)); });
    });

    root.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowLeft') { go(index - 1); e.preventDefault(); }
      else if (e.key === 'ArrowRight') { go(index + 1); e.preventDefault(); }
    });

    // Touch / pointer swipe.
    var startX = null;
    var dragging = false;
    var viewport = root.querySelector('.release-slider-viewport');
    if (viewport) {
      viewport.addEventListener('pointerdown', function (e) {
        if (e.pointerType === 'mouse' && e.button !== 0) return;
        startX = e.clientX;
        dragging = true;
      });
      viewport.addEventListener('pointerup', function (e) {
        if (!dragging || startX === null) return;
        var dx = e.clientX - startX;
        if (Math.abs(dx) > 40) go(dx < 0 ? index + 1 : index - 1);
        dragging = false;
        startX = null;
      });
      viewport.addEventListener('pointercancel', function () { dragging = false; startX = null; });
    }

    // Keep position correct if the window resizes.
    window.addEventListener('resize', function () { go(index, true); });

    update();
  }

  function init() {
    Array.prototype.slice.call(document.querySelectorAll('.release-slider[data-slider]')).forEach(initSlider);
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();
})();
