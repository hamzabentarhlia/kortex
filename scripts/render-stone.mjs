import { createRequire } from 'node:module';
import { readFileSync, mkdirSync } from 'node:fs';
const { chromium } = createRequire(import.meta.url)('playwright');
const root = new URL('..', import.meta.url).pathname;
const out = process.argv[2] || root + 'assets/img/stone';
mkdirSync(out, { recursive: true });
const code = readFileSync(root + 'src/scripts/modules/stone.js', 'utf8');
const ripples = '0.38,-0.06,0.55,0.38,-0.06,1.25,0.62,0.3,0.9';
const browser = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] });
for (const theme of ['dark', 'light']) {
  const page = await browser.newPage({ viewport: { width: 1600, height: 1000 }, deviceScaleFactor: 1 });
  await page.setContent(`<!doctype html><html data-theme="${theme}"><body style="margin:0"><div id="h" data-still="${ripples}" style="position:relative;width:1600px;height:1000px"></div></body></html>`);
  await page.addScriptTag({ type: 'module', content: code + '\ninit(document.getElementById("h"));' });
  await page.waitForSelector('#h[data-ready]', { timeout: 60000 });
  await page.locator('canvas').screenshot({ path: `${out}/stone-${theme}.png` });
  await page.close();
}
await browser.close();
console.log('stills rendered');
