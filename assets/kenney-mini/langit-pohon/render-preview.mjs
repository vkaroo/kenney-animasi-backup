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
const shots = [
  ['langit,awan,benda-langit,burung', 'preview-langit.png', 'preview-langit-kenney-mini.png'],
  ['pohon,kenney-nature', 'preview-pohon.png', 'preview-pohon-kenney-mini.png'],
  ['alam,jalan,sawah', 'preview-alam-jalan-sawah.png', 'preview-alam-jalan-sawah-kenney-mini.png'],
];
const br = await launchChrome({ width: 1920, height: 1440, args: ['--allow-file-access-from-files', '--no-sandbox'] });
for (const [cats, local, pub] of shots) {
  const page = await br.newPage({ width: 1920, height: 1440, scale: 1 });
  await page.goto(pathToFileURL(path.join(here, 'preview.html')).href + '?cats=' + cats);
  const ready = await page.eval('window.__ready', { timeout: 90000 });
  console.log(cats, 'ready', ready);
  const png = await page.shot({ format: 'png' });
  fs.writeFileSync(path.join(here, local), png);
  fs.mkdirSync(path.join(process.env.HOME, 'workspace/your_files'), { recursive: true });
  fs.writeFileSync(path.join(process.env.HOME, 'workspace/your_files', pub), png);
  console.log(local, png.length);
}
await br.close(); console.log('DONE');
