import { createRequire } from 'node:module';
import { readFileSync } from 'node:fs';
import { execFileSync } from 'node:child_process';
const { chromium } = createRequire(import.meta.url)('playwright');
const root = new URL('..', import.meta.url).pathname;
const bars = readFileSync(root + 'assets/brand/monogram.svg', 'utf8').match(/<path[\s\S]*<\/svg>/)[0].replace('</svg>', '');
const tile = (size, inset, radius) => `<!doctype html><html><body style="margin:0;background:transparent"><svg xmlns="http://www.w3.org/2000/svg" width="${size}" height="${size}" viewBox="0 0 32 32"><rect width="32" height="32" rx="${radius}" fill="#0D2621"/><g transform="translate(${16 - 16 * inset} ${16 - 16 * inset}) scale(${inset})"><g fill="#F3EEE3">${bars.replace('<path ', '<path fill="#F2B035" ')}</g></g></svg></body></html>`;
const jobs = [
  ['assets/brand/favicon-32.png', 32, 1, 7],
  ['apple-touch-icon.png', 180, 0.86, 0],
  ['assets/brand/icon-512.png', 512, 0.9, 7],
  ['assets/brand/icon-maskable-512.png', 512, 0.66, 0],
];
const browser = await chromium.launch();
for (const [file, size, inset, radius] of jobs) {
  const page = await browser.newPage({ viewport: { width: size, height: size } });
  await page.setContent(tile(size, inset, radius));
  await page.screenshot({ path: root + file, omitBackground: true, clip: { x: 0, y: 0, width: size, height: size } });
  await page.close();
}
await browser.close();
execFileSync('convert', [root + 'assets/brand/favicon-32.png', root + 'favicon.ico']);
console.log('icons ok');
