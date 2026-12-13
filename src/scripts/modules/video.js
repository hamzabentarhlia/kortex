const isLight = () => {
  const t = document.documentElement.dataset.theme;
  return t ? t === 'light' : matchMedia('(prefers-color-scheme: light)').matches;
};

const players = new Set();
let lead = null;

const near = (p) => {
  const r = p.fig.getBoundingClientRect();
  return Math.hypot(r.left + r.width / 2 - innerWidth / 2, r.top + r.height / 2 - innerHeight / 2);
};

const elect = () => {
  let best = null, bestScore = 0;
  players.forEach((p) => {
    if (!p.wants()) return;
    const score = Math.round(p.ratio * 5) * 1e5 - near(p);
    if (!best || score > bestScore) { best = p; bestScore = score; }
  });
  if (lead && lead !== best && lead.forced && lead.ratio > 0) best = lead;
  lead = best;
  players.forEach((p) => (p === best ? p.start() : p.stop()));
};

const scrubbers = new Set();
let ticking = false;
const tick = () => {
  ticking = false;
  scrubbers.forEach((s) => s());
  if (players.size) elect();
};
const onScroll = () => { if (!ticking && (scrubbers.size || players.size)) { ticking = true; requestAnimationFrame(tick); } };
addEventListener('scroll', onScroll, { passive: true, capture: true });
addEventListener('resize', onScroll, { passive: true });

export function init(fig) {
  const v = fig.querySelector('video');
  const btn = fig.querySelector('[data-vid-toggle]');
  if (!v) return;
  const base = fig.dataset.name;
  const light = fig.dataset.light;
  const saveData = navigator.connection && navigator.connection.saveData;
  const calm = matchMedia('(prefers-reduced-motion: reduce)').matches || saveData;
  const scrub = 'vscrub' in fig.dataset;
  const hero = fig.closest('.hero');
  const band = fig.closest('.fes-band, [data-band]');

  const apply = () => {
    const name = light && isLight() ? light : base;
    if (v.dataset.cur === name) return;
    const was = v.dataset.cur && !v.paused;
    v.dataset.cur = name;
    if (v.hasAttribute('poster') || !hero) v.poster = `/media/video/${name}-poster.webp`;
    v.querySelectorAll('source').forEach((s) => { s.src = `/media/video/${name}-${s.dataset.h}.${s.dataset.c}.mp4`; });
    if (calm) return;
    v.load();
    if (was) v.play().catch(() => { });
  };
  new MutationObserver(apply).observe(document.documentElement, { attributes: true, attributeFilter: ['data-theme'] });
  matchMedia('(prefers-color-scheme: light)').addEventListener('change', apply);
  new MutationObserver(() => setTimeout(elect, 50)).observe(document.documentElement, { attributes: true, attributeFilter: ['data-theme'] });

  if (calm) {
    v.removeAttribute('autoplay');
    v.querySelectorAll('source').forEach((s) => s.remove());
    apply();
    if (btn) btn.remove();
    fig.classList.add('is-still');
    return;
  }
  apply();

  if (scrub) {
    if (btn) btn.remove();
    v.loop = false;
    v.preload = 'auto';
    const sec = fig.closest('section') || fig;
    let busy = 0, n = 0, want = 0;
    const rvfc = 'requestVideoFrameCallback' in v;
    const done = (id) => { if (busy !== id) return; busy = 0; seek(); };
    const seek = () => {
      if (!v.duration || busy) return;
      const target = Math.min(v.duration - 0.05, want * v.duration);
      if (Math.abs(v.currentTime - target) < 1 / 30) return;
      const id = busy = ++n;
      v.currentTime = target;
      if (rvfc) v.requestVideoFrameCallback(() => done(id));
      v.addEventListener('seeked', () => done(id), { once: true });
    };
    const step = () => {
      const r = sec.getBoundingClientRect();
      const range = r.height + innerHeight * 0.4;
      want = Math.min(1, Math.max(0, (innerHeight * 0.8 - r.top) / range));
      seek();
    };
    new IntersectionObserver(([en]) => {
      if (en.isIntersecting) { scrubbers.add(step); if (v.readyState === 0) v.load(); } else scrubbers.delete(step); step();
    }, { rootMargin: '200px 0px' }).observe(fig);
    v.addEventListener('loadedmetadata', step);
    fig.classList.add('is-scrub');
    return;
  }

  const p = { fig, ratio: 0, user: false, forced: false };
  const sync = () => {
    if (!btn) return;
    btn.classList.toggle('is-paused', v.paused);
    btn.setAttribute('aria-label', v.paused ? btn.dataset.play : btn.dataset.pause);
  };
  p.wants = () => p.ratio > 0.2 && fig.getClientRects().length > 0 && !p.user && !document.hidden && (!hero || !hero.querySelector('.stone-gl.on')) && fig.dataset.ready !== '0' && (!band || band.classList.contains('is-revealed'));
  p.start = () => { if (v.paused) v.play().catch(() => { }); };
  p.stop = () => { if (!v.paused) v.pause(); };
  players.add(p);

  if (btn) {
    btn.hidden = false;
    btn.addEventListener('click', () => {
      if (v.paused) { p.user = false; p.forced = true; lead = p; players.forEach((o) => { if (o !== p) { o.forced = false; o.stop(); } }); v.play().catch(() => { }); }
      else { p.user = true; p.forced = false; v.pause(); elect(); }
    });
  }
  v.addEventListener('play', sync);
  v.addEventListener('pause', sync);
  v.addEventListener('playing', () => fig.classList.add('is-playing'));
  sync();
  if (hero) {
    fig.dataset.ready = '0';
    const go = () => setTimeout(() => { fig.dataset.ready = '1'; elect(); }, 600);
    if (document.readyState === 'complete') go(); else addEventListener('load', go, { once: true });
    new MutationObserver(elect).observe(hero, { subtree: true, childList: true, attributes: true, attributeFilter: ['class'] });
  }
  if (band) new MutationObserver(() => setTimeout(elect, 720)).observe(band, { attributes: true, attributeFilter: ['class'] });
  new IntersectionObserver(([en]) => { p.ratio = en.isIntersecting ? en.intersectionRatio : 0; if (!p.ratio) p.forced = false; elect(); }, { threshold: [0, 0.2, 0.4, 0.6, 0.8, 1] }).observe(fig);
  document.addEventListener('visibilitychange', elect);
}
