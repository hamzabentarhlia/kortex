import { readFileSync, writeFileSync, existsSync } from "node:fs";
import { execFileSync } from "node:child_process";
import { join } from "node:path";

const root = process.cwd();
const out = process.argv[2] || "docs/audit/PAGE-INVENTORY.md";
const sitemap = readFileSync(join(root, "sitemap.xml"), "utf8");
const urls = [...sitemap.matchAll(/<loc>https:\/\/echolith\.studio([^<]*)<\/loc>/g)].map((m) => m[1]);
urls.push("/404.html");

let scan = "";
try {
  scan = execFileSync("node", ["scripts/ai-tell-scan.mjs", "."], { encoding: "utf8", maxBuffer: 64 << 20 });
} catch (e) {
  scan = e.stdout;
}
const fails = new Map();
for (const line of scan.split("\n")) {
  const m = line.match(/^FAIL (\S+) (\S+)/);
  if (!m) continue;
  const k = m[2];
  if (!fails.has(k)) fails.set(k, new Map());
  const f = fails.get(k);
  f.set(m[1], (f.get(m[1]) || 0) + 1);
}

const strip = (s) => s.replace(/<[^>]+>/g, " ").replace(/&[a-z#0-9]+;/gi, " ").replace(/\s+/g, " ").trim();
const cell = (s) => String(s).replace(/\|/g, "/").slice(0, 70);

const rows = [];
for (const u of urls) {
  const file = u.endsWith(".html") ? join(root, u) : join(root, u, "index.html");
  if (!existsSync(file)) {
    rows.push([u, "?", "missing", "", 0, 0, "", 0, 0, "", ""]);
    continue;
  }
  const src = readFileSync(file, "utf8");
  const lang = (src.match(/<html[^>]+lang="([a-z]+)"/) || [])[1] || "?";
  const title = strip((src.match(/<title>([\s\S]*?)<\/title>/) || [])[1] || "");
  const h1 = strip((src.match(/<h1[^>]*>([\s\S]*?)<\/h1>/) || [])[1] || "");
  const main = (src.match(/<main[\s\S]*?<\/main>/) || [""])[0].replace(/<script[\s\S]*?<\/script>/g, "").replace(/<style[\s\S]*?<\/style>/g, "").replace(/<svg[\s\S]*?<\/svg>/g, "");
  const words = strip(main).split(" ").filter(Boolean).length;
  const sections = (main.match(/<section\b/g) || []).length;
  const cta = strip((main.match(/<a[^>]+class="btn btn-primary[^"]*"[^>]*>([\s\S]*?)<\/a>/) || [])[1] || "");
  const videos = (src.match(/<video\b/g) || []).length;
  const images = (src.match(/<img\b/g) || []).length;
  const types = new Set();
  for (const m of src.matchAll(/<script type="application\/ld\+json">([\s\S]*?)<\/script>/g)) {
    for (const t of m[1].matchAll(/"@type":\s*"([A-Za-z]+)"/g)) types.add(t[1]);
  }
  const f = fails.get(u.endsWith(".html") ? u : u + "index.html") || new Map();
  const fs = [...f].map(([id, n]) => `${id}x${n}`).join(" ");
  rows.push([u, lang, title, h1, words, sections, cta, videos, images, [...types].join(" "), fs]);
}

const head = "| Path | Lang | Title | H1 | Words | Sections | Primary CTA | Videos | Images | JSON-LD | Scanner fails |\n|---|---|---|---|---|---|---|---|---|---|---|\n";
const body = rows.map((r) => "| " + r.map(cell).join(" | ") + " |").join("\n");
const total = scan.match(/(\d+) fail, (\d+) warn/);
writeFileSync(out, `# Page inventory\n\n${rows.length} pages from sitemap.xml plus the 404. Scan total: ${total ? total[0] : "n/a"}.\n\n${head}${body}\n`);
console.log(`${rows.length} rows -> ${out}`);
