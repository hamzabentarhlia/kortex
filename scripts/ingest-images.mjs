import { execFileSync } from 'node:child_process';
import { readdirSync, statSync, readFileSync, existsSync } from 'node:fs';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';

const root = join(dirname(fileURLToPath(import.meta.url)), '..');
const out = join(root, 'media/images');
const incoming = join(root, 'media/incoming/images');
const conf = JSON.parse(readFileSync(join(root, 'data/imagery.json'), 'utf8'));
const names = process.argv.slice(2);
const KB = 1024;
const MB = KB * KB;

const esr = process.env.REALESRGAN;
if (esr && existsSync(esr)) {
  for (const { name } of conf.images) {
    if (names.length && !names.includes(name)) continue;
    const src = join(incoming, `${name}.jpg`);
    const dst = join(incoming, 'esrgan', `${name}.png`);
    if (!existsSync(src) || existsSync(dst)) continue;
    execFileSync(esr, ['-i', src, '-o', dst, '-n', 'realesrgan-x4plus', '-m', join(dirname(esr), 'models')], { stdio: 'inherit' });
  }
}

execFileSync('python3', [join(root, 'scripts/media/images.py'), ...names], { stdio: 'inherit' });

let total = 0;
const heavy = [];
for (const f of readdirSync(out)) {
  const s = statSync(join(out, f)).size;
  total += s;
  if (/-1600\.\w+$/.test(f) && s > 450 * KB) heavy.push(`${f} ${(s / KB).toFixed(0)} KB`);
}
console.log(`media/images/: ${(total / MB).toFixed(2)} MB of 12 MB`);
heavy.forEach((h) => console.log(`over 450 KB at 1600 px: ${h}`));
execFileSync('python3', [join(root, 'scripts/media/imagery_doc.py')], { stdio: 'inherit' });
if (total >= 12 * MB || heavy.length) process.exit(1);
