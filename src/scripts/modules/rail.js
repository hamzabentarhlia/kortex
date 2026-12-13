export function init(nav) {
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const pairs = [...nav.querySelectorAll('a[data-rail-link]')]
    .map((a) => ({ a, t: document.getElementById(decodeURIComponent(a.hash.slice(1))) }))
    .filter((p) => p.t);
  if (!pairs.length) return;
  const hero = document.querySelector('main > .hero, main .page-hero, main .article-hero');
  const stop = document.querySelector('.rail-stop');
  let active = -1;
  const shown = (el) => el.getClientRects().length > 0;

  const setActive = (idx) => {
    if (idx === active) return;
    active = idx;
    pairs.forEach((p, i) => {
      if (i === idx) p.a.setAttribute('aria-current', 'true');
      else p.a.removeAttribute('aria-current');
    });
  };

  const sync = () => {
    const mid = innerHeight * 0.5 + 1;
    let idx = 0;
    pairs.forEach((p, i) => { if (shown(p.t) && p.t.getBoundingClientRect().top <= mid) idx = i; });
    setActive(idx);
    const heroGone = !hero || hero.getBoundingClientRect().bottom <= mid;
    const atFooter = !!stop && stop.getBoundingClientRect().top <= mid;
    nav.classList.toggle('is-on', heroGone && !atFooter);
  };

  const io = new IntersectionObserver(sync, { rootMargin: '-45% 0px -50% 0px', threshold: 0 });
  let queued = false;
  addEventListener('scroll', () => { if (!queued) { queued = true; requestAnimationFrame(() => { queued = false; sync(); }); } }, { passive: true });
  pairs.forEach((p) => io.observe(p.t));
  if (hero) io.observe(hero);
  if (stop) io.observe(stop);
  document.querySelectorAll('main > *, main .prose > *, .site-footer').forEach((el) => io.observe(el));

  nav.addEventListener('click', (e) => {
    const a = e.target.closest('a[data-rail-link]');
    if (!a) return;
    const p = pairs.find((x) => x.a === a);
    if (!p) return;
    e.preventDefault();
    p.t.scrollIntoView({ behavior: reduce ? 'auto' : 'smooth', block: 'start' });
    const head = p.t.matches('h1, h2, h3') ? p.t : p.t.querySelector('h2, h3') || p.t;
    if (!head.hasAttribute('tabindex')) head.setAttribute('tabindex', '-1');
    head.focus({ preventScroll: true });
    history.replaceState(null, '', a.hash);
  });
  addEventListener('hashchange', sync);
  addEventListener('resize', sync, { passive: true });
  sync();
}
