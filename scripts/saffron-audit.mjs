import { createRequire } from 'node:module';
const { chromium } = createRequire(import.meta.url)('playwright');

const base = process.env.BASE || 'http://localhost:8765';
const pages = (process.argv[2] || '/,/method/,/pricing/,/audit/,/proof/,/checklist/,/compare/,/glossary/,/blog/,/about/,/contact/,/echo-test/,/fr/,/fr/pricing/,/blog/measure-ai-citations/').split(',');
const themes = (process.env.THEMES || 'dark,light').split(',');
const verbose = process.env.VERBOSE === '1';

const browser = await chromium.launch();
const ctx = await browser.newContext({ viewport: { width: 1440, height: 900 }, reducedMotion: 'reduce' });
let worst = 0;
let badButtons = 0;
const rows = [];
for (const theme of themes) {
  for (const path of pages) {
    const page = await ctx.newPage();
    await page.addInitScript((t) => { try { localStorage.setItem('kx-theme', t); } catch (e) {} document.documentElement.dataset.theme = t; }, theme);
    await page.goto(base + path, { waitUntil: 'load' });
    await page.evaluate((t) => { document.documentElement.dataset.theme = t; }, theme);
    const h = await page.evaluate(() => document.documentElement.scrollHeight);
    for (let y = 0; y < h; y += 900) {
      await page.evaluate((yy) => window.scrollTo(0, yy), y);
      await page.waitForTimeout(250);
      const r = await page.evaluate(() => {
        const sat = new Set(['rgb(242, 176, 53)', 'rgb(246, 194, 94)', 'rgb(138, 90, 0)']);
        const vh = innerHeight;
        const hits = [];
        const filled = [];
        const seen = new Set();
        for (const el of document.querySelectorAll('body *')) {
          if (el.closest('[aria-hidden="true"]') && !el.matches('svg *')) continue;
          const b = el.getBoundingClientRect();
          if (b.width < 2 || b.height < 2 || b.bottom <= 64 || b.top >= vh) continue;
          const cs = getComputedStyle(el);
          if (cs.visibility === 'hidden' || cs.display === 'none' || +cs.opacity < 0.2) continue;
          let why = '';
          if (sat.has(cs.backgroundColor)) why = 'bg';
          else if ([...el.childNodes].some((n) => n.nodeType === 3 && n.textContent.trim()) && sat.has(cs.color)) why = 'text';
          else if (['Top', 'Right', 'Bottom', 'Left'].some((s) => parseFloat(cs['border' + s + 'Width']) > 0 && sat.has(cs['border' + s + 'Color']))) why = 'border';
          else if (el instanceof SVGElement && (sat.has(cs.fill) || (sat.has(cs.stroke) && cs.stroke !== 'none'))) why = 'svg';
          if (!why) continue;
          let p = el.parentElement;
          let nested = false;
          while (p) { if (seen.has(p)) { nested = true; break; } p = p.parentElement; }
          seen.add(el);
          if (nested) continue;
          const id = el.tagName.toLowerCase() + (el.className && typeof el.className === 'string' ? '.' + el.className.trim().split(/\s+/).slice(0, 2).join('.') : '');
          hits.push(why + ':' + id + ':' + (el.textContent || '').trim().slice(0, 30));
          if (why === 'bg' && (el.matches('a,button') || el.closest('a,button'))) filled.push(id);
        }
        return { hits, filled };
      });
      rows.push({ theme, path, y, n: r.hits.length, f: r.filled.length, hits: r.hits });
      worst = Math.max(worst, r.hits.length);
      if (r.filled.length > 1) badButtons++;
    }
    await page.close();
  }
}
await browser.close();
const over = rows.filter((r) => r.n > 3 || r.f > 1);
for (const r of verbose ? rows : over) console.log(`${r.theme} ${r.path} y=${r.y} saffron=${r.n} filled=${r.f}${r.n ? '\n   ' + r.hits.join('\n   ') : ''}`);
console.log(`viewports ${rows.length}, over budget ${over.length}, max saffron ${worst}, viewports with >1 filled button ${badButtons}`);
process.exit(over.length ? 1 : 0);
