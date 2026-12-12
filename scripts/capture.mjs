import { createRequire } from "node:module";
import { mkdirSync, writeFileSync } from "node:fs";
const { chromium } = createRequire(import.meta.url)("playwright");

const base = process.env.BASE || "http://localhost:8765";
const dir = process.argv[2] || ".audit/before";
const themes = (process.env.THEMES || "dark").split(",");
const widths = (process.env.WIDTHS || "390,768,1440,1920").split(",").map(Number);
const IGNORE = /cal\.com|googletagmanager|google-analytics|pageclip|ERR_TUNNEL/i;
const pick = process.env.PAGES ? process.env.PAGES.split(",") : ["/", "/how-it-works/", "/pricing/", "/audit/", "/proof/", "/about/", "/stone/", "/blog/the-anatomy-of-a-cited-page/", "/contact/", "/404.html"];
const pages = pick.flatMap((p) => (p === "/404.html" ? [p, "/fr/nope/"] : [p, "/fr" + p]));
mkdirSync(dir, { recursive: true });

const browser = await chromium.launch();
const log = [];
const seen = new Set();
const dead = [];
for (const theme of themes) {
  for (const w of widths) {
    const ctx = await browser.newContext({ viewport: { width: w, height: w < 500 ? 844 : w < 1000 ? 1024 : w < 1600 ? 900 : 1080 }, colorScheme: theme, deviceScaleFactor: 1 });
    await ctx.addInitScript((t) => { try { localStorage.setItem("theme", t); localStorage.setItem("consent", "denied"); } catch {} }, theme);
    for (const path of pages) {
      const page = await ctx.newPage();
      const errors = [];
      const failed = [];
      page.on("console", (m) => { if (m.type() === "error" && !IGNORE.test(m.text())) errors.push(m.text().slice(0, 160)); });
      page.on("pageerror", (e) => errors.push(String(e).slice(0, 160)));
      page.on("requestfailed", (r) => { if (!IGNORE.test(r.url())) failed.push(r.url()); });
      page.on("response", (r) => { if (r.status() >= 400 && !IGNORE.test(r.url()) && !r.url().endsWith(path) && !/nope/.test(r.url())) failed.push(`${r.status()} ${r.url()}`); });
      await page.addInitScript(() => {
        window.__cls = 0;
        new PerformanceObserver((l) => { for (const e of l.getEntries()) if (!e.hadRecentInput) window.__cls += e.value; }).observe({ type: "layout-shift", buffered: true });
      });
      await page.goto(base + path, { waitUntil: "load" });
      await page.waitForTimeout(400);
      const h = await page.evaluate(() => document.documentElement.scrollHeight);
      for (let y = 0; y < h; y += 700) { await page.evaluate((v) => window.scrollTo(0, v), y); await page.waitForTimeout(60); }
      await page.evaluate(() => window.scrollTo(0, 0));
      await page.waitForTimeout(300);
      const cls = await page.evaluate(() => window.__cls);
      const name = `${theme}-${w}-${path.replace(/[\/.]+/g, "_").replace(/^_|_$/g, "") || "home"}.png`;
      await page.screenshot({ path: `${dir}/${name}`, fullPage: true });
      if (w === 1440 && theme === themes[0]) {
        const links = await page.evaluate(() => [...document.querySelectorAll("a[href]")].map((a) => a.getAttribute("href")).filter((h) => h.startsWith("/")));
        for (const l of links) {
          const u = l.split("#")[0];
          if (!u || seen.has(u)) continue;
          seen.add(u);
          const r = await ctx.request.get(base + u).catch(() => null);
          if (!r || r.status() >= 400) dead.push(`${path} -> ${u} ${r ? r.status() : "error"}`);
        }
      }
      log.push({ theme, w, path, cls: Number(cls.toFixed(3)), errors, failed: [...new Set(failed)] });
      await page.close();
    }
    await ctx.close();
  }
}
await browser.close();
const bad = log.filter((r) => r.errors.length || r.failed.length);
const worst = [...log].sort((a, b) => b.cls - a.cls).slice(0, 8);
const txt = [
  `pages ${pages.length}, widths ${widths.join(",")}, themes ${themes.join(",")}, shots ${log.length}`,
  `console errors or failed requests: ${bad.length}`,
  ...bad.map((r) => `  ${r.theme} ${r.w} ${r.path} errors=${JSON.stringify(r.errors)} failed=${JSON.stringify(r.failed)}`),
  `highest CLS:`,
  ...worst.map((r) => `  ${r.cls} ${r.theme} ${r.w} ${r.path}`),
  `dead internal links: ${dead.length}`,
  ...dead.map((d) => "  " + d),
].join("\n");
writeFileSync(`${dir}/capture-log.txt`, txt + "\n");
writeFileSync(`${dir}/capture-log.json`, JSON.stringify(log, null, 1));
console.log(txt);
