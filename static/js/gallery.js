(function () {
  const g = document.getElementById('g');
  const lb = document.getElementById('lb');
  if (!g || !lb) return;

  const li = lb.querySelector('img');
  const buttons = Array.from(g.querySelectorAll('button'));
  const full = buttons.map(b => b.dataset.full);
  let cur = 0;

  // Fade each photo in once it has loaded.
  buttons.forEach((b, i) => {
    const im = b.querySelector('img');
    if (im.complete) im.classList.add('in');
    else im.addEventListener('load', () => im.classList.add('in'));
    b.addEventListener('click', () => show(i));
  });

  function show(i) {
    cur = (i + full.length) % full.length;
    li.src = full[cur];
    lb.classList.add('open');
    document.body.style.overflow = 'hidden';
    new Image().src = full[(cur + 1) % full.length]; // preload next
  }

  function hide() {
    lb.classList.remove('open');
    document.body.style.overflow = '';
  }

  lb.querySelector('.x').addEventListener('click', hide);
  lb.querySelector('.p').addEventListener('click', e => { e.stopPropagation(); show(cur - 1); });
  lb.querySelector('.n').addEventListener('click', e => { e.stopPropagation(); show(cur + 1); });
  lb.addEventListener('click', e => { if (e.target === lb) hide(); });

  document.addEventListener('keydown', e => {
    if (!lb.classList.contains('open')) return;
    if (e.key === 'Escape') hide();
    if (e.key === 'ArrowLeft') show(cur - 1);
    if (e.key === 'ArrowRight') show(cur + 1);
  });

  let sx = null;
  lb.addEventListener('touchstart', e => { sx = e.touches[0].clientX; }, { passive: true });
  lb.addEventListener('touchend', e => {
    if (sx === null) return;
    const d = e.changedTouches[0].clientX - sx;
    if (Math.abs(d) > 50) show(cur + (d < 0 ? 1 : -1));
    sx = null;
  });
})();
