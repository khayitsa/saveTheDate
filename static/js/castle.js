// The castle walk: sections rise in as you reach them, the side pillars
// appear once you step past the cover, and the ivy on them drifts as you scroll.
(function () {
  const root = document.documentElement;
  const items = document.querySelectorAll('.reveal');
  const still = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  if (still || !('IntersectionObserver' in window)) {
    items.forEach(el => el.classList.add('seen'));
  } else {
    const io = new IntersectionObserver(entries => {
      entries.forEach(e => {
        if (e.isIntersecting) { e.target.classList.add('seen'); io.unobserve(e.target); }
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.12 });
    items.forEach(el => io.observe(el));
  }

  // Pillars: shown once most of the cover has scrolled away.
  const top = document.getElementById('top');
  if (top && 'IntersectionObserver' in window) {
    new IntersectionObserver(([e]) => {
      document.body.classList.toggle('inside', e.intersectionRatio < 0.4);
    }, { threshold: [0, 0.2, 0.4, 0.6, 1] }).observe(top);
  }

  // Ivy drift on the pillars.
  if (!still) {
    let ticking = false;
    window.addEventListener('scroll', () => {
      if (ticking) return;
      ticking = true;
      requestAnimationFrame(() => {
        root.style.setProperty('--sy', (window.scrollY * 0.35).toFixed(1) + 'px');
        ticking = false;
      });
    }, { passive: true });
  }
})();
