const isLight = () => {
  const t = document.documentElement.dataset.theme;
  return t ? t === 'light' : matchMedia('(prefers-color-scheme: light)').matches;
};

export function init(fig) {
  const v = fig.querySelector('video');
  const btn = fig.querySelector('[data-vid-toggle]');
  if (!v) return;
  const base = fig.dataset.name;
  const light = fig.dataset.light;
  const saveData = navigator.connection && navigator.connection.saveData;
  const auto = !matchMedia('(prefers-reduced-motion: reduce)').matches && !saveData;
  let userPaused = false, visible = false;

  const play = () => { const p = v.play(); if (p) p.catch(() => { }); };
  const sync = () => {
    if (!btn) return;
    const paused = v.paused;
    btn.classList.toggle('is-paused', paused);
    btn.setAttribute('aria-label', paused ? btn.dataset.play : btn.dataset.pause);
  };
  const apply = () => {
    const name = light && isLight() ? light : base;
    if (v.dataset.cur === name) return;
    const was = v.dataset.cur && !v.paused;
    v.dataset.cur = name;
    v.poster = `/media/video/${name}-poster.webp`;
    v.querySelectorAll('source').forEach((s) => { s.src = `/media/video/${name}-${s.dataset.h}.${s.dataset.c}.mp4`; });
    v.load();
    if (was || (visible && auto && !userPaused)) play();
  };

  if (btn) {
    btn.hidden = false;
    btn.addEventListener('click', () => {
      if (v.paused) { userPaused = false; play(); } else { userPaused = true; v.pause(); }
    });
  }
  v.addEventListener('play', sync);
  v.addEventListener('pause', sync);
  apply();
  sync();
  new IntersectionObserver(([en]) => {
    visible = en.isIntersecting;
    if (visible && auto && !userPaused && !document.hidden) play();
    else if (!visible) v.pause();
  }, { threshold: 0.2 }).observe(fig);
  document.addEventListener('visibilitychange', () => {
    if (document.hidden) v.pause();
    else if (visible && auto && !userPaused) play();
  });
  new MutationObserver(apply).observe(document.documentElement, { attributes: true, attributeFilter: ['data-theme'] });
  matchMedia('(prefers-color-scheme: light)').addEventListener('change', apply);
}
