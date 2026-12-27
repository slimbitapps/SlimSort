'use strict';
/**
 * E2E-Test für Version 2.1: Aufräumen (unscharf, dunkel, hell, Bildschirmfotos, sehr ähnlich, doppelt) und Diashow.
 *
 *   npx tauri build --debug --no-bundle && xvfb-run -a node test/e2e/v21.cjs [screenshot-ordner]
 */
const path = require('node:path');
const fs = require('node:fs');
const os = require('node:os');
const assert = require('node:assert/strict');
const { execFileSync } = require('node:child_process');
const { launch, sleep } = require('./driver.cjs');

const ROOT = path.join(__dirname, '..', '..');
const SHOTS = process.argv[2] || path.join(os.tmpdir(), 'slimsort-v21-shots');
fs.mkdirSync(SHOTS, { recursive: true });
const exists = (p) => fs.existsSync(p);
async function waitFor(fn, ms = 8000, label = '') {
  const t0 = Date.now();
  while (Date.now() - t0 < ms) {
    if (await fn()) return;
    await sleep(100);
  }
  throw new Error('Zeitüberschreitung: ' + label);
}

(async () => {
  const base = fs.mkdtempSync(path.join(os.tmpdir(), 'slimsort-v21-'));
  const src = path.join(base, 'Import');
  const urlaub = path.join(base, 'Urlaub');
  const userData = path.join(base, 'userdata');
  for (const d of [urlaub, userData]) fs.mkdirSync(d, { recursive: true });
  execFileSync('python3', [path.join(ROOT, 'scripts', 'make-cleanup-fixtures.py'), src]);
  fs.copyFileSync(path.join(src, 'Foto_05.jpg'), path.join(src, 'Kopie von Foto_05.jpg'));
  fs.writeFileSync(
    path.join(userData, 'einstellungen.json'),
    JSON.stringify({
      version: 1,
      onboarded: true,
      tutorialDone: true,
      newsSeen: '2.1-aufraeumen',
      prefs: { theme: 'dark', lang: 'de', mode: 'expert', activeProfileId: 'p1', seriesEnabled: false, updateCheck: false, slideSec: 1 },
      profiles: [{ id: 'p1', name: 'Meine Ordner', groups: [], targets: [{ id: 't1', name: 'Urlaub', path: urlaub, key: '1', color: '#5b8cff' }] }],
      quickStarts: [{ id: 'q1', name: 'Import', source: src, sources: [src], profileId: 'p1', trashDir: null, startView: 'grid', recursive: false, fullscreen: false, lastUsed: 1 }],
      recentSources: [],
    })
  );

  const app = await launch({
    app: process.env.FOTOSORT_EXE || path.join(ROOT, 'src-tauri', 'target', 'debug', 'slimsort'),
    env: { FOTOSORT_TEST: '1', FOTOSORT_USERDATA: userData, LANG: 'de_DE.UTF-8', WEBKIT_DISABLE_DMABUF_RENDERER: '1' },
  });
  globalThis.__app = app;
  const win = app.page;
  const shot = async (name) => {
    await sleep(300);
    await win.screenshot({ path: path.join(SHOTS, name + '.png') });
  };
  const tiles = () => win.evaluate(() => [...document.querySelectorAll('[data-testid="tile"]')].map((e) => e.dataset.name));
  const count = (c) => win.evaluate((cc) => Number(document.querySelector(`[data-testid="clean-count-${cc}"]`)?.textContent.replace(/\D/g, '') || -1), c);

  await win.waitForSelector('[data-testid="home"]');
  await win.keyboard.press('1');
  await win.waitForSelector('[data-testid="grid"] [data-testid="tile"]');
  await sleep(600);

  // ---------------------------------------------------------------- Aufräumen öffnen, Analyse abwarten
  await win.click('[data-testid="menu-btn"]');
  await win.click('[data-testid="menu-cleanup"]');
  await win.waitForSelector('[data-testid="cleanup"]');
  await win.waitForSelector('[data-testid="clean-summary"]', { timeout: 60000 });
  await sleep(800);
  await shot('01-cleanup');
  assert.equal(await count('blurry'), 1, 'ein unscharfes Foto');
  assert.equal(await count('dark'), 1, 'ein dunkles Foto');
  assert.equal(await count('bright'), 1, 'ein helles Foto');
  assert.equal(await count('screenshots'), 1, 'ein Bildschirmfoto');
  assert.ok((await count('similar')) >= 1, 'fast gleiche Fotos gefunden');
  console.log('Kategorien ✔');

  // ---------------------------------------------------------------- Doppelte suchen (in derselben Ansicht)
  await win.click('[data-testid="clean-dupes"] button');
  await waitFor(async () => (await count('dupes')) === 1, 15000, 'Doppelte im Aufräumen');
  console.log('Doppelte ✔');

  // ---------------------------------------------------------------- Ansehen: nur das unscharfe Foto in der Übersicht
  await win.click('[data-testid="clean-show-blurry"]');
  await waitFor(async () => JSON.stringify(await tiles()) === JSON.stringify(['Verwackelt.jpg']), 5000, 'nur unscharf');
  await shot('02-show-blurry');
  console.log('Ansehen ✔');

  // ---------------------------------------------------------------- Bildschirmfotos in den Löschordner (mit Nachfrage)
  await win.click('[data-testid="menu-btn"]');
  await win.click('[data-testid="menu-cleanup"]');
  await win.waitForSelector('[data-testid="clean-summary"]', { timeout: 20000 });
  await win.click('[data-testid="clean-trash-screenshots"]');
  assert.ok(exists(path.join(src, 'Screenshot_20240601-101010.png')), 'erst nach Bestätigen verschieben');
  await win.click('[data-testid="clean-confirm-screenshots"]');
  await waitFor(() => exists(path.join(src, '_Gelöscht', 'Screenshot_20240601-101010.png')), 8000, 'Bildschirmfoto im Löschordner');
  await waitFor(async () => (await count('screenshots')) === 0, 4000, 'Zähler 0');
  console.log('Löschordner ✔');

  // ---------------------------------------------------------------- Sehr ähnlich → Vergleich öffnet sich
  await win.click('[data-testid="clean-compare"]');
  await win.waitForSelector('[data-testid="compare"]');
  await shot('03-similar-compare');
  await win.keyboard.press('Escape');
  console.log('Ähnlich vergleichen ✔');

  // ---------------------------------------------------------------- Rückgängig holt das Bildschirmfoto zurück
  await win.keyboard.press('Escape');
  await win.keyboard.press('Control+KeyZ');
  await waitFor(() => exists(path.join(src, 'Screenshot_20240601-101010.png')), 8000, 'Rückgängig');
  console.log('Rückgängig ✔');

  // ---------------------------------------------------------------- Diashow (1 s pro Foto)
  await win.click('[data-testid="ai-only"]');
  await waitFor(async () => (await tiles()).length >= 18, 4000, 'alle Fotos wieder');
  await win.click('[data-testid="tile"]');
  await win.keyboard.press('Tab');
  await win.waitForSelector('[data-testid="single-info"]');
  const name = async () => (await win.textContent('[data-testid="single-info"]')).match(/[\w ]+\.(jpg|png)/i)?.[0];
  const first = await name();
  await win.keyboard.press('KeyP');
  await win.waitForSelector('[data-testid="slide-chip"]');
  await shot('04-slideshow');
  await waitFor(async () => (await name()) !== first, 4000, 'Diashow blättert weiter');
  const second = await name();
  await waitFor(async () => (await name()) !== second, 4000, 'Diashow blättert noch einmal');
  await win.keyboard.press('Escape');
  await waitFor(async () => !(await win.$('[data-testid="slide-chip"]')), 3000, 'Esc hält an');
  const stopped = await name();
  await sleep(2200);
  assert.equal(await name(), stopped, 'angehalten bleibt das Foto');
  console.log('Diashow ✔');

  const errors = fs.readFileSync(path.join(userData, 'app.log'), 'utf8').split('\n').filter((l) => / renderer /.test(l));
  if (errors.length) console.log('Fehler der Oberfläche:', errors);
  assert.equal(errors.length, 0, 'keine Fehler in der Oberfläche');
  await app.close();
  console.log('\nE2E v2.1: alle Prüfungen bestanden ✔  Screenshots:', SHOTS);
})().catch(async (e) => {
  console.error('E2E v2.1 FEHLER:', e);
  if (globalThis.__app) {
    await globalThis.__app.page.screenshot({ path: path.join(SHOTS, 'zz-fehler.png') }).catch(() => {});
    await globalThis.__app.close();
  }
  process.exit(1);
});
