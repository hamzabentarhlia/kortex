export function init(fig) {
  if (matchMedia('(prefers-reduced-motion: reduce)').matches || matchMedia('(max-width: 640px)').matches) return;
  const track = fig.querySelector('.story-track');
  fig.classList.add('is-live');
  let raf = 0;
  const update = () => {
    raf = 0;
    const r = track.getBoundingClientRect();
    const span = r.height - innerHeight;
    const p = span > 0 ? Math.min(1, Math.max(0, -r.top / span)) : 1;
    fig.style.setProperty('--p', p.toFixed(4));
  };
  const queue = () => { if (!raf) raf = requestAnimationFrame(update); };
  addEventListener('scroll', queue, { passive: true });
  addEventListener('resize', queue, { passive: true });
  update();
}
