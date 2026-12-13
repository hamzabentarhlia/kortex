import { createRequire } from 'node:module';
import { mkdirSync, rmSync, statSync, readFileSync, writeFileSync, mkdtempSync } from 'node:fs';
import { execFileSync } from 'node:child_process';
import { join, resolve } from 'node:path';
import { tmpdir } from 'node:os';
const { chromium } = createRequire(import.meta.url)('playwright');

const root = resolve(new URL('..', import.meta.url).pathname);
const base = process.env.BASE || 'http://localhost:8765';
const fps = 30;
const LIMIT = 2.5 * 1024 * 1024;
const only = process.argv.slice(2);
const langs = (process.env.LANGS || 'en fr').split(' ');
const themes = (process.env.THEMES || 'dark light').split(' ');
const ease = (k) => (k < 0.5 ? 4 * k * k * k : 1 - (-2 * k + 2) ** 3 / 2);
const span = (a, b, t) => Math.min(1, Math.max(0, (t - a) / (b - a)));

const slide = (sel, from, to, a, b) => (t, p) => p.evaluate(([sel, v]) => {
  const el = document.querySelector(sel);
  if (!el || el.value === String(v)) return;
  el.value = v;
  el.dispatchEvent(new Event('input', { bubbles: true }));
}, [sel, Math.round(from + (to - from) * ease(span(a, b, t)))]);

const scenes = {
  pipeline: {
    name: (l) => `walk-pipeline-${l}`, kind: 'scene', seconds: 16, rate: 0.5, poster: 15,
    url: (l, th) => `/scripts/media/pipeline.html?lang=${l}&theme=${th}`,
    title: ['The pipeline, one source to published pages', 'Le pipeline, d’une source aux pages publiées'],
    alt: ['One source moving through the five stages of the method: transcript, ideas, drafts, human review and published pages, recorded from the pipeline diagram on this site.', 'Une source qui traverse les cinq étapes de la méthode : transcription, idées, brouillons, relecture humaine et pages publiées, enregistrée depuis le schéma du pipeline de ce site.'],
    caption: ['The pipeline diagram from this site, played at half speed.', 'Le schéma du pipeline de ce site, joué à mi-vitesse.'],
    usage: ['/b2b/, /creators/, /ecommerce/ and the from-* pages (under the hero)'],
  },
  dashboard: {
    name: (l) => `dashboard-${l}`, kind: 'scene', seconds: 15, rate: 0.8, poster: 11,
    url: (l, th) => `/scripts/media/dashboard.html?lang=${l}&theme=${th}`,
    title: ['The client workspace, with demo data', 'L’espace client, avec des données de démo'],
    chapters: [[0, 'Dashboard', 'Tableau de bord'], [3, 'Approve a deliverable', 'Valider un livrable'], [11, 'Citation check', 'Vérification des citations']],
    alt: ['Example walkthrough of the client workspace with demo data: the dashboard, a FAQ deliverable opened and approved, then the citation check across ChatGPT, Perplexity, Gemini, Claude and Google AI Overviews.', "Exemple de l'espace client avec des données de démo : le tableau de bord, un livrable FAQ ouvert puis validé, puis la vérification des citations sur ChatGPT, Perplexity, Gemini, Claude et Google AI Overviews."],
    caption: ['Example, demo data. The client workspace: open a deliverable, approve it, then read the citation check.', "Exemple, données de démo. L'espace client : ouvrir un livrable, le valider, puis lire la vérification des citations."],
    usage: ['/method/ (first month section)'],
  },
  echo: {
    name: (l) => `echo-${l}`, kind: 'page', seconds: 14, poster: 6,
    path: '/echo-test/',
    setup: (p) => p.evaluate(() => { const f = document.querySelector('form.et'); scrollTo(0, f.getBoundingClientRect().top + scrollY - 96); return scrollY; }),
    steps: [[1, (p) => p.click('[data-et-sample]')], [3, (p) => p.click('form.et button[type=submit]')]],
    scroll: (t, y0, p) => p.evaluate(([k, y0]) => { const o = document.querySelector('[data-et-out]'); if (!o || o.hidden) return; const d = o.getBoundingClientRect().top + scrollY - 140 - y0; const span = Math.max(d, document.querySelector('[data-et-mark]').getBoundingClientRect().bottom + scrollY - innerHeight + 40 - y0); scrollTo(0, y0 + Math.max(0, span) * k); }, [ease(span(4, 12.5, t)), y0]),
    title: ['The echo test, run on its sample', 'Le test d’écho, lancé sur son exemple'],
    chapters: [[0, 'Load the sample', 'Charger l’exemple'], [3, 'Run the test', 'Lancer le test'], [6, 'Read the checks', 'Lire les vérifications']],
    alt: ['The echo test on this site scoring its built-in sample paragraph, then listing each rule it checked and marking the text.', "Le test d'écho de ce site qui note son paragraphe d'exemple, puis liste chaque règle vérifiée et annote le texte."],
    caption: ['Recorded from the echo test on this page, with its built-in sample.', "Enregistré depuis le test d'écho de cette page, avec son exemple intégré."],
    usage: ['/echo-test/ (under the hero)', '/resources/ (tools)'],
  },
  calc: {
    name: (l) => `calc-${l}`, kind: 'page', seconds: 15, poster: 13,
    path: '/pricing/',
    setup: (p) => p.evaluate(() => { const s = document.querySelector('.calc2'); scrollTo(0, s.getBoundingClientRect().top + scrollY - 48); return scrollY; }),
    steps: [],
    tick: [slide('#cx-videos', 1, 3, 1, 4), slide('#cx-hours', 6, 12, 4.5, 8), slide('#cx-rate', 60, 120, 9, 12.5)],
    title: ['The cost calculator, three inputs', 'Le calculateur de coût, trois réglages'],
    chapters: [[0, 'Sources per month', 'Sources par mois'], [4.5, 'Hours per piece', 'Heures par contenu'], [9, 'Hourly rate', 'Taux horaire']],
    alt: ['The cost calculator on the pricing page: three sliders for sources per month, hours per piece and hourly rate, with the in-house cost and the matching Echolith plan updating as they move.', "Le calculateur de la page tarifs : trois curseurs pour les sources par mois, les heures par contenu et le taux horaire, avec le coût en interne et la formule Echolith qui se mettent à jour."],
    caption: ['Recorded from the calculator on the pricing page.', 'Enregistré depuis le calculateur de la page tarifs.'],
    usage: ['/resources/ (tools)'],
  },
};

async function sceneFrames(sc, lang, theme, dir) {
  const browser = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] });
  const tab = await browser.newPage({ viewport: { width: 1280, height: 720 }, deviceScaleFactor: 1.5, colorScheme: theme });
  await tab.goto(base + sc.url(lang, theme));
  await tab.evaluate(() => document.fonts.ready);
  const n = Math.round(sc.seconds * fps);
  for (let i = 0; i < n; i++) {
    const time = Math.min((i / fps) * sc.rate, sc.seconds * sc.rate - 0.001);
    await tab.evaluate((ms) => document.getAnimations().forEach((a) => { a.pause(); a.currentTime = ms; }), time * 1000);
    await tab.screenshot({ path: join(dir, `f_${String(i).padStart(5, '0')}.jpg`), type: 'jpeg', quality: 92 });
  }
  await browser.close();
}

async function pageFrames(sc, lang, theme, dir) {
  const browser = await chromium.launch();
  const ctx = await browser.newContext({ viewport: { width: 1280, height: 720 }, deviceScaleFactor: 1.5, colorScheme: theme });
  await ctx.addInitScript((th) => { try { localStorage.setItem('kx-consent', 'declined'); localStorage.setItem('kx-theme', th); } catch (e) { } }, theme);
  const page = await ctx.newPage();
  await page.clock.install({ time: new Date('2026-11-20T10:00:00Z') });
  await page.goto(base + (lang === 'fr' ? '/fr' : '') + sc.path, { waitUntil: 'load' });
  await page.addStyleTag({ content: '.site-header,.thread,.rail,.consent,.ambient-line{display:none!important}html{scroll-behavior:auto!important}' });
  await page.evaluate(() => document.fonts.ready);
  await page.clock.runFor(1500);
  const y0 = await sc.setup(page);
  await page.clock.runFor(1200);
  const queue = [...sc.steps];
  const n = Math.round(sc.seconds * fps);
  for (let i = 0; i < n; i++) {
    const t = i / fps;
    while (queue.length && queue[0][0] <= t) await queue.shift()[1](page);
    for (const f of sc.tick || []) await f(t, page);
    if (sc.scroll) await sc.scroll(t, y0, page);
    await page.clock.runFor(Math.round(1000 / fps));
    await page.screenshot({ path: join(dir, `f_${String(i).padStart(5, '0')}.jpg`), type: 'jpeg', quality: 92 });
  }
  await browser.close();
}

function encode(dir, name, poster) {
  for (const crf of [42, 46, 50]) {
    execFileSync(join(root, 'scripts/encode-media.sh'), [dir, name, String(fps), '1080 720', String(poster)], { env: { ...process.env, AV1_CRF: String(crf), H264_CRF: String(crf - 14) }, stdio: 'inherit' });
    const big = ['1080', '720'].flatMap((h) => ['av1', 'h264'].map((c) => statSync(join(root, 'media/video', `${name}-${h}.${c}.mp4`)).size)).filter((s) => s > LIMIT);
    if (!big.length) return;
  }
  throw new Error(`${name} stays over 2.5 MB`);
}

function register(key, sc, lang) {
  const path = join(root, 'media/manifest.json');
  const m = JSON.parse(readFileSync(path, 'utf8'));
  const name = sc.name(lang);
  const fr = lang === 'fr' ? 1 : 0;
  const entry = {
    name, light: `${name}-light`, title: sc.title[fr], chapters: (sc.chapters || []).map(([t, en, frl]) => [t, fr ? frl : en]), width: 1920, height: 1080, heights: [1080, 720], decorative: false,
    alt_en: fr ? '' : sc.alt[0], alt_fr: fr ? sc.alt[1] : '',
    caption_en: fr ? '' : sc.caption[0], caption_fr: fr ? sc.caption[1] : '',
    credit: 'Echolith', license: 'Owned by Echolith (rendered in-house)',
    source: `${sc.kind === 'scene' ? 'scripts/media/' + key + '.html' : 'the ' + sc.path + ' page on this site'}, recorded with scripts/render-videos.mjs, ${lang.toUpperCase()}`,
    usage: sc.usage, seconds: sc.seconds, speech: false,
  };
  const i = m.videos.findIndex((v) => v.name === name);
  if (i < 0) m.videos.push(entry); else m.videos[i] = entry;
  writeFileSync(path, JSON.stringify(m, null, 2) + '\n');
}

for (const [key, sc] of Object.entries(scenes)) {
  if (only.length && !only.includes(key)) continue;
  for (const lang of langs) {
    for (const theme of themes) {
      if (process.env.REGISTER_ONLY) continue;
      const dir = mkdtempSync(join(tmpdir(), 'rv-'));
      const name = sc.name(lang) + (theme === 'light' ? '-light' : '');
      await (sc.kind === 'scene' ? sceneFrames : pageFrames)(sc, lang, theme, dir);
      encode(dir, name, sc.poster);
      rmSync(dir, { recursive: true, force: true });
      console.log(`${name} done`);
    }
    register(key, sc, lang);
  }
}
