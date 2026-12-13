import { readFileSync, writeFileSync, mkdirSync, existsSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { dirname, join } from 'node:path';
import { createRequire } from 'node:module';

const { chromium } = createRequire(import.meta.url)('playwright');

const root = new URL('..', import.meta.url).pathname;
const origin = 'https://echolith.studio';
const fonts = `
@font-face{font-family:"Instrument Serif";src:url(file://${root}assets/fonts/instrument-serif.woff2) format("woff2")}
@font-face{font-family:"Inter";src:url(file://${root}assets/fonts/inter.woff2) format("woff2");font-weight:400 650}
@font-face{font-family:"Mono";src:url(file://${root}assets/fonts/mono.woff2) format("woff2")}`;
const wordmark = readFileSync(join(root, 'assets/brand/wordmark.svg'), 'utf8').replace('<svg ', '<svg class="wm" ');
const monogram = readFileSync(join(root, 'assets/brand/monogram.svg'), 'utf8').replace('<svg ', '<svg class="mono" ').replace('<path ', '<path fill="#F2B035" ');

const decode = (value) => value.replace(/<[^>]+>/g, ' ').replace(/&amp;/g, '&').replace(/&quot;/g, '"').replace(/&#x27;|&#39;/g, "'").replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/\s+/g, ' ').trim();
const escape = (value) => value.replace(/&/g, '&amp;').replace(/</g, '&lt;');

const sitemap = readFileSync(join(root, 'sitemap.xml'), 'utf8');
const locs = [...sitemap.matchAll(/<loc>([^<]+)<\/loc>/g)].map((m) => m[1].replace(origin, ''));

const jobs = locs.map((path) => {
  const lang = path.startsWith('/fr/') ? 'fr' : 'en';
  const rest = path.replace(/^\/fr\//, '/').replace(/^\/|\/$/g, '');
  const pid = rest || 'home';
  const html = readFileSync(join(root, path.replace(/^\//, ''), 'index.html'), 'utf8');
  const h1 = html.match(/<h1[^>]*>([\s\S]*?)<\/h1>/);
  const title = decode(h1 ? h1[1] : html.match(/<title>([\s\S]*?)<\/title>/)[1]);
  const section = pid.includes('/') ? pid.split('/')[0] : pid;
  return { lang, pid, title, section, path };
});

const labels = {
  en: { blog: 'Blog', glossary: 'Glossary', compare: 'Comparison', pricing: 'Pricing', 'how-it-works': 'How it works' },
  fr: { blog: 'Blog', glossary: 'Glossaire', compare: 'Comparatif', pricing: 'Tarifs', 'how-it-works': 'Comment ça marche' },
};

const card = ({ lang, title, section, path }) => {
  const size = title.length > 70 ? 60 : title.length > 46 ? 72 : 88;
  const label = labels[lang][section] || '';
  const line = lang === 'fr' ? 'Ce que vous dites, gravé dans la pierre.' : 'What you say, set in stone.';
  return `<!doctype html><html lang="${lang}"><meta charset="utf-8"><style>${fonts}
*{box-sizing:border-box;margin:0}
html,body{width:1200px;height:630px;overflow:hidden}
body{background:#0D2621 url(file://${root}media/images/spiral-dome-16x10-dark-1600.avif) 50% 50%/cover;color:#F3EEE3;font-family:"Inter",sans-serif;position:relative}
.scrim{position:absolute;inset:0;background:linear-gradient(90deg,#0D2621 0%,rgb(13 38 33/.86) 40%,rgb(13 38 33/.25) 78%,rgb(13 38 33/.1) 100%)}
.frame{position:absolute;inset:0;padding:60px 72px;display:flex;flex-direction:column;justify-content:space-between}
.top{display:flex;align-items:center;justify-content:space-between}
.brand{display:flex;align-items:center;gap:16px;color:#F3EEE3}
.mono{width:44px;height:44px}.wm{height:24px;width:auto}
.pill{padding:9px 18px;border:1px solid rgb(243 238 227/.28);border-radius:999px;font:500 18px "Mono",monospace;letter-spacing:.14em;text-transform:uppercase;color:#A9BDB4}
h1{font:400 ${size}px/1 "Instrument Serif",serif;letter-spacing:-.015em;max-width:960px;text-wrap:balance}
.foot{display:flex;align-items:center;justify-content:space-between;font:500 19px "Mono",monospace;letter-spacing:.06em;color:#A9BDB4}
.line{font:italic 400 30px "Instrument Serif",serif;letter-spacing:0;color:#F3EEE3}
</style><body><div class="scrim"></div><div class="frame">
<div class="top"><div class="brand">${monogram}${wordmark}</div>${label ? `<span class="pill">${label}</span>` : ''}</div>
<h1>${escape(title)}</h1>
<div class="foot"><span>echolith.studio${escape(path === '/' ? '' : path.replace(/\/$/, ''))}</span><span class="line">${line}</span></div>
</div></body></html>`;
};

const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 1200, height: 630 } });
let written = 0;
for (const job of jobs) {
  const file = join(tmpdir(), 'echolith-og-card.html');
  writeFileSync(file, card(job));
  await page.goto('file://' + file, { waitUntil: 'load' });
  await page.evaluate(() => document.fonts.ready);
  const out = join(root, 'assets/og', `${job.pid}-${job.lang}.jpg`);
  if (!existsSync(dirname(out))) mkdirSync(dirname(out), { recursive: true });
  writeFileSync(out, await page.screenshot({ type: 'jpeg', quality: 82 }));
  written += 1;
}
await browser.close();
console.log(`${written} images written`);
