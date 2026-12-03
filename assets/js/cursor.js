const WORDS = {
  en: { drag: 'Drag', play: 'Play', pause: 'Pause', open: 'Open', read: 'Read' },
  fr: { drag: 'Glisser', play: 'Lecture', pause: 'Pause', open: 'Ouvrir', read: 'Lire' },
};

export function init() {
  const words = WORDS[document.documentElement.lang] || WORDS.en;
  const ring = document.createElement('div');
  ring.className = 'cring';
  ring.setAttribute('aria-hidden', 'true');
  const label = document.createElement('span');
  ring.append(label);
  document.body.append(ring);
  let x = -100, y = -100, rx = -100, ry = -100, raf = 0, on = false;
  const verbOf = (el) => {
    const v = el.closest('[data-verb]');
    if (v) return v.dataset.verb;
    const vid = el.closest('.vid:not(.vid-bg):not([data-vscrub])');
    if (vid) { const video = vid.querySelector('video'); return video && !video.paused ? 'pause' : 'play'; }
    const card = el.closest('a.card, a.list-card, .card a, .sd a, .bx-featured a');
    if (card) return /\/(blog|teardowns|glossary)\/./.test(card.getAttribute('href') || '') ? 'read' : 'open';
    return '';
  };
  const tick = () => {
    rx += (x - rx) * 0.2;
    ry += (y - ry) * 0.2;
    ring.style.transform = `translate3d(${rx}px,${ry}px,0)`;
    raf = Math.abs(x - rx) + Math.abs(y - ry) > 0.3 ? requestAnimationFrame(tick) : 0;
  };
  addEventListener('pointermove', (e) => {
    if (e.pointerType !== 'mouse') return;
    x = e.clientX; y = e.clientY;
    if (!on) { on = true; rx = x; ry = y; ring.classList.add('is-on'); }
    const t = e.target instanceof Element ? e.target : null;
    const verb = t ? verbOf(t) : '';
    const hot = !!(t && t.closest('a, button, [role=button], summary, label, select, input[type=radio], input[type=checkbox]'));
    const textish = !!(t && t.closest('input[type=text], input[type=email], textarea, [contenteditable]'));
    ring.classList.toggle('is-hot', hot && !verb);
    ring.classList.toggle('is-verb', !!verb);
    ring.classList.toggle('is-quiet', textish);
    if (verb) label.textContent = words[verb] || '';
    if (!raf) raf = requestAnimationFrame(tick);
  }, { passive: true });
  document.addEventListener('pointerleave', () => { on = false; ring.classList.remove('is-on'); });
  addEventListener('blur', () => { on = false; ring.classList.remove('is-on'); });
}
