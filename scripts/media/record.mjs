import { createRequire } from 'node:module';
import { mkdirSync, rmSync } from 'node:fs';
import { resolve } from 'node:path';
const { chromium } = createRequire(import.meta.url)('playwright');
const [page, outDir, width, height, seconds, fps = '30', theme = 'dark'] = process.argv.slice(2);
const dir = resolve(outDir);
rmSync(dir, { recursive: true, force: true });
mkdirSync(dir, { recursive: true });
const browser = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] });
const tab = await browser.newPage({ viewport: { width: +width, height: +height }, deviceScaleFactor: +(process.env.DSF || 1), colorScheme: theme });
await tab.goto(page.startsWith('http') ? page : 'file://' + resolve(page));
await tab.evaluate(() => document.fonts.ready);
await tab.waitForTimeout(300);
const frames = Math.round(+seconds * +fps);
for (let i = 0; i < frames; i++) {
  const t = i / +fps;
  await tab.evaluate(async (time) => {
    if (window.__frame) { await window.__frame(time); return; }
    document.getAnimations().forEach((a) => { a.pause(); a.currentTime = time * 1000; });
  }, t);
  await tab.screenshot({ path: `${dir}/f_${String(i).padStart(5, '0')}.jpg`, type: 'jpeg', quality: 95 });
}
await browser.close();
console.log(`${frames} frames in ${dir}`);
