import test from 'node:test';
import assert from 'node:assert/strict';
import { classify, similarGroups, isScreenshot, isBlurry, BIG_VIDEO } from '../src/cleanup.ts';

const img = (id, o = {}) => ({ id, name: `IMG_${id}.jpg`, dir: '/Fotos', ext: '.jpg', kind: 'image', size: 3e6, t: id * 1000, ...o });

test('Bildschirmfotos am Namen (mehrere Sprachen) und am Ordner erkennen', () => {
  assert.ok(isScreenshot(img(1, { name: 'Screenshot 2024-05-01 at 10.00.png', ext: '.png' })));
  assert.ok(isScreenshot(img(2, { name: 'Bildschirmfoto 2023-01-02 um 12.00.png' })));
  assert.ok(isScreenshot(img(3, { name: 'Screenshot_20240101-101010_WhatsApp.jpg' })));
  assert.ok(isScreenshot(img(4, { name: 'Captura de pantalla 2024.png' })));
  assert.ok(isScreenshot(img(5, { name: 'IMG_0001.PNG', dir: '/Users/x/Pictures/Screenshots', t: undefined })));
  assert.ok(!isScreenshot(img(6)));
  assert.ok(!isScreenshot(img(7, { dir: '/Pictures/Screenshots' })), 'echte Kamera-Fotos (mit Aufnahmezeit) zählen nicht');
  assert.ok(!isScreenshot({ ...img(8, { name: 'Screenshot.mp4' }), kind: 'video' }));
});

test('Unscharf: fester Grenzwert und Vergleich mit der Sammlung', () => {
  assert.ok(isBlurry(5, 0));
  assert.ok(!isBlurry(20, 0));
  assert.ok(isBlurry(18, 80), 'viel unschärfer als die übrigen Fotos');
  assert.ok(!isBlurry(30, 80));
});

test('Sehr ähnliche Fotos werden gruppiert, andere nicht', () => {
  const a = [0x0f0f0f0f, 0x12345678];
  const a2 = [0x0f0f0f0e, 0x12345679]; // 2 Bits anders
  const a3 = [0x0f0f0f0c, 0x1234567b]; // zu a2: 2 Bits, zu a: 4 Bits
  const b = [0xf0f0f0f0, 0xedcba987]; // ganz anders
  const g = similarGroups([{ id: 1, hash: a }, { id: 2, hash: b }, { id: 3, hash: a2 }, { id: 4, hash: a3 }]);
  assert.deepEqual(g, [[1, 3, 4]]);
});

test('Ähnlichkeitssuche bleibt bei vielen Fotos schnell', () => {
  // xorshift32: gleichmäßig verteilte Bits (ein einfacher LCG hat schlechte untere Bits)
  let x = 12345;
  const rnd = () => ((x ^= x << 13), (x ^= x >>> 17), (x ^= x << 5), x >>> 0);
  const items = Array.from({ length: 20000 }, (_, i) => ({ id: i, hash: [rnd(), rnd()] }));
  items.push({ id: 99999, hash: [items[7].hash[0] ^ 1, items[7].hash[1]] });
  const t0 = Date.now();
  const g = similarGroups(items);
  assert.ok(Date.now() - t0 < 3000, `zu langsam: ${Date.now() - t0} ms`);
  assert.ok(g.some((x) => x.join() === '7,99999'), 'eingebautes Paar gefunden');
  // Zufällige Treffer sind erlaubt – aber nur, wenn sie wirklich fast gleich sind
  const pc = (n) => n.toString(2).replace(/0/g, '').length;
  const byId = new Map(items.map((it) => [it.id, it.hash]));
  for (const grp of g) {
    const [a, b] = [byId.get(grp[0]), byId.get(grp[1])];
    assert.ok(pc((a[0] ^ b[0]) >>> 0) + pc((a[1] ^ b[1]) >>> 0) <= 10, 'Gruppe ist wirklich ähnlich');
  }
});

test('Alles zusammen: Kategorien', () => {
  const H = [0x11111111, 0x22222222];
  let x = 777;
  const rnd = () => ((x = (x * 1103515245 + 12345) >>> 0), x);
  const items = [
    ...Array.from({ length: 14 }, (_, i) => img(10 + i, { sharp: 60 + i, bright: 0.5, hash: [rnd(), rnd()] })),
    img(1, { sharp: 4, bright: 0.5 }),
    img(2, { sharp: 50, bright: 0.04 }),
    img(3, { sharp: 50, bright: 0.97 }),
    img(4, { name: 'Screenshot_1.png', ext: '.png', sharp: 2, bright: 0.99 }),
    img(5, { sharp: 70, bright: 0.5, hash: H }),
    img(6, { sharp: 71, bright: 0.5, hash: [H[0] ^ 3, H[1]] }),
    { ...img(7), kind: 'video', ext: '.mp4', size: BIG_VIDEO + 1 },
    { ...img(8), kind: 'video', ext: '.mp4', size: 10 },
    img(9), // noch nicht analysiert
  ];
  const r = classify(items);
  assert.deepEqual(r.cats.blurry, [1]);
  assert.deepEqual(r.cats.dark, [2]);
  assert.deepEqual(r.cats.bright, [3]);
  assert.deepEqual(r.cats.screenshots, [4], 'Bildschirmfoto zählt nicht zusätzlich als unscharf/hell');
  assert.deepEqual(r.groups, [[5, 6]]);
  assert.deepEqual(r.cats.similar, [6]);
  assert.deepEqual(r.cats.big, [7]);
});
