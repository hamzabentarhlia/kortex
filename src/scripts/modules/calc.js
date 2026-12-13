export function init(root) {
  const lang = root.dataset.lang;
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const text = JSON.parse(root.dataset.i18n);
  const fmt = new Intl.NumberFormat(lang === 'fr' ? 'fr-FR' : 'en-IE', { style: 'currency', currency: 'EUR', maximumFractionDigits: 0 });
  const prices = { carve: 5500, monolith: 12000 };
  const field = (key) => root.querySelector('[data-key=' + key + ']');
  const out = (key) => root.querySelector('[data-out=' + key + ']');
  const q = (s) => root.querySelector(s);
  const el = { current: q('[data-current]'), basis: q('[data-basis]'), price: q('[data-plan-price]'), name: q('[data-plan-name]'), why: q('[data-why]'), verdict: q('[data-verdict]'), from: q('[data-from-label]'), book: q('[data-calc-book]'), ours: q('.co-ours') };
  const shown = new Map();
  let interacted = false;
  let lastTier = null;
  const track = (name, props) => { if (window.kxTrack) window.kxTrack(name, props); };

  const setMoney = (node, to) => {
    const from = shown.has(node) ? shown.get(node) : to;
    shown.set(node, to);
    if (reduce || from === to) { node.textContent = fmt.format(to); return; }
    const start = performance.now();
    const step = (now) => {
      const k = Math.min(1, (now - start) / 300);
      node.textContent = fmt.format(Math.round(from + (to - from) * k));
      if (k < 1) requestAnimationFrame(step);
    };
    requestAnimationFrame(step);
  };

  const render = () => {
    const videos = +field('videos').value;
    const hours = +field('hours').value;
    const rate = +field('rate').value;
    const tier = videos >= 2 ? 'monolith' : 'carve';
    const assets = tier === 'monolith' ? 28 * videos : 20;
    const inhouse = assets * hours * rate;
    const price = prices[tier];
    const name = text.names[tier];
    out('videos').textContent = String(videos);
    out('hours').textContent = String(hours);
    out('rate').textContent = fmt.format(rate);
    setMoney(el.current, inhouse);
    setMoney(el.price, price);
    el.basis.textContent = text.basis.replace('{assets}', assets).replace('{hours}', hours).replace('{rate}', fmt.format(rate));
    el.name.textContent = name;
    el.from.hidden = tier !== 'monolith';
    el.why.textContent = text['why_' + tier];
    el.verdict.textContent = (inhouse < price ? text.more : text.less).replace('{plan}', name).replace('{diff}', fmt.format(Math.abs(inhouse - price)));
    const url = new URL(el.book.href);
    url.searchParams.set('notes', root.dataset.planMsg + ': ' + name + ' (' + videos + ')');
    url.searchParams.set('utm_content', 'plan_' + tier);
    el.book.href = url.toString();
    if (tier !== lastTier && lastTier !== null && !reduce && el.ours) {
      el.ours.classList.remove('is-settle');
      void el.ours.offsetWidth;
      el.ours.classList.add('is-settle');
    }
    if (interacted && tier !== lastTier) track('calc_result_plan', { plan: tier });
    lastTier = tier;
  };

  const form = q('form');
  form.addEventListener('submit', (e) => e.preventDefault());
  form.addEventListener('input', () => {
    if (!interacted) { interacted = true; track('calc_interact', {}); }
    render();
  });
  render();
}
