import { createRequire } from 'node:module';
import { mkdirSync, rmSync } from 'node:fs';
import { resolve } from 'node:path';
const { chromium } = createRequire(import.meta.url)('playwright');
const [scenario, base, outDir, lang = 'en', theme = 'dark', fps = '30'] = process.argv.slice(2);
const dir = resolve(outDir);
rmSync(dir, { recursive: true, force: true });
mkdirSync(dir, { recursive: true });
const pre = lang === 'fr' ? '/fr' : '';
const ease = (x) => (x < 0.5 ? 4 * x * x * x : 1 - (-2 * x + 2) ** 3 / 2);
const at = (from, to, t) => Math.min(1, Math.max(0, (t - from) / (to - from)));

const scenarios = {
  echo: {
    path: '/stone/', seconds: 9,
    setup: async (p) => p.evaluate(() => { const f = document.querySelector('form.et'); scrollTo(0, f.getBoundingClientRect().top + scrollY - 96); return scrollY; }),
    steps: [[0.8, (p) => p.click('[data-et-sample]')], [2.2, (p) => p.click('form.et button[type=submit]')]],
    scroll: (t, y0, p) => p.evaluate(([t, y0]) => { const o = document.querySelector('[data-et-out]'); if (!o || o.hidden) return; const d = o.getBoundingClientRect().top + scrollY - 140 - y0; const k = Math.min(1, Math.max(0, (t - 3.2) / 4)); scrollTo(0, y0 + Math.max(0, d) * (k < 0.5 ? 4 * k * k * k : 1 - (-2 * k + 2) ** 3 / 2)); }, [t, y0]),
  },
  glossary: {
    path: '/glossary/', seconds: 8.5,
    setup: async (p) => p.evaluate(() => { const c = document.querySelector('.gt'); scrollTo(0, c.getBoundingClientRect().top + scrollY - 150); return scrollY; }),
    steps: [1, 2.1, 3.2].map((t, i) => [t, (p) => p.locator('.gt-flip').nth(i).click()]).concat([5.4, 6.2, 7].map((t, i) => [t, (p) => p.locator('.gt-flip').nth(i).click()])),
  },
  report: {
    path: '/audit/', seconds: 10,
    setup: async (p) => p.evaluate(() => { const s = document.getElementById('audit-sample').closest('section'); scrollTo(0, s.getBoundingClientRect().top + scrollY - 40); return scrollY; }),
    steps: [],
    scroll: (t, y0, p) => p.evaluate(([t, y0]) => { const s = document.getElementById('audit-sample').closest('section'); const span = Math.max(0, s.offsetHeight - innerHeight + 40); const k = Math.min(1, Math.max(0, (t - 0.8) / 8.4)); scrollTo(0, y0 + span * (k < 0.5 ? 4 * k * k * k : 1 - (-2 * k + 2) ** 3 / 2)); }, [t, y0]),
  },
};
const sc = scenarios[scenario];
const browser = await chromium.launch();
const ctx = await browser.newContext({ viewport: { width: 1280, height: 720 }, deviceScaleFactor: +(process.env.DSF || 1.5), colorScheme: theme });
await ctx.addInitScript(() => { try { localStorage.setItem('kx-consent', 'declined'); } catch (e) { } });
const page = await ctx.newPage();
await page.clock.install({ time: new Date('2026-11-20T10:00:00Z') });
await page.goto(base + pre + sc.path, { waitUntil: 'load' });
await page.addStyleTag({ content: '.site-header,.rail,.consent,.cring,.cursor-glow,.read-progress,.grain{display:none!important}html{scroll-behavior:auto!important}' });
await page.evaluate(() => document.fonts.ready);
await page.clock.runFor(1500);
const y0 = await sc.setup(page);
await page.clock.runFor(1200);
const frames = Math.round(sc.seconds * +fps);
const queue = [...sc.steps];
for (let i = 0; i < frames; i++) {
  const t = i / +fps;
  while (queue.length && queue[0][0] <= t) await queue.shift()[1](page);
  if (sc.scroll) await sc.scroll(t, y0, page);
  await page.clock.runFor(Math.round(1000 / +fps));
  await page.evaluate((t) => {
    window.__seen = window.__seen || new WeakMap();
    document.getAnimations().forEach((a) => { if (a.timeline !== document.timeline || a.currentTime === null) return; if (!window.__seen.has(a)) window.__seen.set(a, { t, c: a.currentTime || 0 }); const s = window.__seen.get(a); const v = s.c + (t - s.t) * 1000; if (!Number.isFinite(v)) return; a.pause(); a.currentTime = v; });
  }, t);
  await page.screenshot({ path: `${dir}/f_${String(i).padStart(5, '0')}.jpg`, type: 'jpeg', quality: 92 });
}
await browser.close();
console.log(`${frames} frames in ${dir}`);
