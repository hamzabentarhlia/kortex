import { createRequire } from 'node:module'; const { chromium } = createRequire(import.meta.url)('playwright');
const [out, ...pages] = process.argv.slice(2);
const b = await chromium.launch();
for (const path of pages) for (const theme of ['dark','light']) for (const [w,h] of [[1440,900],[375,812]]) {
  const ctx = await b.newContext({ viewport:{width:w,height:h}, colorScheme: theme, reducedMotion:'reduce' });
  const p = await ctx.newPage();
  await p.goto('http://localhost:8765'+path, {waitUntil:'networkidle'});
  await p.waitForTimeout(400);
  const name = (path.replace(/\//g,'_')||'_')+`-${theme}-${w}`;
  await p.screenshot({ path: `${out}/${name}.png`, fullPage: process.env.FULL==='1' });
  await ctx.close();
}
await b.close();
