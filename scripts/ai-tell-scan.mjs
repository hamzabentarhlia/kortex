import { readdirSync, readFileSync, statSync, existsSync } from "node:fs";
import { join, extname, dirname, resolve, relative } from "node:path";

const root = resolve(process.argv[2] || ".");
const skip = new Set(["node_modules", ".git", ".audit", "docs", "scripts", "dist", "media", "src", "__pycache__"]);
const all = [];
const walk = (d) => {
  for (const n of readdirSync(d)) {
    if (skip.has(n)) continue;
    const p = join(d, n);
    if (/^google[0-9a-f]+\.html$/.test(n)) continue;
    statSync(p).isDirectory() ? walk(p) : all.push(p);
  }
};
walk(root);

const html = all.filter((f) => extname(f) === ".html");
const css = all.filter((f) => extname(f) === ".css");
const textFiles = all.filter((f) => [".html", ".js", ".json", ".xml", ".txt", ".md", ".css", ".webmanifest"].includes(extname(f)));
const fails = [];
const warns = [];
const rel = (f) => "/" + relative(root, f).replace(/\\/g, "/");
const fail = (f, id, msg) => fails.push(`${id} ${rel(f)} ${msg}`);
const warn = (f, id, msg) => warns.push(`${id} ${rel(f)} ${msg}`);

const imageryDoc = join(root, "docs/media/IMAGERY.md");
const imagery = existsSync(imageryDoc) ? [...readFileSync(imageryDoc, "utf8").matchAll(/`\/?((?:media|assets)\/[^`\s]+)`/g)].map((m) => m[1]) : [];
const listed = (u) => {
  const p = u.replace(/^https?:\/\/[^/]+/, "").replace(/^\//, "").split(/[?#]/)[0];
  return imagery.some((e) => (e.endsWith("*") ? p.startsWith(e.slice(0, -1)) : p === e));
};
const imgPaths = (src) => {
  const out = [];
  for (const m of src.matchAll(/<(?:img|source)\b[^>]*>/gi)) {
    for (const a of m[0].matchAll(/\b(src|srcset)=["']([^"']+)["']/gi)) {
      if (/^data:/.test(a[2])) continue;
      if (/^<source/i.test(m[0]) && a[1].toLowerCase() === "src") continue;
      for (const part of a[1].toLowerCase() === "srcset" ? a[2].split(",") : [a[2]]) {
        const u = part.trim().split(/\s+/)[0];
        if (u && /\.(avif|webp|jpe?g|png|gif|svg)$/i.test(u.split(/[?#]/)[0])) out.push(u);
      }
    }
  }
  return out;
};

const bannedPhrases = [
  "ai-powered", "supercharge", "unlock the", "elevate your", "seamless", "robust", "game-changer",
  "game changer", "cutting-edge", "revolutionize", "leverage", "delve", "in today's", "fast-paced",
  "dive in", "ever-evolving", "tapestry", "next-level", "take your", "empower", "unleash", "harness",
  "synergy", "world-class", "state-of-the-art", "turnkey", "end-to-end solution"
];
const genericCtas = ["get started", "learn more", "submit", "click here", "read more", "sign up", "start now", "discover more", "explore"];
const bannedFonts = ["inter", "roboto", "poppins", "montserrat", "space grotesk", "open sans", "lato", "dm sans", "plus jakarta sans"];
const placeholders = [/your-domain\.com/i, /lorem ipsum/i, /john doe/i, /jane doe/i, /example\.com/i, /company name here/i, /\bTODO\b/, /\bTBD\b/, /coming soon/i];
const voidTags = new Set(["area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"]);
const numWords = { one: 1, two: 2, three: 3, four: 4, five: 5, six: 6, seven: 7, un: 1, deux: 2, trois: 3, quatre: 4, cinq: 5, sept: 7 };

const segmentsOf = (src) => {
  const clean = src.replace(/<!--[\s\S]*?-->/g, "").replace(/<script[\s\S]*?<\/script>/gi, "").replace(/<style[\s\S]*?<\/style>/gi, "");
  const out = [];
  const stack = [];
  const re = /<(\/?)([a-z][a-z0-9-]*)([^>]*)>|([^<]+)/gi;
  let m;
  while ((m = re.exec(clean))) {
    if (m[4] !== undefined) {
      const t = m[4].replace(/&nbsp;/g, " ").replace(/&[a-z#0-9]+;/gi, " ").replace(/\s+/g, " ").trim();
      if (t) out.push({ t, chrome: stack.some((s) => s === "nav" || s === "header" || s === "footer") });
      continue;
    }
    const tag = m[2].toLowerCase();
    if (voidTags.has(tag) || /\/\s*$/.test(m[3])) continue;
    if (m[1] === "/") {
      const i = stack.lastIndexOf(tag);
      if (i >= 0) stack.length = i;
    } else stack.push(tag);
  }
  return out;
};

const hue = (hex) => {
  let h = hex.replace("#", "");
  if (h.length === 3) h = [...h].map((c) => c + c).join("");
  const r = parseInt(h.slice(0, 2), 16) / 255, g = parseInt(h.slice(2, 4), 16) / 255, b = parseInt(h.slice(4, 6), 16) / 255;
  const mx = Math.max(r, g, b), mn = Math.min(r, g, b), d = mx - mn;
  if (d === 0) return { h: 0, s: 0 };
  const l = (mx + mn) / 2;
  const s = d / (1 - Math.abs(2 * l - 1));
  let hh = mx === r ? ((g - b) / d) % 6 : mx === g ? (b - r) / d + 2 : (r - g) / d + 4;
  return { h: (hh * 60 + 360) % 360, s };
};

const checkCss = (f, src) => {
  for (const m of src.matchAll(/(linear|radial|conic)-gradient\(([^;]*?)\)\s*[;}]/gi)) {
    for (const c of m[2].matchAll(/#([0-9a-f]{6}|[0-9a-f]{3})\b/gi)) {
      const { h, s } = hue("#" + c[1]);
      if (h >= 235 && h <= 300 && s > 0.3) fail(f, "T01", `purple/blue gradient stop #${c[1]}`);
    }
  }
  if (/background-clip:\s*text/i.test(src)) fail(f, "T01", "gradient text");
  const bd = (src.match(/backdrop-filter/gi) || []).length;
  if (bd > 2) fail(f, "T18", `${bd} backdrop-filter uses`);
  const fam = [...src.matchAll(/font-family:\s*([^;}]+)/gi)].flatMap((m) => m[1].split(",").map((x) => x.replace(/["']/g, "").trim().toLowerCase()));
  for (const b of bannedFonts) if (fam.includes(b)) fail(f, "T02", `banned font ${b}`);
  const glows = (src.match(/box-shadow:[^;]*0 0 \d{2,}px/gi) || []).length;
  if (glows > 3) fail(f, "T06", `${glows} glow shadows`);
};

let engines = null;
const enginesPath = join(root, "data", "engines.json");
if (existsSync(enginesPath)) engines = JSON.parse(readFileSync(enginesPath, "utf8"));
else warns.push("F08 /data/engines.json missing");
const validEngineCounts = engines ? new Set([engines.engines.length, ...Object.values(engines.byTier || {}).map((v) => (Array.isArray(v) ? v.length : v))]) : null;

const titles = new Map();
const descs = new Map();

for (const f of html) {
  const src = readFileSync(f, "utf8");
  const segs = segmentsOf(src);
  const text = segs.map((s) => s.t).join(" ");
  const words = text.split(" ").filter(Boolean).length;
  const isStub = /http-equiv=["']refresh["']/i.test(src) || /noindex/i.test(src);
  const isEditorial = /blog|article|journal|glossary/i.test(rel(f));

  const emoji = text.match(/\p{Extended_Pictographic}/gu) || [];
  if (emoji.length) fail(f, "T05", `emoji in visible text: ${[...new Set(emoji)].join("")}`);

  const dashes = (text.match(/—/g) || []).length;
  if (words > 0 && dashes / (words / 300) > 1.2) fail(f, "T09", `em dash density ${(dashes / (words / 300)).toFixed(1)} per 300 words`);
  const lower = text.toLowerCase();
  for (const p of bannedPhrases) if (lower.includes(p)) fail(f, "T09", `banned phrase "${p}"`);

  const srcNoScripts = src.replace(/<script(?![^>]*ld\+json)[\s\S]*?<\/script>/gi, "");
  for (const re of placeholders) if (re.test(srcNoScripts)) fail(f, "T08", `placeholder ${re}`);
  if (/\bAcme\b/i.test(text) && !/fictional|sample data|illustrative|fictive|donnees d'exemple|données d'exemple|illustratif/i.test(text)) fail(f, "F11", "Acme demo data without a visible fictional/sample label");
  if (/kortexlab\.me/i.test(src)) fail(f, "F07", "reference to kortexlab.me");
  if (/kortex/i.test(text) && !/blog-/.test(f)) warn(f, "T08", "legacy brand string KORTEX");

  const toolText = engines ? engines.engines.reduce((t, e) => t.replace(new RegExp(`\\b${e}\\b`, "gi"), ""), text) : text;
  if (!isEditorial && /\b(n8n|whisper|gemini|odoo)\b/i.test(toolText)) fail(f, "F09", "commodity tool name on a commercial surface");

  if (/0\s?1\s?2\s?3\s?4\s?5\s?6\s?7\s?8\s?9/.test(text)) fail(f, "F03", "odometer digit reel present in raw HTML text");

  const main = segs.filter((s) => !s.chrome && s.t.length >= 12).map((s) => s.t);
  const counts = new Map();
  for (const t of main) counts.set(t, (counts.get(t) || 0) + 1);
  const dups = [...counts].filter(([, n]) => n >= 2);
  const longDups = dups.filter(([t]) => t.length >= 40);
  if (dups.length >= 3) fail(f, "F02", `duplicated text blocks (${dups.length}), e.g. "${dups[0][0].slice(0, 48)}"`);
  else if (longDups.length) fail(f, "F02", `duplicated paragraph "${longDups[0][0].slice(0, 48)}"`);

  const sectionNos = [...src.matchAll(/data-section-no=["'](\d+)["']/g)].map((m) => Number(m[1]));
  const jumps = (src.match(/data-jump-to=/g) || []).length;
  if (sectionNos.length) {
    sectionNos.forEach((n, i) => {
      if (n !== i + 1) fail(f, "F01", `section number ${String(n).padStart(2, "0")} at position ${i + 1}`);
    });
    if (jumps && jumps !== sectionNos.length) fail(f, "F01", `${sectionNos.length} numbered sections but ${jumps} jump-nav links`);
  } else {
    const loose = [...src.matchAll(/<([a-z0-9]+)[^>]*>\s*(\d{2})\s*<\/\1>/gi)].map((m) => m[2]);
    const seen = new Map();
    for (const n of loose) seen.set(n, (seen.get(n) || 0) + 1);
    const rep = [...seen].filter(([, c]) => c > 1);
    if (rep.length) warn(f, "F01", `repeated numeric markers ${rep.map(([n, c]) => `${n}x${c}`).join(" ")}; use data-section-no`);
    if (loose.length && jumps) warn(f, "F01", "jump-nav present but sections lack data-section-no");
  }

  for (const m of src.matchAll(/<td\b[^>]*>([\s\S]*?)<\/td>/gi)) {
    const inner = m[1];
    const visible = inner.replace(/<[^>]+>/g, "").replace(/&nbsp;/g, "").trim();
    if (!visible && !/aria-label|sr-only|visually-hidden|<title>/i.test(inner)) {
      fail(f, "F04", "table cell without text equivalent");
      break;
    }
  }

  const alts = [...src.matchAll(/<img\b[^>]*\balt=["']([^"']{10,})["']/gi)].map((m) => m[1].trim().toLowerCase());
  const altCounts = new Map();
  for (const a of alts) altCounts.set(a, (altCounts.get(a) || 0) + 1);
  for (const [a, n] of altCounts) if (n > 1) fail(f, "F05", `alt text repeated ${n} times: "${a.slice(0, 40)}"`);
  for (const fig of src.matchAll(/<figure\b[\s\S]*?<\/figure>/gi)) {
    const alt = (fig[0].match(/\balt=["']([^"']*)["']/i) || [])[1];
    const cap = (fig[0].match(/<figcaption[^>]*>([\s\S]*?)<\/figcaption>/i) || [])[1];
    if (alt && cap && cap.replace(/<[^>]+>/g, "").trim().toLowerCase() === alt.trim().toLowerCase()) fail(f, "F05", "figcaption repeats alt text");
  }

  const formSigs = new Map();
  for (const fm of src.matchAll(/<form\b[\s\S]*?<\/form>/gi)) {
    const sig = fm[0].replace(/<(?!input|button|textarea|select)[^>]+>/gi, "").replace(/\s+/g, " ").trim();
    formSigs.set(sig, (formSigs.get(sig) || 0) + 1);
  }
  for (const [, n] of formSigs) if (n > 1) fail(f, "F06", `identical form rendered ${n} times`);

  if (engines) {
    for (const m of text.matchAll(/\b(\d+|one|two|three|four|five|six|seven|un|deux|trois|quatre|cinq|sept)\s+(?:AI\s+|IA\s+)?(?:answer\s+|de\s+réponse\s+)?(engines|moteurs)\b/gi)) {
      const n = /^\d+$/.test(m[1]) ? Number(m[1]) : numWords[m[1].toLowerCase()];
      if (!validEngineCounts.has(n)) fail(f, "F08", `"${m[0]}" does not match data/engines.json`);
    }
  }

  if (/pricing/i.test(rel(f))) {
    if (!/\bVAT\b|\bTVA\b/.test(text)) fail(f, "F13", "pricing page lacks a VAT/TVA note");
    if (!/\bUSD\b|\$|dollar/i.test(text)) fail(f, "F13", "pricing page lacks a USD billing note");
  }

  if (/(^|\/)stone(\/index)?\.html$/.test(rel(f))) {
    if (!/http-equiv=["']refresh["']/i.test(src)) fail(f, "F12", "stone stub lacks meta refresh");
    if (!/rel=["']canonical["'][^>]+echo-test/i.test(src)) fail(f, "F12", "stone stub canonical must point to /echo-test/");
    if (/noindex/i.test(src)) fail(f, "F12", "stone stub must not be noindex");
  }

  const title = (src.match(/<title>([\s\S]*?)<\/title>/i) || [])[1]?.trim();
  const desc = (src.match(/<meta[^>]+name=["']description["'][^>]+content=["']([^"']*)["']/i) || [])[1]?.trim();
  const h1 = (src.match(/<h1[\s>]/gi) || []).length;
  if (!isStub) {
    if (h1 !== 1) fail(f, "T13", `h1 count ${h1}`);
    if (!title) fail(f, "T12", "missing title");
    else {
      if (title.length > 62) fail(f, "T12", `title ${title.length} chars`);
      if (titles.has(title)) fail(f, "T12", `duplicate title with ${titles.get(title)}`);
      titles.set(title, rel(f));
    }
    if (!desc) fail(f, "T12", "missing meta description");
    else {
      if (desc.length < 110 || desc.length > 165) fail(f, "T12", `description ${desc.length} chars`);
      if (descs.has(desc)) fail(f, "T12", `duplicate description with ${descs.get(desc)}`);
      descs.set(desc, rel(f));
    }
    if (!/<link[^>]+rel=["']canonical["']/i.test(src)) fail(f, "T12", "missing canonical");
    if (!/property=["']og:image["']/i.test(src)) fail(f, "T12", "missing og:image");
    if (!/hreflang=/i.test(src)) warn(f, "T12", "no hreflang");
    if (!/application\/ld\+json/i.test(src)) warn(f, "T12", "no JSON-LD");
  }

  for (const m of src.matchAll(/<img\b[^>]*>/gi)) {
    const tag = m[0];
    if (!/\balt=/.test(tag)) fail(f, "T12", "img without alt");
    else if (/alt=["'](image|photo|picture|img|screenshot)["']/i.test(tag)) warn(f, "T12", "weak alt text");
    if (!/\bwidth=/.test(tag) || !/\bheight=/.test(tag)) warn(f, "T13", "img without width/height");
  }
  if ((src.match(/\sstyle=["']/gi) || []).length > 6) fail(f, "T13", "more than 6 inline style attributes");
  for (const m of src.matchAll(/<!--\s*(hero|features?|testimonials?|pricing|cta|footer|header|nav|section[^>]*|faq)\s*-->/gi)) fail(f, "T13", `section label comment ${m[0]}`);
  if (/<div[^>]+onclick=/i.test(src)) fail(f, "T13", "clickable div");

  for (const m of src.matchAll(/<a\b[^>]*href=["']([^"']*)["'][^>]*>([\s\S]*?)<\/a>/gi)) {
    const href = m[1].trim();
    const label = m[2].replace(/<[^>]+>/g, " ").replace(/\s+/g, " ").trim().toLowerCase().replace(/[→>›»]/g, "").trim();
    if (href === "#" || href === "" || /^javascript:/i.test(href)) fail(f, "T14", `dead link "${label}"`);
    if (genericCtas.includes(label)) fail(f, "T15", `generic CTA "${label}"`);
    if (/^(https?:|mailto:|tel:|#)/i.test(href) || href.startsWith("//")) continue;
    const clean = href.split("#")[0].split("?")[0];
    if (!clean) continue;
    const base = clean.startsWith("/") ? join(root, clean) : join(dirname(f), clean);
    const ok = (existsSync(base) && statSync(base).isFile()) || existsSync(join(base, "index.html")) || existsSync(base + ".html");
    if (!ok) fail(f, "T14", `broken internal link ${href}`);
  }
  for (const m of src.matchAll(/<button\b[^>]*>([\s\S]*?)<\/button>/gi)) {
    const label = m[1].replace(/<[^>]+>/g, " ").replace(/\s+/g, " ").trim().toLowerCase();
    if (genericCtas.includes(label)) fail(f, "T15", `generic button "${label}"`);
  }
  if (/data-lang=["'](es|de|ar)["']/i.test(src) || /hreflang=["'](es|de|ar)/i.test(src)) fail(f, "T26", "dropped language remnant");
  if (/data-scramble|id=["']webgl-canvas["']|neural/i.test(src)) warn(f, "T24", "scramble text or neural canvas");
  if (/<html[^>]+lang=["']fr/i.test(src)) {
    const raw = src.replace(/<script[\s\S]*?<\/script>/gi, "").replace(/<style[\s\S]*?<\/style>/gi, "").replace(/<[^>]+>/g, "|");
    if (/\p{L} [:;!?»]/u.test(raw) || /« \p{L}/u.test(raw)) warn(f, "T26", "French punctuation needs no-break space");
  }
  if (/fonts\.googleapis\.com/i.test(src)) warn(f, "T02", "Google Fonts request; self-host instead");
  for (const m of src.matchAll(/<link[^>]+fonts\.googleapis\.com[^>]*>/gi)) for (const b of bannedFonts) if (new RegExp(`family=${b.replace(/ /g, "\\+")}[:&"]`, "i").test(m[0])) fail(f, "T02", `banned font ${b}`);
  for (const m of src.matchAll(/<style[^>]*>([\s\S]*?)<\/style>/gi)) checkCss(f, m[1]);
  for (const u of new Set(imgPaths(src))) if (!listed(u)) fail(f, "T07", `image ${u} is not listed in docs/media/IMAGERY.md`);
}

for (const f of css) checkCss(f, readFileSync(f, "utf8"));

for (const f of textFiles) {
  const src = readFileSync(f, "utf8");
  if (/\b(GHOST|SWARM|TITAN)\b/.test(src)) fail(f, "F10", "retired tier name GHOST/SWARM/TITAN");
  if (extname(f) !== ".html" && /kortexlab\.me/i.test(src)) fail(f, "F07", "reference to kortexlab.me");
}

const sitemap = join(root, "sitemap.xml");
if (existsSync(sitemap)) {
  const s = readFileSync(sitemap, "utf8");
  if (/<loc>[^<]*\/stone\/?<\/loc>/i.test(s)) fail(sitemap, "F12", "sitemap still lists /stone/");
}

console.log(`files scanned: ${html.length} html, ${css.length} css`);
for (const w of warns) console.log("WARN", w);
for (const x of fails) console.log("FAIL", x);
console.log(`\n${fails.length} fail, ${warns.length} warn`);
process.exit(fails.length ? 1 : 0);
