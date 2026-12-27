'use strict';
/**
 * Werbe-Bildschirmfotos für Version 2.1 (Englisch, gemalte Fotos): Aufräumen + Diashow.
 *   xvfb-run -a -s "-screen 0 1920x1080x24" node scripts/shot-v21.cjs FOTOS-ORDNER(gen) AUSGABE
 */
const path = require('node:path');
const fs = require('node:fs');
const os = require('node:os');
const { launch, sleep } = require('../test/e2e/driver.cjs');
const ROOT = path.join(__dirname, '..');
const [GEN, OUT] = process.argv.slice(2).map((x) => path.resolve(x));
fs.mkdirSync(OUT, { recursive: true });

(async () => {
  const base = fs.mkdtempSync(path.join(os.tmpdir(), 'slimsort-shot21-'));
  const src = path.join(base, 'Summer 2025');
  const userData = path.join(base, 'userdata');
  fs.mkdirSync(src, { recursive: true });
  fs.mkdirSync(userData, { recursive: true });
  const { execFileSync } = require('node:child_process');
  // gemalte Fotos + ein paar Ausreißer (unscharf, dunkel, Bildschirmfoto, fast gleich)
  execFileSync('python3', ['-c', `
import os, sys, shutil
from PIL import Image, ImageFilter, ImageEnhance
g, out = sys.argv[1], sys.argv[2]
fs = sorted(f for f in os.listdir(g) if f.endswith('.jpg'))
for i, f in enumerate(fs[:24]):
    shutil.copy(os.path.join(g, f), os.path.join(out, f'IMG_{4001+i}.JPG'))
im = Image.open(os.path.join(g, fs[3]))
im.filter(ImageFilter.GaussianBlur(10)).save(os.path.join(out, 'IMG_4101.JPG'))
im2 = Image.open(os.path.join(g, fs[9]))
im2.filter(ImageFilter.GaussianBlur(12)).save(os.path.join(out, 'IMG_4102.JPG'))
ImageEnhance.Brightness(Image.open(os.path.join(g, fs[5]))).enhance(0.07).save(os.path.join(out, 'IMG_4103.JPG'))
ImageEnhance.Brightness(Image.open(os.path.join(g, fs[1]))).enhance(1.05).save(os.path.join(out, 'IMG_4104.JPG'))
ImageEnhance.Brightness(Image.open(os.path.join(g, fs[12]))).enhance(1.04).save(os.path.join(out, 'IMG_4105.JPG'))
Image.new('RGB', (1170, 2532), (242, 243, 247)).save(os.path.join(out, 'Screenshot_2025-08-03.png'))
Image.new('RGB', (1170, 2532), (30, 30, 34)).save(os.path.join(out, 'Screenshot_2025-08-04.png'))
`, GEN, src]);
  fs.writeFileSync(path.join(userData, 'einstellungen.json'), JSON.stringify({
    version: 1, onboarded: true, tutorialDone: true, newsSeen: '2.1-aufraeumen',
    prefs: { theme: 'dark', lang: 'en', mode: 'expert', activeProfileId: 'p1', seriesEnabled: false, updateCheck: false, slideSec: 4 },
    profiles: [{ id: 'p1', name: 'My folders', groups: [], targets: ['Family', 'Holiday', 'Nature', 'Best of'].map((n, i) => {
      const d = path.join(base, n); fs.mkdirSync(d, { recursive: true });
      return { id: 't' + i, name: n, path: d, key: String(i + 1), color: ['#5b8cff', '#2fbf71', '#f5a524', '#a66cff'][i] };
    }) }],
    quickStarts: [{ id: 'q1', name: 'Summer 2025', source: src, sources: [src], profileId: 'p1', trashDir: null, startView: 'grid', recursive: false, fullscreen: false, lastUsed: 1 }],
    recentSources: [],
  }));
  const app = await launch({
    app: path.join(ROOT, 'src-tauri', 'target', 'debug', 'slimsort'),
    env: { FOTOSORT_TEST: '1', FOTOSORT_USERDATA: userData, LANG: 'en_US.UTF-8', WEBKIT_DISABLE_DMABUF_RENDERER: '1' },
  });
  const win = app.page;
  await win.waitForSelector('[data-testid="home"]');
  await win.keyboard.press('1');
  await win.waitForSelector('[data-testid="grid"] [data-testid="tile"]');
  await sleep(2500);
  await win.click('[data-testid="menu-btn"]');
  await win.click('[data-testid="menu-cleanup"]');
  await win.waitForSelector('[data-testid="clean-summary"]', { timeout: 60000 });
  await win.click('[data-testid="clean-dupes"] button').catch(() => {});
  await sleep(2500);
  await win.screenshot({ path: path.join(OUT, 'en-dark-21-clean.png') });
  await win.keyboard.press('Escape');
  await sleep(300);
  await win.click('[data-testid="tile"]');
  await win.keyboard.press('Tab');
  await sleep(800);
  await win.keyboard.press('KeyP');
  await sleep(1500);
  await win.screenshot({ path: path.join(OUT, 'en-dark-21-slideshow.png') });
  await app.close();
  console.log('Bilder:', OUT);
})().catch((e) => { console.error(e); process.exit(1); });
