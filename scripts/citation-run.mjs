import { existsSync, mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const root = join(dirname(fileURLToPath(import.meta.url)), "..");
const args = Object.fromEntries(
  process.argv.slice(2).map((a) => {
    const [k, v] = a.replace(/^--/, "").split("=");
    return [k, v ?? "1"];
  }),
);
const runNo = Number(args.run || 1);
const tag = String(runNo).padStart(3, "0");
const lang = args.lang === "fr" ? "fr" : "en";
const rawPath = args.csv ? resolve(root, args.csv) : join(root, "data", "runs", `run-${tag}-raw.csv`);
const outPath = join(root, "data", "runs", `run-${tag}.json`);

const questions = JSON.parse(readFileSync(join(root, "data", "questions.json"), "utf8"));
const engines = JSON.parse(readFileSync(join(root, "data", "engines.json"), "utf8")).engines;
const brand = questions.brand.toLowerCase();
const domains = questions.domains.map((d) => d.toLowerCase());
const byId = new Map(questions.questions.map((q) => [q.id, q]));

function parseCsv(text) {
  const rows = [];
  let row = [];
  let cell = "";
  let quoted = false;
  for (let i = 0; i < text.length; i++) {
    const c = text[i];
    if (quoted) {
      if (c === '"' && text[i + 1] === '"') {
        cell += '"';
        i++;
      } else if (c === '"') quoted = false;
      else cell += c;
    } else if (c === '"') quoted = true;
    else if (c === ",") {
      row.push(cell);
      cell = "";
    } else if (c === "\n" || c === "\r") {
      if (c === "\r" && text[i + 1] === "\n") i++;
      row.push(cell);
      if (row.some((x) => x.trim() !== "")) rows.push(row);
      row = [];
      cell = "";
    } else cell += c;
  }
  row.push(cell);
  if (row.some((x) => x.trim() !== "")) rows.push(row);
  return rows;
}

function hostOf(u) {
  try {
    return new URL(u.trim()).hostname.toLowerCase().replace(/^www\./, "");
  } catch {
    return "";
  }
}

function score(answer, sources) {
  const hosts = [...new Set(sources.map(hostOf).filter(Boolean))];
  const text = (answer || "").toLowerCase();
  const named = text.includes(brand) || domains.some((d) => text.includes(d));
  const cited = hosts.some((h) => domains.some((d) => h === d || h.endsWith("." + d)));
  return { named, cited, sources: hosts };
}

function fromCsv(path) {
  const rows = parseCsv(readFileSync(path, "utf8"));
  const head = rows.shift().map((h) => h.trim().toLowerCase());
  const col = (name) => head.indexOf(name);
  for (const need of ["question_id", "engine", "date", "answer", "sources"]) {
    if (col(need) < 0) throw new Error(`missing column ${need} in ${path}`);
  }
  return rows.map((r) => {
    const q = r[col("question_id")].trim();
    const engine = r[col("engine")].trim();
    if (!byId.has(q)) throw new Error(`unknown question ${q}`);
    if (!engines.includes(engine)) throw new Error(`engine ${engine} is not in data/engines.json`);
    const sources = r[col("sources")].split(/[\s|]+/).filter(Boolean);
    return { q, engine, date: r[col("date")].trim(), ...score(r[col("answer")], sources) };
  });
}

async function fromPerplexity(key) {
  const out = [];
  const date = new Date().toISOString().slice(0, 10);
  for (const q of questions.questions) {
    const res = await fetch("https://api.perplexity.ai/chat/completions", {
      method: "POST",
      headers: { Authorization: `Bearer ${key}`, "Content-Type": "application/json" },
      body: JSON.stringify({ model: "sonar", messages: [{ role: "user", content: q[lang] }] }),
    });
    if (!res.ok) throw new Error(`Perplexity returned ${res.status} on ${q.id}`);
    const data = await res.json();
    const answer = data.choices?.[0]?.message?.content || "";
    const sources = data.citations || (data.search_results || []).map((s) => s.url);
    out.push({ q: q.id, engine: "Perplexity", date, ...score(answer, sources) });
  }
  return out;
}

let results = [];
let source = "";
if (existsSync(rawPath)) {
  results = fromCsv(rawPath);
  source = "owner export";
} else if (process.env.PERPLEXITY_API_KEY && engines.includes("Perplexity")) {
  results = await fromPerplexity(process.env.PERPLEXITY_API_KEY);
  source = "Perplexity API";
} else {
  console.error(`No answers to score. Export engine answers to ${rawPath} with columns question_id,engine,date,answer,sources, or set PERPLEXITY_API_KEY.`);
  process.exit(1);
}

const summary = Object.fromEntries(
  [...new Set(results.map((r) => r.engine))].map((e) => {
    const rs = results.filter((r) => r.engine === e);
    return [e, { asked: rs.length, named: rs.filter((r) => r.named).length, cited: rs.filter((r) => r.cited).length }];
  }),
);
const dates = results.map((r) => r.date).filter(Boolean).sort();
const run = { run: runNo, date: dates[dates.length - 1] || "", source, lang, questions: questions.questions.length, engines: Object.keys(summary), summary, results };
mkdirSync(dirname(outPath), { recursive: true });
writeFileSync(outPath, JSON.stringify(run, null, 2) + "\n");
console.log(`wrote ${outPath}: ${results.length} answers, ${results.filter((r) => r.cited).length} cited`);
