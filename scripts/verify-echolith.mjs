import { createRequire } from 'node:module';
import { mkdirSync, writeFileSync, readdirSync, renameSync, rmSync, readFileSync } from 'node:fs';
import { execFileSync } from 'node:child_process';
const { chromium } = createRequire(import.meta.url)('playwright');

const base = process.argv[2] || 'http://localhost:8766';
const root = new URL('..', import.meta.url).pathname;
const out = root + (process.env.OUT || 'docs/audit/echolith/');
const shots = out + 'shots/';
const tmp = out + '_tmp/';
mkdirSync(shots, { recursive: true });
mkdirSync(out + 'video', { recursive: true });
mkdirSync(tmp, { recursive: true });

const templates = {
  home: '/', 'home-fr': '/fr/', 'how-it-works': '/how-it-works/', pricing: '/pricing/', audit: '/audit/', about: '/about/', contact: '/contact/',
  proof: '/proof/', checklist: '/checklist/', stone: '/stone/', 'stone-fr': '/fr/stone/', blog: '/blog/', article: '/blog/the-anatomy-of-a-cited-page/',
  'article-fr': '/fr/blog/geo-for-francophone-markets/', glossary: '/glossary/', term: '/glossary/citation-share/', compare: '/compare/',
  'compare-page': '/compare/echolith-vs-chatgpt/', solutions: '/solutions/', audience: '/solutions/b2b/', source: '/solutions/from-a-podcast/',
  resources: '/resources/', teardown: '/teardowns/our-pricing-page/', privacy: '/legal/privacy/', thanks: '/thanks/', login: '/login/', notfound: '/404.html',
};
const widths = [375, 768, 1024, 1440, 1920];
const themes = ['dark', 'light'];
const ONLY = process.env.ONLY || '';
const results = ONLY ? JSON.parse(readFileSync(out + 'verify.json', 'utf8')) : { layout: [], reduced: [], nojs: [], videos: [] };
if (ONLY) results[ONLY] = [];

const browser = await chromium.launch();

const settle = async (page) => {
  await page.evaluate(async () => {
    document.querySelector('.consent')?.remove();
    const h = document.documentElement.scrollHeight;
    for (let y = 0; y < h; y += innerHeight * 0.8) { scrollTo({ top: y, behavior: 'instant' }); await new Promise((r) => setTimeout(r, 60)); }
    scrollTo({ top: 0, behavior: 'instant' });
    document.querySelectorAll('.reveal, .reveal-group, .vx, .draw, .section-head').forEach((el) => el.classList.add('is-in'));
  });
  await page.waitForTimeout(400);
};

for (const [name, path] of Object.entries(!ONLY || ONLY === 'layout' ? templates : {})) {
  const tiles = [];
  for (const theme of themes) {
    for (const w of widths) {
      const ctx = await browser.newContext({ viewport: { width: w, height: 900 }, colorScheme: theme, reducedMotion: 'reduce' });
      const page = await ctx.newPage();
      const errors = [];
      page.on('pageerror', (e) => errors.push(String(e)));
      await page.goto(base + path, { waitUntil: 'load' });
      await settle(page);
      const m = await page.evaluate(() => {
        const vw = innerWidth;
        const sw = document.documentElement.scrollWidth;
        const scrollers = (el) => { for (let p = el.parentElement; p; p = p.parentElement) { const o = getComputedStyle(p).overflowX; if (o === 'auto' || o === 'scroll' || o === 'hidden' || o === 'clip') return true; } return false; };
        const wide = [...document.querySelectorAll('main *, header *, footer *')].filter((el) => { const r = el.getBoundingClientRect(); return r.width > 0 && r.right > vw + 1 && !scrollers(el); }).slice(0, 5).map((el) => el.tagName.toLowerCase() + '.' + String(el.className).split(' ')[0]);
        const clipped = [...document.querySelectorAll('h1, h2, h3')].filter((h) => !h.closest('.visually-hidden') && !h.classList.contains('visually-hidden') && h.scrollWidth > h.clientWidth + 2 && getComputedStyle(h).overflow !== 'visible').map((h) => h.textContent.trim().slice(0, 40));
        const body = getComputedStyle(document.body).color;
        const bleed = [...document.querySelectorAll('main > section')].filter((s) => getComputedStyle(s).color !== body).length;
        return { sw, vw, wide, clipped, bleed };
      });
      const ok = m.sw <= m.vw && m.wide.length === 0 && m.clipped.length === 0 && m.bleed === 0 && errors.length === 0;
      results.layout.push({ name, path, theme, w, ok, ...m, errors });
      const file = `${tmp}${name}-${theme}-${w}.jpg`;
      await page.screenshot({ path: file, fullPage: true, type: 'jpeg', quality: 70 });
      tiles.push(file);
      await ctx.close();
    }
  }
  const resized = tiles.map((f) => { const r = f.replace('.jpg', '-s.jpg'); execFileSync('convert', [f, '-resize', '260x', '-crop', '260x1400+0+0', '+repage', '-background', '#888', '-gravity', 'north', '-extent', '260x1400', r]); return r; });
  const dark = `${tmp}${name}-dark-row.jpg`;
  const light = `${tmp}${name}-light-row.jpg`;
  execFileSync('convert', [...resized.slice(0, 5), '+append', dark]);
  execFileSync('convert', [...resized.slice(5), '+append', light]);
  execFileSync('convert', [dark, light, '-append', '-quality', '62', `${shots}${name}.jpg`]);
}

for (const path of !ONLY || ONLY === 'reduced' ? ['/', '/how-it-works/', '/pricing/'] : []) {
  const ctx = await browser.newContext({ viewport: { width: 1440, height: 900 }, reducedMotion: 'reduce' });
  const page = await ctx.newPage();
  await page.goto(base + path, { waitUntil: 'load' });
  await page.evaluate(async () => { for (let y = 0; y < document.documentElement.scrollHeight; y += 500) { scrollTo({ top: y, behavior: 'instant' }); await new Promise((r) => setTimeout(r, 80)); } });
  await page.waitForTimeout(1200);
  const r = await page.evaluate(() => {
    const moving = document.getAnimations().filter((a) => a.playState === 'running' && a.effect && a.effect.getComputedTiming().activeDuration > 0 && a.effect.getKeyframes().some((k) => k.transform || k.translate || k.scale || k.rotate || k['clip-path'] || k.clipPath)).length;
    const playing = [...document.querySelectorAll('video')].filter((v) => !v.paused).length;
    return { moving, playing, webgl: !!document.querySelector('.stone-gl'), storyLive: !!document.querySelector('.story.is-live'), cursorRing: !!document.querySelector('.cring') };
  });
  results.reduced.push({ path, ok: r.moving === 0 && r.playing === 0 && !r.webgl && !r.storyLive && !r.cursorRing, ...r });
  await ctx.close();
}

for (const path of !ONLY || ONLY === 'nojs' ? ['/', '/how-it-works/', '/pricing/', '/stone/', '/blog/the-anatomy-of-a-cited-page/', '/fr/'] : []) {
  const withJs = await browser.newContext({ viewport: { width: 1280, height: 900 } });
  const p1 = await withJs.newPage();
  await p1.goto(base + path, { waitUntil: 'load' });
  const js = await p1.evaluate(() => ({ sections: document.querySelectorAll('main section').length, words: document.querySelector('main').innerText.split(/\s+/).length }));
  await withJs.close();
  const ctx = await browser.newContext({ viewport: { width: 1280, height: 900 }, javaScriptEnabled: false });
  const page = await ctx.newPage();
  await page.goto(base + path, { waitUntil: 'load' });
  await page.waitForTimeout(1500);
  const r = await page.evaluate(() => {
    const main = document.querySelector('main');
    const hidden = [...main.querySelectorAll('h1, h2, p')].filter((el) => { const cs = getComputedStyle(el); return el.innerText.trim() && (cs.visibility === 'hidden' || cs.display === 'none' || parseFloat(cs.opacity) < 0.05) && !el.closest('[hidden], [aria-hidden=true], .visually-hidden, details:not([open]), noscript, .et-out, .et-next, .nl-status'); }).length;
    return { sections: main.querySelectorAll('section').length, words: main.innerText.split(/\s+/).length, h1: document.querySelector('h1')?.innerText.trim().slice(0, 60), hidden };
  });
  results.nojs.push({ path, ok: r.sections === js.sections && r.hidden === 0 && r.words > js.words * 0.85, jsSections: js.sections, jsWords: js.words, ...r });
  await ctx.close();
}

for (const [path, theme] of !ONLY || ONLY === 'videos' ? [['/', 'dark'], ['/', 'light'], ['/how-it-works/', 'dark'], ['/how-it-works/', 'light']] : []) {
  const dir = `${tmp}vid/`;
  rmSync(dir, { recursive: true, force: true });
  const ctx = await browser.newContext({ viewport: { width: 1280, height: 720 }, colorScheme: theme, recordVideo: { dir, size: { width: 960, height: 540 } } });
  const page = await ctx.newPage();
  await page.goto(base + path, { waitUntil: 'load' });
  await page.evaluate(() => document.querySelector('.consent')?.remove());
  await page.waitForTimeout(1500);
  await page.mouse.move(700, 380, { steps: 12 });
  await page.mouse.move(1000, 300, { steps: 12 });
  const h = await page.evaluate(() => document.documentElement.scrollHeight);
  for (let y = 0; y < h; y += 90) { await page.mouse.wheel(0, 90); await page.waitForTimeout(45); }
  await page.waitForTimeout(600);
  await ctx.close();
  const f = readdirSync(dir).find((x) => x.endsWith('.webm'));
  const name = `${path === '/' ? 'home' : 'how-it-works'}-${theme}.webm`;
  renameSync(dir + f, out + 'video/' + name);
  results.videos.push(name);
}

await browser.close();
rmSync(tmp, { recursive: true, force: true });
writeFileSync(out + 'verify.json', JSON.stringify(results, null, 1));
const bad = results.layout.filter((r) => !r.ok);
console.log(`layout ${results.layout.length - bad.length}/${results.layout.length} ok`);
bad.slice(0, 20).forEach((r) => console.log('  FAIL', r.name, r.theme, r.w, JSON.stringify({ sw: r.sw, wide: r.wide, clipped: r.clipped, bleed: r.bleed, errors: r.errors })));
console.log('reduced', results.reduced.map((r) => `${r.path}:${r.ok ? 'ok' : JSON.stringify(r)}`).join(' '));
console.log('nojs', results.nojs.map((r) => `${r.path}:${r.ok ? 'ok' : JSON.stringify(r)}`).join(' '));
console.log('videos', results.videos.join(' '));
