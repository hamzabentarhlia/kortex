import { createRequire } from 'node:module';
import { mkdirSync, readdirSync, renameSync, rmSync } from 'node:fs';
const { chromium } = createRequire(import.meta.url)('playwright');
const base = process.argv.find((a) => a.startsWith('http')) || 'http://localhost:8765';
const record = process.argv.includes('--video');
const root = new URL('..', import.meta.url).pathname;
const vidDir = root + 'docs/audit/motion/rail/';
let pass = 0, fail = 0;
const check = (name, ok, detail = '') => { if (ok) pass++; else fail++; console.log(`${ok ? 'pass' : 'FAIL'}  ${name}${ok || !detail ? '' : '  ' + detail}`); };
const browser = await chromium.launch();
const pages = { home: '/', 'how-it-works': '/how-it-works/', article: '/blog/the-anatomy-of-a-cited-page/', 'home-fr': '/fr/' };
for (const w of [1440, 1920]) {
  for (const [name, path] of Object.entries(pages)) {
    if (name === 'home-fr' && w === 1920) continue;
    const tmp = vidDir + '_tmp/';
    const ctx = await browser.newContext({ viewport: { width: w, height: 900 }, ...(record ? { recordVideo: { dir: tmp, size: { width: 960, height: 600 } } } : {}) });
    const page = await ctx.newPage();
    const errors = [];
    page.on('pageerror', (e) => errors.push(String(e)));
    await page.goto(base + path, { waitUntil: 'load' });
    await page.evaluate(() => document.querySelector('.consent')?.remove());
    await page.waitForSelector('.rail', { state: 'attached' });
    const H = await page.evaluate(() => document.documentElement.scrollHeight - innerHeight);
    let bad = [], shownSteps = 0, overlaps = [], outside = 0;
    for (let i = 0; i <= 20; i++) {
      await page.evaluate((y) => scrollTo({ top: y, behavior: 'instant' }), Math.round(H * i / 20));
      await page.waitForTimeout(record ? 450 : 250);
      const r = await page.evaluate(() => {
        const nav = document.querySelector('.rail');
        const links = [...nav.querySelectorAll('a[data-rail-link]')];
        const current = links.filter((a) => a.getAttribute('aria-current') === 'true');
        const mid = innerHeight * 0.5 + 1;
        let expect = 0;
        links.forEach((a, i) => { const t = document.getElementById(a.hash.slice(1)); if (t && t.getClientRects().length && t.getBoundingClientRect().top <= mid) expect = i; });
        const on = nav.classList.contains('is-on') && getComputedStyle(nav).visibility === 'visible';
        const boxes = [nav.getBoundingClientRect(), ...[...nav.querySelectorAll('[aria-current=true] .rail-t, a:hover .rail-t')].map((e) => e.getBoundingClientRect())];
        const inside = boxes.every((b) => b.left >= 0 && b.right <= innerWidth && b.top >= 0 && b.bottom <= innerHeight);
        const clip = (el) => { let b = el.getBoundingClientRect(); let l = b.left, t = b.top, r = b.right, bt = b.bottom; for (let p = el.parentElement; p && p !== document.body; p = p.parentElement) { const o = getComputedStyle(p); if (o.overflowX !== 'visible' || o.overflowY !== 'visible') { const q = p.getBoundingClientRect(); l = Math.max(l, q.left); t = Math.max(t, q.top); r = Math.min(r, q.right); bt = Math.min(bt, q.bottom); } } return { left: l, top: t, right: r, bottom: bt, width: Math.max(0, r - l), height: Math.max(0, bt - t) }; };
        const hits = on ? [...document.querySelectorAll('main .card, main .glass, main .sd, main .tier, main figure:not(.vid-bg), main .tbl-wrap, main .table-wrap, main h1, main h2, main h3, main .vx')].filter((c) => {
          const b = clip(c); if (!b.width || !b.height) return false;
          return boxes.some((x) => x.width && !(b.right <= x.left || b.left >= x.right || b.bottom <= x.top || b.top >= x.bottom));
        }).map((c) => c.tagName.toLowerCase() + '.' + String(c.className).split(' ')[0]) : [];
        return { count: current.length, idx: links.indexOf(current[0]), expect, on, inside, hits };
      });
      if (r.count !== 1 || r.idx !== r.expect) bad.push(`step ${i}: ${r.count} active, idx ${r.idx}, expected ${r.expect}`);
      if (r.on) { shownSteps++; if (!r.inside) outside++; if (r.hits.length) overlaps.push(`step ${i}: ${r.hits.slice(0, 3).join(',')}`); }
    }
    check(`${name} ${w}px: exactly one active item matching the midline section at all 21 steps`, bad.length === 0, bad.slice(0, 4).join(' | '));
    check(`${name} ${w}px: rail shown after the hero and inside the viewport`, shownSteps >= 5 && outside === 0, `shown ${shownSteps}, outside ${outside}`);
    check(`${name} ${w}px: rail never intersects a card, figure, table or heading`, overlaps.length === 0, overlaps.slice(0, 3).join(' | '));
    const st = await page.evaluate(() => { const n = document.querySelector('.rail'); const cs = getComputedStyle(n); return { parent: n.parentElement.tagName, bg: getComputedStyle(n.querySelector('ol')).backgroundColor, vt: cs.viewTransitionName, z: +cs.zIndex, hz: +getComputedStyle(document.querySelector('.site-header')).zIndex }; });
    check(`${name} ${w}px: rail is a body child, no background, own view-transition name, below the header`, st.parent === 'BODY' && st.bg === 'rgba(0, 0, 0, 0)' && st.vt === 'page-rail' && st.z < st.hz, JSON.stringify(st));
    await page.evaluate(() => scrollTo({ top: document.documentElement.scrollHeight, behavior: 'instant' }));
    await page.waitForTimeout(300);
    check(`${name} ${w}px: hidden when the footer is in view`, await page.evaluate(() => !document.querySelector('.rail').classList.contains('is-on')));
    check(`${name} ${w}px: no page errors`, errors.length === 0, errors.join(' | '));
    if (name === 'home' && w === 1440) {
      await page.evaluate(() => scrollTo({ top: innerHeight * 2, behavior: 'instant' }));
      await page.waitForTimeout(300);
      const link = page.locator('.rail a[data-rail-link]').nth(5);
      await link.focus();
      const ring = await link.evaluate((a) => getComputedStyle(a).outlineStyle);
      await page.keyboard.press('Enter');
      await page.waitForTimeout(1200);
      const res = await page.evaluate(() => ({ cur: document.querySelector('.rail a[aria-current=true]')?.hash, focus: document.activeElement?.id || document.activeElement?.closest('[id]')?.id, hash: location.hash }));
      check('home: keyboard Enter on item 06 scrolls there, marks it current and moves focus to its heading', res.cur === res.hash && !!res.focus && ring !== 'none', JSON.stringify(res));
    }
    await ctx.close();
    if (record) { const f = readdirSync(tmp).find((x) => x.endsWith('.webm')); mkdirSync(vidDir, { recursive: true }); renameSync(tmp + f, `${vidDir}${name}-${w}.webm`); rmSync(tmp, { recursive: true, force: true }); }
  }
}
for (const [w, scheme] of [[1280, 'light'], [375, 'dark']]) {
  const ctx = await browser.newContext({ viewport: { width: w, height: 900 }, colorScheme: scheme });
  const p = await ctx.newPage();
  await p.goto(base + '/');
  check(`rail not rendered at ${w}px`, (await p.evaluate(() => getComputedStyle(document.querySelector('.rail')).display)) === 'none');
  await ctx.close();
}
{
  const ctx = await browser.newContext({ viewport: { width: 1440, height: 900 }, javaScriptEnabled: false });
  const p = await ctx.newPage();
  await p.goto(base + '/');
  check('rail hidden without JS, links still in the HTML', (await p.evaluate(() => getComputedStyle(document.querySelector('.rail')).display)) === 'none' && (await p.locator('.rail a').count()) >= 10);
  await ctx.close();
}
await browser.close();
console.log(`\n${pass} passed, ${fail} failed`);
process.exit(fail ? 1 : 0);
