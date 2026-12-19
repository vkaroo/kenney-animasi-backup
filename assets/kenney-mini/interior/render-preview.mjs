#!/usr/bin/env node
import { launchChrome } from '../../../orang-royal/_cdp.mjs';
import fs from 'node:fs'; import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';
const here = path.dirname(fileURLToPath(import.meta.url));
if (!process.env.CHROME_PATH) {
  const base = path.join(process.env.HOME, '.cache/ms-playwright');
  if (fs.existsSync(base)) for (const d of fs.readdirSync(base).filter(d => d.startsWith('chromium-'))) {
    const p = path.join(base, d, 'chrome-linux64/chrome');
    if (fs.existsSync(p)) { process.env.CHROME_PATH = p; break; }
  }
}
const jobs = [
  ['items-rooms.json', 4, 'preview-interior-rooms.png'],
  ['items-perabotan.json', 6, 'preview-interior-perabotan.png'],
  ['items-furniture.json', 10, 'preview-interior-furniture.png'],
];
const br = await launchChrome({ width: 1920, height: 1440, args: ['--allow-file-access-from-files', '--no-sandbox'] });
for (const [items, cols, out] of jobs) {
  const page = await br.newPage({ width: 1920, height: 1440, scale: 1 });
  const url = pathToFileURL(path.join(here, 'preview.html')).href + `?items=${items}&cols=${cols}`;
  await page.goto(url);
  const ready = await page.eval('window.__ready', { timeout: 120000 });
  console.log(out, 'ready', ready);
  const png = await page.shot({ format: 'png' });
  fs.writeFileSync(path.join(here, out), png);
  fs.mkdirSync(path.join(process.env.HOME, 'workspace/your_files'), { recursive: true });
  fs.writeFileSync(path.join(process.env.HOME, 'workspace/your_files', out.replace('preview-interior', 'preview-interior') ), png);
  console.log('DONE', out, png.length);
}
await br.close();
