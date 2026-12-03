import { createRequire } from 'node:module';
import { writeFileSync, mkdirSync } from 'node:fs';
const { chromium } = createRequire(import.meta.url)('playwright');
const base = process.argv.slice(2).find((a) => a.startsWith('http')) || 'http://localhost:8765';
const root = new URL('..', import.meta.url).pathname;
const pages = ['/', '/fr/', '/how-it-works/', '/pricing/', '/audit/', '/about/', '/stone/', '/glossary/', '/solutions/', '/solutions/b2b/', '/solutions/from-a-podcast/', '/fr/solutions/creators/', '/blog/', '/fr/blog/'];
const results = [];
const yielded = [];
let pass = 0, fail = 0;
const check = (name, ok, detail = '') => { results.push({ name, ok, detail }); if (ok) pass++; else fail++; console.log(`${ok ? 'pass' : 'FAIL'}  ${name}${detail && !ok ? '  ' + detail : ''}`); };
const browser = await chromium.launch();

const open = async (path, opts = {}, init) => {
  const ctx = await browser.newContext({ viewport: { width: 1440, height: 900 }, ...opts });
  await ctx.addInitScript(() => { try { localStorage.setItem('kx-consent', 'declined'); } catch (e) { } });
  if (init) await ctx.addInitScript(init);
  const page = await ctx.newPage();
  const errors = [], mp4 = [];
  page.on('pageerror', (e) => errors.push(String(e)));
  page.on('request', (rq) => { if (/\.mp4(\?|$)/.test(rq.url())) mp4.push(rq.url()); });
  await page.goto(base + path, { waitUntil: 'load' });
  return { ctx, page, errors, mp4 };
};

const playingInView = (page) => page.evaluate(() => [...document.querySelectorAll('video')].filter((v) => {
  if (v.paused || v.closest('[data-vscrub]')) return false;
  const r = v.getBoundingClientRect();
  return r.width > 0 && r.bottom > 0 && r.top < innerHeight && r.right > 0 && r.left < innerWidth;
}).map((v) => v.closest('[data-name]').dataset.name));

for (const w of [1440, 375]) {
  for (const path of pages) {
    const { ctx, page, errors } = await open(path, { viewport: { width: w, height: w > 400 ? 900 : 800 } });
    await page.waitForTimeout(1200);
    const h = await page.evaluate(() => document.documentElement.scrollHeight - innerHeight);
    let worst = [], played = new Set();
    const blocked = [];
    for (let i = 0; i <= 24; i++) {
      await page.evaluate((y) => scrollTo(0, y), Math.round((h * i) / 24));
      await page.waitForTimeout(450);
      const on = await playingInView(page);
      on.forEach((n) => played.add(n));
      if (on.length > worst.length) worst = on;
    }
    const names = await page.evaluate(() => [...document.querySelectorAll('[data-module=video]:not([data-vscrub]):not(.vid-hero)')].map((f) => f.dataset.name));
    for (let i = 0; i < names.length; i++) {
      await page.evaluate((k) => document.querySelectorAll('[data-module=video]:not([data-vscrub]):not(.vid-hero)')[k].scrollIntoView({ block: 'center', behavior: 'instant' }), i);
      await page.waitForTimeout(1600);
      let on = await playingInView(page);
      if (!on.includes(names[i]) && on.length === 1) {
        blocked.push(`${names[i]} (yields to ${on[0]})`);
        await page.evaluate((k) => document.querySelectorAll('[data-module=video]:not([data-vscrub]):not(.vid-hero)')[k].querySelector('[data-vid-toggle]').click(), i);
        await page.waitForTimeout(600);
        on = await playingInView(page);
      }
      on.forEach((n) => played.add(n));
      if (on.length > worst.length) worst = on;
    }
    check(`${path} at ${w}: never more than one autoplaying video in the viewport`, worst.length <= 1, worst.join(', '));
    const missing = names.filter((n) => !played.has(n));
    check(`${path} at ${w}: ${names.length} autoplay slots each play when centred, or on their play button when a more central loop holds the turn; no page errors`, errors.length === 0 && missing.length === 0, [...missing, ...errors].join(' | '));
    if (blocked.length) yielded.push({ path, w, blocked });
    await ctx.close();
  }
}

{
  const { ctx, page } = await open('/', { viewport: { width: 1440, height: 900 } });
  const sec = await page.evaluate(() => { const f = document.querySelector('[data-vscrub]'); const s = f.closest('section'); return { top: s.getBoundingClientRect().top + scrollY, h: s.offsetHeight }; });
  await page.evaluate((y) => scrollTo(0, y), Math.round(sec.top - 900 * 0.8));
  await page.waitForFunction(() => { const v = document.querySelector('[data-vscrub] video'); return v.duration > 0 && v.buffered.length && v.buffered.end(v.buffered.length - 1) >= v.duration - 0.2; }, null, { timeout: 15000 });
  const times = [];
  for (let i = 0; i <= 10; i++) {
    await page.evaluate((y) => scrollTo(0, y), Math.round(sec.top - 900 * 0.8 + ((sec.h + 900 * 0.4) * i) / 10));
    await page.waitForTimeout(500);
    times.push(await page.evaluate(() => { const v = document.querySelector('[data-vscrub] video'); return { t: +v.currentTime.toFixed(2), paused: v.paused, d: v.duration }; }));
  }
  const ts = times.map((x) => x.t);
  const rising = ts.every((t, i) => i === 0 || t >= ts[i - 1] - 0.05) && ts[ts.length - 1] - ts[0] > 3;
  check('home: scrubbed pipeline follows scroll progress and never plays on its own', rising && times.every((x) => x.paused), ts.join(' '));
  await page.evaluate((y) => scrollTo(0, y), Math.round(sec.top - 900 * 0.8 + (sec.h + 900 * 0.4) * 0.2));
  await page.waitForTimeout(600);
  const back = await page.evaluate(() => document.querySelector('[data-vscrub] video').currentTime);
  check('home: scrubbing back up rewinds the pipeline', back < ts[ts.length - 1] - 2, String(back));
  await ctx.close();
}

const calmRuns = [
  ['reduced motion', { reducedMotion: 'reduce' }, null],
  ['Save-Data', {}, () => { Object.defineProperty(navigator, 'connection', { configurable: true, get: () => ({ saveData: true, effectiveType: '4g', addEventListener() { } }) }); }],
];
const calmLog = [];
for (const [label, opts, init] of calmRuns) {
  for (const path of pages) {
    const { ctx, page, errors, mp4 } = await open(path, { viewport: { width: 1440, height: 900 }, ...opts }, init);
    const h = await page.evaluate(() => document.documentElement.scrollHeight);
    for (let y = 0; y < h; y += 700) { await page.evaluate((v) => scrollTo(0, v), y); await page.waitForTimeout(120); }
    await page.waitForTimeout(800);
    const r = await page.evaluate(() => {
      const vids = [...document.querySelectorAll('[data-module=video] video')];
      return {
        slots: vids.length,
        playing: vids.filter((v) => !v.paused).length,
        sources: vids.filter((v) => v.querySelector('source')).length,
        posters: vids.filter((v) => v.getAttribute('poster') || v.closest('.vid-hero')).length,
        webgl: !!document.querySelector('.stone-gl'),
      };
    });
    calmLog.push({ label, path, ...r, mp4Requests: mp4.length });
    check(`${label} ${path}: posters only, nothing plays, no video requested, no shader`, r.playing === 0 && r.sources === 0 && mp4.length === 0 && r.posters === r.slots && !r.webgl && errors.length === 0, JSON.stringify({ ...r, mp4 }));
    await ctx.close();
  }
}

await browser.close();
mkdirSync(root + 'docs/audit/motion', { recursive: true });
writeFileSync(root + 'docs/audit/motion/video-checks.json', JSON.stringify({ results, yielded, calm: calmLog }, null, 1));
console.log(`${pass} passed, ${fail} failed`);
process.exitCode = fail ? 1 : 0;
