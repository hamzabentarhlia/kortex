import { createRequire } from 'node:module'; const { chromium } = createRequire(import.meta.url)('playwright');
const [out, ...jobs] = process.argv.slice(2); const b = await chromium.launch();
for (const job of jobs) { const [path, sel, w, theme='dark'] = job.split('|');
  const p = await b.newPage({ viewport:{width:+w,height:900}, colorScheme:theme, reducedMotion:'reduce' });
  await p.goto('http://localhost:8765'+path); await p.evaluate(()=>document.querySelector('.consent')?.remove());
  const el = p.locator(sel).first(); await el.scrollIntoViewIfNeeded(); await p.waitForTimeout(300);
  await el.screenshot({path:`${out}/${path.replace(/\//g,'_')}-${sel.replace(/[^a-z]/g,'')}-${w}-${theme}.png`}); await p.close(); }
await b.close();
