import { readFileSync, writeFileSync, readdirSync, statSync, mkdirSync, renameSync, copyFileSync, existsSync, rmSync } from 'node:fs';
import { execFileSync } from 'node:child_process';
import { join, resolve, extname, basename } from 'node:path';

const root = resolve(new URL('..', import.meta.url).pathname);
const incoming = join(root, 'media/incoming');
const done = join(incoming, '.done');
const owner = join(root, 'media/owner');
const captions = join(root, 'media/captions');
const videoDir = join(root, 'media/video');
const manifestPath = join(root, 'media/manifest.json');
const shotsData = JSON.parse(readFileSync(join(root, 'data/shots.json'), 'utf8'));
const shots = Object.fromEntries(shotsData.shots.map((s) => [s.slot, s]));
const explainer = JSON.parse(readFileSync(join(root, 'data/explainer.json'), 'utf8'));
const MB = 1024 * 1024;
const VIDEO = new Set(['.mp4', '.mov', '.webm', '.mkv', '.m4v']);

const ff = (args) => execFileSync('ffmpeg', ['-y', '-loglevel', 'error', ...args], { stdio: 'inherit' });
const probe = (f) => +execFileSync('ffprobe', ['-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]).toString().trim();
const manifest = () => JSON.parse(readFileSync(manifestPath, 'utf8'));
const save = (m) => writeFileSync(manifestPath, JSON.stringify(m, null, 2) + '\n');

function doc() {
  const head = `# Echolith shot list

Twelve abstract loops to film or generate. Each one has a slot on the site. Slots with a stand-in play a self-rendered loop until the footage arrives; the others add a band under the hero of their page, and the band is built only once the file exists, so nothing empty ships.

Rules for every shot:

- No faces, no readable text, no logos, no brand marks, no screens.
- One slow move per shot, no camera shake, no cuts. The site plays these behind text.
- 16:9, 1920x1080 or larger, 24 or 30 fps. Silent: audio is stripped at encode.
- Zellige grade: malachite shadows (close to #0D2621), parchment highlights (close to #F3EEE3), one saffron accent (close to #F2B035) from the light source. \`scripts/ingest-media.mjs\` applies the grade, so deliver the clip ungraded or lightly graded.
- Loop point: film or generate at least 0.6 s longer than the duration. The ingest cuts at the loop point and crossfades the last 0.6 s into the first frame, so the join is invisible.

How to add a shot: drop the file into \`media/incoming/\` named after its slot (for example \`media/incoming/film-dust.mp4\`), run \`node scripts/ingest-media.mjs\`, then \`python3 src/build.py\`. The script trims, loops, grades, encodes AV1 and H.264 at 1080p and 720p, writes AVIF, WebP and JPEG posters, records the file in \`media/manifest.json\` and checks the media budget (under 45 MB in total, no file over 8 MB).

Loop shots (\`loop-*\`) start from one of the brand stills in \`media/incoming/images/\` (the \`still\` named in the table). Generate image-to-video from that still at 16:9, then drop the clip into \`media/incoming/\` as \`loop-hero.mp4\` and so on. After the build, the clip plays over the still in every slot that still fills, cropped to the slot by its focal point in \`media/images/focal.json\`. The still stays visible as the poster until the clip plays, and stays in place for reduced motion and Save-Data.

The founder explainer uses the same folder: \`founder-explainer-en.mp4\`, \`founder-explainer-fr.mp4\`, captions as \`founder-explainer-en.vtt\` and \`founder-explainer-fr.vtt\`, chapters as \`founder-explainer-en-chapters.vtt\` and \`founder-explainer-fr-chapters.vtt\`. The about page swaps its "in preparation" state for the player, chapter list and transcript once a video and its captions exist.

| # | Slot | Where it plays | Duration | Loop point | Framing | Motion | Mood |
|---|---|---|---|---|---|---|---|
`;
  const rows = shotsData.shots.map((s, i) => `| ${i + 1} | \`${s.slot}\`${s.still ? ` (still: \`${s.still}\`)` : ''} | ${s.where} | ${s.seconds} s | cut at ${s.loop.cut.toFixed(1)} s, ${s.loop.crossfade} s crossfade into 0.0 s | ${s.framing} | ${s.motion} | ${s.mood} |`).join('\n');
  const prompts = shotsData.shots.map((s, i) => `${i + 1}. \`${s.slot}\` (${s.seconds} s, loop at ${s.loop.cut.toFixed(1)} s): ${s.prompt}`).join('\n\n');
  writeFileSync(join(root, 'docs/media/SHOT-LIST.md'), `${head}${rows}\n\n## Text-to-video prompts (Veo, Runway, Kling)\n\nPaste as written. Each prompt carries the grade, the duration and the exclusions.\n\n${prompts}\n`);
  console.log('docs/media/SHOT-LIST.md written');
}

function posters(src, name, at) {
  const png = join(videoDir, `${name}-poster.png`);
  ff(['-ss', String(at), '-i', src, '-frames:v', '1', png]);
  execFileSync('python3', ['-c', `import sys
from PIL import Image
p=sys.argv[1];s=p[:-4]
i=Image.open(p).convert("RGB")
if i.width>1600:i=i.resize((1600,round(i.height*1600/i.width)),Image.LANCZOS)
i.save(s+".jpg",quality=72,optimize=True,progressive=True);i.save(s+".webp",quality=70,method=6);i.save(s+".avif",quality=48,speed=4)`, png]);
  rmSync(png);
}

function film(file, slot) {
  const shot = shots[slot];
  const { cut, crossfade: x } = shot.loop;
  const len = probe(file);
  if (len < cut + x) throw new Error(`${slot}: ${len.toFixed(1)} s is shorter than ${cut + x} s`);
  mkdirSync(owner, { recursive: true });
  const out = join(owner, `${slot}.mp4`);
  const scale = 'scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,setsar=1';
  const graph = `[0:v]${scale},${shotsData.grade},split[a][b];[a]trim=${x}:${cut + x},setpts=PTS-STARTPTS[main];[b]trim=0:${x},setpts=PTS-STARTPTS[head];[main][head]xfade=transition=fade:duration=${x}:offset=${cut - x},format=yuv420p[v]`;
  ff(['-i', file, '-filter_complex', graph, '-map', '[v]', '-an', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '16', out]);
  const m = manifest();
  if (!(m.owner_slots || []).some((o) => o.slot === slot)) {
    m.owner_slots = [...(m.owner_slots || []), { slot, where: shot.where }];
    save(m);
  }
  execFileSync(join(root, 'scripts/encode-media.sh'), [out, slot, '30', '1080 720', String(cut / 2)], { stdio: 'inherit' });
}

function talk(file, lang) {
  const name = `${explainer.slot}-${lang}`;
  const len = probe(file);
  const audio = 96;
  const kbps = Math.max(300, Math.floor((7.5 * 8 * 1024) / len) - audio);
  const out = join(videoDir, `${name}-720.h264.mp4`);
  const vf = 'scale=-2:720:flags=lanczos,format=yuv420p';
  const common = ['-i', file, '-vf', vf, '-c:v', 'libx264', '-preset', 'veryfast', '-b:v', `${kbps}k`, '-pix_fmt', 'yuv420p'];
  ff([...common, '-pass', '1', '-passlogfile', join(incoming, '.pass'), '-an', '-f', 'mp4', '/dev/null']);
  ff([...common, '-pass', '2', '-passlogfile', join(incoming, '.pass'), '-c:a', 'aac', '-b:a', `${audio}k`, '-ac', '1', '-movflags', '+faststart', out]);
  for (const f of readdirSync(incoming)) if (f.startsWith('.pass')) rmSync(join(incoming, f));
  posters(out, name, Math.min(3, len / 2));
  const t = { en: ['How Echolith works, in Hamza\'s words', 'Hamza Bentarhlia, founder of Echolith, explains how the studio works.'], fr: ['Comment fonctionne Echolith, par Hamza', 'Hamza Bentarhlia, fondateur d\'Echolith, explique le fonctionnement du studio.'] }[lang];
  const m = manifest();
  const entry = {
    name, width: 1280, height: 720, heights: [720], decorative: false, title: t[0],
    alt_en: lang === 'en' ? t[1] : '', alt_fr: lang === 'fr' ? t[1] : '', caption_en: '', caption_fr: '',
    credit: 'Hamza Bentarhlia', license: 'Owner\'s own footage, supplied by the founder', source: `media/incoming/${basename(file)}`,
    usage: ['/about/ (founder explainer)'], seconds: Math.round(len), speech: true,
  };
  m.videos = m.videos.filter((v) => v.name !== name).concat(entry);
  save(m);
}

function vtt(file) {
  const text = readFileSync(file, 'utf8');
  if (!text.startsWith('WEBVTT')) throw new Error(`${basename(file)} does not start with WEBVTT`);
  mkdirSync(captions, { recursive: true });
  copyFileSync(file, join(captions, basename(file)));
}

function budget() {
  let total = 0;
  const over = [];
  const walk = (d) => readdirSync(d).forEach((f) => {
    if (f.startsWith('.')) return;
    const p = join(d, f);
    const s = statSync(p);
    if (s.isDirectory()) { if (p !== incoming && p !== owner && p !== join(root, 'media/images')) walk(p); return; }
    total += s.size;
    if (s.size > 8 * MB) over.push(`${p.slice(root.length + 1)} ${(s.size / MB).toFixed(1)} MB`);
  });
  walk(join(root, 'media'));
  console.log(`media/: ${(total / MB).toFixed(1)} MB of 45 MB`);
  over.forEach((o) => console.log(`over 8 MB: ${o}`));
  return total < 45 * MB && !over.length;
}

if (process.argv.includes('--doc')) { doc(); process.exit(0); }
mkdirSync(incoming, { recursive: true });
const files = readdirSync(incoming).filter((f) => !f.startsWith('.') && f !== 'README.md');
const order = (f) => (extname(f) === '.vtt' ? 1 : 0);
let n = 0;
for (const f of files.sort((a, b) => order(a) - order(b))) {
  const p = join(incoming, f);
  const ext = extname(f).toLowerCase();
  const stem = basename(f, ext);
  const talkMatch = stem.match(new RegExp(`^${explainer.slot}-(en|fr)$`));
  if (ext === '.vtt' && stem.startsWith(explainer.slot)) vtt(p);
  else if (VIDEO.has(ext) && shots[stem]) film(p, stem);
  else if (VIDEO.has(ext) && talkMatch) talk(p, talkMatch[1]);
  else { console.log(`skipped ${f}: no slot named ${stem}`); continue; }
  mkdirSync(done, { recursive: true });
  renameSync(p, join(done, f));
  console.log(`ingested ${f}`);
  n++;
}
console.log(`${n} file(s) ingested`);
process.exit(budget() ? 0 : 1);
