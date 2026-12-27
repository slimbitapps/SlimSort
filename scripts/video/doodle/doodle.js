// Handgezeichnete Erklärvideos (1080×1920): Papier, Striche zeichnen sich selbst, leichtes „Zittern“ wie im Trickfilm,
// Kamera fährt über eine große Zeichenfläche. Szenen kommen als JSON (CONFIG.spec.scenes), ein Absatz Stimme = eine Szene.
// Elemente einer Szene: { o: 'monitor' | 'text' | 'arrow' | …, x, y, s, r, at, move, … } – siehe docs/VIDEO-AUTO.md.
'use strict';
const C = window.CONFIG;
const SPEC = C.spec;
const W = 1080, H = 1920, FPS = 30;
const INK = '#1f1d1a';
const COL = { ink: INK, yellow: '#ffd23f', red: '#ef476f', blue: '#3a86ff', green: '#06c48a', orange: '#ff8c42', purple: '#8e5cff', paper: '#f5efe3', white: '#fffdf8', gray: '#9a948a', sky: '#9fd3ff', pink: '#ff9ec7' };
const col = (c) => COL[c] || c || INK;
const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
const lerp = (a, b, t) => a + (b - a) * t;
const E = {
  out: (t) => 1 - Math.pow(1 - t, 3),
  io: (t) => (t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2),
  back: (t) => { const c1 = 1.7, c3 = c1 + 1; return 1 + c3 * Math.pow(t - 1, 3) + c1 * Math.pow(t - 1, 2); },
};
const p = (lt, a, d) => clamp((lt - a) / d);
const SVGNS = 'http://www.w3.org/2000/svg';
const svgEl = (tag, attrs = {}, parent) => {
  const e = document.createElementNS(SVGNS, tag);
  for (const k in attrs) e.setAttribute(k, attrs[k]);
  if (parent) parent.appendChild(e);
  return e;
};
const div = (cls, parent, html) => {
  const e = document.createElement('div');
  if (cls) e.className = cls;
  if (html !== undefined) e.innerHTML = html;
  parent.appendChild(e);
  return e;
};
const IMG = (n) => (n.includes('/') ? n : (C.photosHD.find((x) => x.includes('/' + n + '.')) || ''));

// ---------------------------------------------------------------- Welt, Papier, Kamera
const stage = document.getElementById('stage');
const world = div('world', stage);
const PANEL_DX = 1240;
const panelPos = (i) => ({ x: 2000 + i * PANEL_DX, y: 2000 + (i % 2 ? 90 : -60) + (i % 3) * 25 });
{
  // Papierstruktur (feines Rauschen + Fasern), einmal gemalt und gekachelt
  const cv = document.createElement('canvas');
  cv.width = cv.height = 512;
  const g = cv.getContext('2d');
  g.fillStyle = COL.paper;
  g.fillRect(0, 0, 512, 512);
  const im = g.getImageData(0, 0, 512, 512);
  let seed = 7;
  const rnd = () => ((seed = (seed * 16807) % 2147483647) / 2147483647);
  for (let i = 0; i < im.data.length; i += 4) {
    const n = (rnd() - 0.5) * 14;
    im.data[i] += n; im.data[i + 1] += n; im.data[i + 2] += n * 0.9;
  }
  g.putImageData(im, 0, 0);
  g.strokeStyle = 'rgba(120,100,70,.06)';
  for (let i = 0; i < 160; i++) {
    g.lineWidth = rnd() * 1.5;
    g.beginPath();
    const x = rnd() * 512, y = rnd() * 512;
    g.moveTo(x, y);
    g.quadraticCurveTo(x + rnd() * 40 - 20, y + rnd() * 40 - 20, x + rnd() * 60 - 30, y + rnd() * 60 - 30);
    g.stroke();
  }
  world.style.background = `url(${cv.toDataURL()}) 0 0 / 512px 512px repeat ${COL.paper}`;
}
const vignette = div('vignette', stage);

// ---------------------------------------------------------------- Formen (rough.js), je 3 Varianten fürs „Zittern“
const rsvg = rough.svg(svgEl('svg'));
const BASE = { roughness: 1.5, bowing: 1.3, stroke: INK, strokeWidth: 4.5, fillStyle: 'hachure', hachureGap: 11, fillWeight: 3, hachureAngle: -41 };
let SEED = 1;
const opt = (o = {}) => ({ ...BASE, ...o, seed: o.seed });

/** Formen-Bibliothek: (rc, o, v) → Liste von Knoten (lokal um 0,0). v = Varianten-Nummer (anderer Zufall) */
const SH = {
  rect: (rc, o) => [rc.rectangle(-o.w / 2, -o.h / 2, o.w, o.h, opt({ fill: o.fill && col(o.fill), fillStyle: o.solid ? 'solid' : 'hachure', seed: o.seed, strokeWidth: o.sw || 4.5 }))],
  circle: (rc, o) => [rc.circle(0, 0, o.d || 200, opt({ fill: o.fill && col(o.fill), fillStyle: o.solid ? 'solid' : 'hachure', seed: o.seed }))],
  line: (rc, o) => [rc.line(o.x1, o.y1, o.x2, o.y2, opt({ seed: o.seed, stroke: col(o.color), strokeWidth: o.sw || 5 }))],
  monitor: (rc, o) => [
    rc.rectangle(-230, -150, 460, 290, opt({ fill: COL.white, fillStyle: 'solid', seed: o.seed })),
    rc.rectangle(-205, -128, 410, 240, opt({ fill: col(o.screen || 'sky'), seed: o.seed + 1, strokeWidth: 3 })),
    rc.line(0, 140, 0, 200, opt({ seed: o.seed + 2 })),
    rc.line(-90, 205, 90, 205, opt({ seed: o.seed + 3, strokeWidth: 6 })),
  ],
  laptop: (rc, o) => [
    rc.rectangle(-230, -160, 460, 290, opt({ fill: COL.white, fillStyle: 'solid', seed: o.seed })),
    rc.rectangle(-205, -138, 410, 245, opt({ fill: col(o.screen || 'sky'), seed: o.seed + 1, strokeWidth: 3 })),
    rc.polygon([[-260, 130], [260, 130], [300, 175], [-300, 175]], opt({ fill: '#e6dfd2', fillStyle: 'solid', seed: o.seed + 2 })),
  ],
  phone: (rc, o) => [
    rc.rectangle(-110, -210, 220, 420, opt({ fill: COL.white, fillStyle: 'solid', seed: o.seed })),
    rc.rectangle(-92, -175, 184, 330, opt({ fill: col(o.screen || 'sky'), seed: o.seed + 1, strokeWidth: 3 })),
    rc.circle(0, 185, 26, opt({ seed: o.seed + 2, strokeWidth: 3 })),
  ],
  key: (rc, o) => {
    const w = o.w || Math.max(150, 60 + 46 * String(o.label).length), h = 140;
    return [
      rc.rectangle(-w / 2 + 6, -h / 2 + 16, w, h, opt({ fill: '#cfc6b6', fillStyle: 'solid', seed: o.seed })),
      rc.rectangle(-w / 2, -h / 2, w, h, opt({ fill: COL.white, fillStyle: 'solid', seed: o.seed + 1 })),
    ];
  },
  folder: (rc, o) => [rc.polygon([[-170, -110], [-60, -110], [-35, -80], [170, -80], [170, 120], [-170, 120]], opt({ fill: col(o.color || 'yellow'), seed: o.seed }))],
  photo: (rc, o) => [
    rc.rectangle(-170, -130, 340, 260, opt({ fill: COL.white, fillStyle: 'solid', seed: o.seed })),
    rc.rectangle(-150, -110, 300, 220, opt({ fill: col(o.sky || 'sky'), seed: o.seed + 1, strokeWidth: 2.5 })),
    rc.polygon([[-150, 110], [-60, -10], [10, 60], [70, 0], [150, 110]], opt({ fill: col(o.land || 'green'), seed: o.seed + 2, strokeWidth: 3 })),
    rc.circle(85, -55, 50, opt({ fill: COL.yellow, fillStyle: 'solid', seed: o.seed + 3, strokeWidth: 3 })),
  ],
  ssd: (rc, o) => [
    rc.rectangle(-220, -70, 440, 140, opt({ fill: '#3d3a35', fillStyle: 'solid', seed: o.seed })),
    ...[-140, -50, 40].map((x, i) => rc.rectangle(x, -40, 70, 70, opt({ fill: '#7a756c', fillStyle: 'solid', seed: o.seed + 2 + i, strokeWidth: 3 }))),
    rc.rectangle(140, -25, 50, 50, opt({ fill: COL.yellow, fillStyle: 'solid', seed: o.seed + 9, strokeWidth: 3 })),
  ],
  ram: (rc, o) => [
    rc.rectangle(-240, -60, 480, 120, opt({ fill: COL.green, seed: o.seed })),
    ...[-190, -95, 0, 95].map((x, i) => rc.rectangle(x, -38, 70, 60, opt({ fill: INK, fillStyle: 'solid', seed: o.seed + 1 + i, strokeWidth: 2 }))),
    ...Array.from({ length: 12 }, (_, i) => rc.line(-220 + i * 40, 60, -220 + i * 40, 78, opt({ seed: o.seed + 10 + i, strokeWidth: 4 }))),
  ],
  cpu: (rc, o) => [
    rc.rectangle(-110, -110, 220, 220, opt({ fill: '#cfc6b6', fillStyle: 'solid', seed: o.seed })),
    rc.rectangle(-60, -60, 120, 120, opt({ fill: col(o.color || 'blue'), seed: o.seed + 1 })),
    ...[-80, -40, 0, 40, 80].flatMap((d, i) => [
      rc.line(d, -110, d, -140, opt({ seed: o.seed + 2 + i, strokeWidth: 3 })), rc.line(d, 110, d, 140, opt({ seed: o.seed + 8 + i, strokeWidth: 3 })),
      rc.line(-110, d, -140, d, opt({ seed: o.seed + 14 + i, strokeWidth: 3 })), rc.line(110, d, 140, d, opt({ seed: o.seed + 20 + i, strokeWidth: 3 })),
    ]),
  ],
  router: (rc, o) => [
    rc.rectangle(-170, -40, 340, 100, opt({ fill: COL.white, fillStyle: 'solid', seed: o.seed })),
    rc.line(-110, -40, -150, -170, opt({ seed: o.seed + 1, strokeWidth: 6 })),
    rc.line(110, -40, 150, -170, opt({ seed: o.seed + 2, strokeWidth: 6 })),
    ...[-90, -40, 10].map((x, i) => rc.circle(x, 10, 18, opt({ fill: COL.green, fillStyle: 'solid', seed: o.seed + 3 + i, strokeWidth: 2 }))),
  ],
  wall: (rc, o) => {
    const out = [rc.rectangle(-70, -260, 140, 520, opt({ fill: '#d9825b', seed: o.seed, hachureGap: 14 }))];
    for (let r = 0; r < 8; r++) out.push(rc.line(-70, -260 + r * 65, 70, -260 + r * 65, opt({ seed: o.seed + r + 1, strokeWidth: 2.5 })));
    return out;
  },
  house: (rc, o) => [
    rc.rectangle(-150, -40, 300, 220, opt({ fill: COL.white, fillStyle: 'solid', seed: o.seed })),
    rc.polygon([[-185, -40], [0, -200], [185, -40]], opt({ fill: col(o.color || 'red'), seed: o.seed + 1 })),
    rc.rectangle(-35, 70, 70, 110, opt({ fill: '#a8774f', fillStyle: 'solid', seed: o.seed + 2 })),
    rc.rectangle(60, 10, 60, 55, opt({ fill: COL.sky, seed: o.seed + 3, strokeWidth: 3 })),
  ],
  cloud: (rc, o) => [rc.path('M-160 60 C-230 60 -230 -30 -150 -25 C-150 -110 -30 -120 -10 -60 C20 -130 150 -110 140 -30 C230 -40 230 60 160 60 Z', opt({ fill: col(o.fill || 'white'), fillStyle: 'solid', seed: o.seed }))],
  globe: (rc, o) => [
    rc.circle(0, 0, 300, opt({ fill: COL.sky, seed: o.seed })),
    rc.ellipse(0, 0, 130, 300, opt({ seed: o.seed + 1, strokeWidth: 3 })),
    rc.line(-150, 0, 150, 0, opt({ seed: o.seed + 2, strokeWidth: 3 })),
    rc.path('M-120 -70 Q0 -50 120 -70', opt({ seed: o.seed + 3, strokeWidth: 3 })),
    rc.path('M-120 70 Q0 50 120 70', opt({ seed: o.seed + 4, strokeWidth: 3 })),
  ],
  clock: (rc, o) => [rc.circle(0, 0, 260, opt({ fill: COL.white, fillStyle: 'solid', seed: o.seed })), ...Array.from({ length: 12 }, (_, i) => {
    const a = (i / 12) * Math.PI * 2;
    return rc.line(Math.sin(a) * 105, -Math.cos(a) * 105, Math.sin(a) * 118, -Math.cos(a) * 118, opt({ seed: o.seed + 1 + i, strokeWidth: 3 }));
  })],
  battery: (rc, o) => [
    rc.rectangle(-170, -80, 340, 160, opt({ fill: COL.white, fillStyle: 'solid', seed: o.seed })),
    rc.rectangle(170, -30, 26, 60, opt({ fill: INK, fillStyle: 'solid', seed: o.seed + 1 })),
    rc.rectangle(-150, -60, 300 * (o.level ?? 0.8), 120, opt({ fill: col(o.color || ((o.level ?? 0.8) < 0.25 ? 'red' : 'green')), seed: o.seed + 2, strokeWidth: 2 })),
  ],
  gamepad: (rc, o) => [
    rc.path('M-200 -60 Q-200 -110 -140 -110 L140 -110 Q200 -110 210 -50 L240 80 Q250 140 190 140 Q150 140 120 80 L-120 80 Q-150 140 -190 140 Q-250 140 -240 80 Z', opt({ fill: col(o.color || 'purple'), seed: o.seed })),
    rc.line(-140, -30, -60, -30, opt({ seed: o.seed + 1, strokeWidth: 7 })), rc.line(-100, -70, -100, 10, opt({ seed: o.seed + 2, strokeWidth: 7 })),
    rc.circle(90, -50, 34, opt({ fill: COL.red, fillStyle: 'solid', seed: o.seed + 3, strokeWidth: 3 })), rc.circle(140, -10, 34, opt({ fill: COL.yellow, fillStyle: 'solid', seed: o.seed + 4, strokeWidth: 3 })),
  ],
  person: (rc, o) => [
    rc.circle(0, -150, 110, opt({ fill: '#ffd9b8', fillStyle: 'solid', seed: o.seed })),
    rc.arc(0, -140, 50, 40, 0.2, Math.PI - 0.2, false, opt({ seed: o.seed + 1, strokeWidth: 3.5 })),
    rc.circle(-20, -165, 10, opt({ fill: INK, fillStyle: 'solid', seed: o.seed + 2, strokeWidth: 2 })), rc.circle(20, -165, 10, opt({ fill: INK, fillStyle: 'solid', seed: o.seed + 3, strokeWidth: 2 })),
    rc.polygon([[-55, -85], [55, -85], [70, 90], [-70, 90]], opt({ fill: col(o.color || 'blue'), seed: o.seed + 4 })),
    rc.line(-55, -70, -120, o.wave ? -170 : 30, opt({ seed: o.seed + 5, strokeWidth: 6 })), rc.line(55, -70, 120, 30, opt({ seed: o.seed + 6, strokeWidth: 6 })),
    rc.line(-35, 90, -45, 230, opt({ seed: o.seed + 7, strokeWidth: 6 })), rc.line(35, 90, 45, 230, opt({ seed: o.seed + 8, strokeWidth: 6 })),
  ],
  magnifier: (rc, o) => [rc.circle(-30, -30, 220, opt({ fill: '#dff1ff', seed: o.seed })), rc.line(50, 50, 160, 160, opt({ seed: o.seed + 1, strokeWidth: 16 }))],
  check: (rc, o) => [rc.linearPath([[-80, 0], [-20, 60], [90, -70]], opt({ stroke: col(o.color || 'green'), strokeWidth: 16, seed: o.seed }))],
  cross: (rc, o) => [rc.line(-70, -70, 70, 70, opt({ stroke: col(o.color || 'red'), strokeWidth: 16, seed: o.seed })), rc.line(70, -70, -70, 70, opt({ stroke: col(o.color || 'red'), strokeWidth: 16, seed: o.seed + 1 }))],
  star: (rc, o) => [rc.polygon(Array.from({ length: 10 }, (_, i) => { const a = (i / 10) * Math.PI * 2 - Math.PI / 2, r = i % 2 ? 50 : 120; return [Math.cos(a) * r, Math.sin(a) * r]; }), opt({ fill: col(o.color || 'yellow'), seed: o.seed }))],
  heart: (rc, o) => [rc.path('M0 90 C-200 -30 -110 -170 0 -70 C110 -170 200 -30 0 90 Z', opt({ fill: col(o.color || 'red'), seed: o.seed }))],
  bolt: (rc, o) => [rc.polygon([[20, -160], [-90, 20], [-5, 20], [-30, 160], [90, -30], [5, -30]], opt({ fill: col(o.color || 'yellow'), seed: o.seed }))],
  trash: (rc, o) => [
    rc.polygon([[-110, -90], [110, -90], [85, 150], [-85, 150]], opt({ fill: '#c9c1b3', seed: o.seed })),
    rc.line(-140, -110, 140, -110, opt({ seed: o.seed + 1, strokeWidth: 8 })), rc.rectangle(-40, -140, 80, 30, opt({ seed: o.seed + 2 })),
    ...[-45, 0, 45].map((x, i) => rc.line(x, -50, x * 0.8, 110, opt({ seed: o.seed + 3 + i, strokeWidth: 3 }))),
  ],
  camera: (rc, o) => [
    rc.rectangle(-180, -100, 360, 230, opt({ fill: '#3d3a35', fillStyle: 'solid', seed: o.seed })),
    rc.rectangle(-70, -140, 110, 45, opt({ fill: '#3d3a35', fillStyle: 'solid', seed: o.seed + 1 })),
    rc.circle(0, 15, 170, opt({ fill: COL.white, fillStyle: 'solid', seed: o.seed + 2 })), rc.circle(0, 15, 100, opt({ fill: COL.blue, seed: o.seed + 3 })),
    rc.rectangle(110, -80, 45, 30, opt({ fill: COL.yellow, fillStyle: 'solid', seed: o.seed + 4, strokeWidth: 2 })),
  ],
  bars: (rc, o) => {
    const vals = o.values || [0.4, 0.7, 1];
    const n = vals.length, bw = 360 / n;
    return [rc.line(-220, 160, 220, 160, opt({ seed: o.seed, strokeWidth: 5 })), rc.line(-220, 160, -220, -180, opt({ seed: o.seed + 1, strokeWidth: 5 })),
      ...vals.map((v, i) => rc.rectangle(-200 + i * bw + 10, 160 - 320 * v, bw - 30, 320 * v, opt({ fill: col((o.colors || [])[i] || ['blue', 'orange', 'green', 'red'][i % 4]), seed: o.seed + 2 + i })))];
  },
  desk: (rc, o) => [rc.rectangle(-300, -20, 600, 40, opt({ fill: '#c79a6b', fillStyle: 'solid', seed: o.seed })), rc.line(-260, 20, -260, 220, opt({ seed: o.seed + 1, strokeWidth: 8 })), rc.line(260, 20, 260, 220, opt({ seed: o.seed + 2, strokeWidth: 8 }))],
  shelf: (rc, o) => {
    const out = [rc.rectangle(-220, -260, 440, 520, opt({ fill: '#e6d3b5', fillStyle: 'solid', seed: o.seed }))];
    for (let r = 0; r < 3; r++) {
      out.push(rc.line(-220, -260 + (r + 1) * 173, 220, -260 + (r + 1) * 173, opt({ seed: o.seed + 1 + r, strokeWidth: 5 })));
      for (let b = 0; b < 6; b++) out.push(rc.rectangle(-200 + b * 66, -250 + r * 173, 50, 150, opt({ fill: col(['red', 'blue', 'green', 'orange', 'purple', 'yellow'][(b + r) % 6]), seed: o.seed + 10 + r * 6 + b, strokeWidth: 2.5 })));
    }
    return out;
  },
  satellite: (rc, o) => [
    rc.rectangle(-55, -55, 110, 110, opt({ fill: '#cfc6b6', fillStyle: 'solid', seed: o.seed })),
    rc.rectangle(-250, -40, 170, 80, opt({ fill: COL.blue, seed: o.seed + 1 })), rc.rectangle(80, -40, 170, 80, opt({ fill: COL.blue, seed: o.seed + 2 })),
    rc.line(-80, 0, -55, 0, opt({ seed: o.seed + 3 })), rc.line(55, 0, 80, 0, opt({ seed: o.seed + 4 })),
  ],
  sun: (rc, o) => [rc.circle(0, 0, 200, opt({ fill: COL.yellow, seed: o.seed })), ...Array.from({ length: 10 }, (_, i) => { const a = (i / 10) * Math.PI * 2; return rc.line(Math.cos(a) * 130, Math.sin(a) * 130, Math.cos(a) * 180, Math.sin(a) * 180, opt({ seed: o.seed + 1 + i, strokeWidth: 6, stroke: COL.orange })); })],
  moon: (rc, o) => [rc.path('M40 -120 A130 130 0 1 0 40 120 A100 100 0 1 1 40 -120 Z', opt({ fill: COL.yellow, seed: o.seed }))],
  browser: (rc, o) => [
    rc.rectangle(-300, -200, 600, 400, opt({ fill: COL.white, fillStyle: 'solid', seed: o.seed })),
    rc.line(-300, -130, 300, -130, opt({ seed: o.seed + 1, strokeWidth: 3.5 })),
    ...[0, 1, 2].map((i) => rc.rectangle(-285 + i * 150, -190, 135, 50, opt({ fill: i === 0 ? COL.yellow : '#e6dfd2', fillStyle: 'solid', seed: o.seed + 2 + i, strokeWidth: 3 }))),
    rc.rectangle(-270, -110, 540, 50, opt({ fill: '#f0eadf', fillStyle: 'solid', seed: o.seed + 6, strokeWidth: 3 })),
    ...[0, 1, 2, 3].map((i) => rc.line(-260, -20 + i * 50, 120 - i * 60, -20 + i * 50, opt({ seed: o.seed + 8 + i, strokeWidth: 6, stroke: '#bdb5a6' }))),
  ],
  toggle: (rc, o) => [rc.rectangle(-90, -45, 180, 90, opt({ fill: col(o.on ? 'green' : '#c9c1b3'), fillStyle: 'solid', seed: o.seed }))],
  qr: (rc, o) => {
    const out = [rc.rectangle(-170, -170, 340, 340, opt({ fill: COL.white, fillStyle: 'solid', seed: o.seed }))];
    let s = o.seed * 97 + 13;
    const rnd = () => ((s = (s * 16807) % 2147483647) / 2147483647);
    const cell = 30;
    const finder = (x, y) => out.push(rc.rectangle(x, y, 80, 80, opt({ seed: s % 997, strokeWidth: 9 })), rc.rectangle(x + 25, y + 25, 30, 30, opt({ fill: INK, fillStyle: 'solid', seed: (s + 3) % 997, strokeWidth: 2 })));
    finder(-150, -150); finder(70, -150); finder(-150, 70);
    for (let gy = 0; gy < 10; gy++) for (let gx = 0; gx < 10; gx++) {
      const x = -150 + gx * cell, y = -150 + gy * cell;
      if ((gx < 3 && gy < 3) || (gx > 6 && gy < 3) || (gx < 3 && gy > 6)) continue;
      if (rnd() > 0.55) out.push(rc.rectangle(x + 3, y + 3, cell - 6, cell - 6, opt({ fill: INK, fillStyle: 'solid', seed: (gx * 31 + gy * 7 + o.seed) % 997, strokeWidth: 1.5, roughness: 0.8 })));
    }
    return out;
  },
  fingerprint: (rc, o) => Array.from({ length: 6 }, (_, i) => rc.arc(0, 20, 60 + i * 44, 80 + i * 50, Math.PI * 1.05, Math.PI * 2.0 - 0.05 * i, false, opt({ seed: o.seed + i, strokeWidth: 5, stroke: col(o.color || 'ink') }))),
  plane: (rc, o) => [
    rc.path('M-220 0 Q-200 -30 -120 -30 L180 -30 Q240 -20 250 0 Q240 20 180 30 L-120 30 Q-200 30 -220 0 Z', opt({ fill: COL.white, fillStyle: 'solid', seed: o.seed })),
    rc.polygon([[-20, -25], [60, -25], [-60, -170], [-110, -170]], opt({ fill: col(o.color || 'blue'), seed: o.seed + 1 })),
    rc.polygon([[-20, 25], [60, 25], [-60, 170], [-110, 170]], opt({ fill: col(o.color || 'blue'), seed: o.seed + 2 })),
    rc.polygon([[-190, -20], [-150, -20], [-200, -100], [-230, -100]], opt({ fill: col(o.color || 'blue'), seed: o.seed + 3 })),
  ],
  drop: (rc, o) => [rc.path('M0 -130 C60 -40 100 10 100 60 A100 100 0 0 1 -100 60 C-100 10 -60 -40 0 -130 Z', opt({ fill: col(o.color || 'blue'), seed: o.seed }))],
  ice: (rc, o) => [rc.polygon([[-120, -60], [100, -90], [140, 60], [-90, 90]], opt({ fill: '#dff6ff', seed: o.seed }))],
  water: (rc, o) => [rc.rectangle(-300, -150, 600, 300, opt({ fill: COL.sky, seed: o.seed, hachureGap: 14 })), rc.path('M-300 -150 Q-225 -175 -150 -150 T0 -150 T150 -150 T300 -150', opt({ seed: o.seed + 1, strokeWidth: 4, stroke: COL.blue }))],
  lock: (rc, o) => [rc.arc(0, -40, 160, 200, Math.PI, Math.PI * 2, false, opt({ seed: o.seed, strokeWidth: 14 })), rc.rectangle(-120, -40, 240, 190, opt({ fill: col(o.color || 'yellow'), seed: o.seed + 1 })), rc.circle(0, 45, 40, opt({ fill: INK, fillStyle: 'solid', seed: o.seed + 2 }))],
  chip: (rc, o) => [rc.rectangle(-150, -100, 300, 200, opt({ fill: col(o.color || 'green'), seed: o.seed })), ...Array.from({ length: 6 }, (_, i) => rc.line(-150 + 50 * i + 25, 100, -150 + 50 * i + 25, 130, opt({ seed: o.seed + 1 + i, strokeWidth: 4 })))],
  speaker: (rc, o) => [rc.polygon([[-120, -50], [-50, -50], [40, -130], [40, 130], [-50, 50], [-120, 50]], opt({ fill: '#c9c1b3', seed: o.seed }))],
  wave: (rc, o) => [rc.path(Array.from({ length: 41 }, (_, i) => `${i ? 'L' : 'M'}${-300 + i * 15} ${Math.sin(i * (o.freq || 0.6)) * (o.amp || 60)}`).join(' '), opt({ seed: o.seed, strokeWidth: 6, stroke: col(o.color || 'blue'), roughness: 0.8 }))],
  ruler: (rc, o) => [rc.rectangle(-300, -45, 600, 90, opt({ fill: COL.yellow, seed: o.seed })), ...Array.from({ length: 13 }, (_, i) => rc.line(-280 + i * 46.6, -45, -280 + i * 46.6, i % 2 ? -15 : 5, opt({ seed: o.seed + i + 1, strokeWidth: 3 })))],
  pin: (rc, o) => [rc.path('M0 140 C-40 60 -110 10 -110 -50 A110 110 0 0 1 110 -50 C110 10 40 60 0 140 Z', opt({ fill: col(o.color || 'red'), seed: o.seed })), rc.circle(0, -50, 70, opt({ fill: COL.white, fillStyle: 'solid', seed: o.seed + 1 }))],
  tower: (rc, o) => [rc.polygon([[-90, 250], [0, -250], [90, 250]], opt({ seed: o.seed, hachureGap: 25, fill: '#c9c1b3' })), rc.line(-60, 80, 60, 80, opt({ seed: o.seed + 1 })), rc.line(-30, -80, 30, -80, opt({ seed: o.seed + 2 }))],
  snow: (rc, o) => [0, 1, 2].map((i) => rc.line(Math.cos((i * Math.PI) / 3) * 120, Math.sin((i * Math.PI) / 3) * 120, -Math.cos((i * Math.PI) / 3) * 120, -Math.sin((i * Math.PI) / 3) * 120, opt({ seed: o.seed + i, strokeWidth: 8, stroke: COL.blue }))),
  thermo: (rc, o) => [rc.rectangle(-35, -200, 70, 330, opt({ fill: COL.white, fillStyle: 'solid', seed: o.seed })), rc.circle(0, 160, 120, opt({ fill: col(o.color || 'red'), fillStyle: 'solid', seed: o.seed + 1 })), rc.rectangle(-15, 120 - 300 * (o.level ?? 0.6), 30, 300 * (o.level ?? 0.6), opt({ fill: col(o.color || 'red'), fillStyle: 'solid', seed: o.seed + 2, strokeWidth: 2 }))],
};

/** Eine Form in 3 Varianten erzeugen (boil), Striche für das Selbst-Zeichnen vorbereiten */
function makeShape(parent, o) {
  const g = svgEl('g', {}, parent);
  const variants = [0, 1, 2].map((v) => {
    const vg = svgEl('g', {}, g);
    const seed = (o.seed || (SEED += 7)) + v * 101;
    for (const n of SH[o.o](rsvg, { ...o, seed })) vg.appendChild(n);
    vg.querySelectorAll('path').forEach((pa) => {
      pa.setAttribute('pathLength', '1');
      pa.setAttribute('stroke-linecap', 'round');
      pa.setAttribute('stroke-linejoin', 'round');
      if (pa.getAttribute('fill') && pa.getAttribute('fill') !== 'none') pa._fill = true;
    });
    vg.style.display = v ? 'none' : '';
    return vg;
  });
  if (o.blur) g.setAttribute('filter', 'url(#blur)');
  return { g, variants };
}

// ---------------------------------------------------------------- Szenen aufbauen
const panels = [];
const defs = svgEl('defs');
function build() {
  SPEC.scenes.forEach((sc, i) => {
    const pos = panelPos(i);
    const panel = div('panel', world);
    panel.style.left = pos.x + 'px';
    panel.style.top = pos.y + 'px';
    if (sc.tint) panel.style.background = `radial-gradient(ellipse at 50% 45%, ${col(sc.tint)}33 0%, transparent 65%)`;
    const svg = svgEl('svg', { width: W, height: H, viewBox: `0 0 ${W} ${H}` }, panel);
    if (i === 0) {
      svg.appendChild(defs);
      const f = svgEl('filter', { id: 'blur', x: '-20%', y: '-20%', width: '140%', height: '140%' }, defs);
      svgEl('feGaussianBlur', { stdDeviation: 7 }, f);
    }
    const items = (sc.items || []).map((it, k) => buildItem(panel, svg, it, i * 100 + k));
    panels.push({ sc, panel, svg, items, pos });
  });
}

function buildItem(panel, svg, it, n) {
  const o = { s: 1, r: 0, at: 0, draw: 0.7, ...it };
  o.seed = o.seed || 1000 + n * 13;
  if (o.o === 'text' || o.o === 'title') {
    const e = div('txt ' + (o.o === 'title' ? 'marker' : 'hand'), panel, o.t);
    Object.assign(e.style, { left: o.x - (o.w || 960) / 2 + 'px', top: o.y + 'px', width: (o.w || 960) + 'px', whiteSpace: o.o === 'title' ? 'nowrap' : 'normal', fontSize: (o.size || (o.o === 'title' ? 110 : 64)) + 'px', color: col(o.color), textAlign: o.align || 'center' });
    o.el = e;
    return o;
  }
  if (o.o === 'img') {
    const box = div('imgbox', panel, `<img src="${IMG(o.src)}">`);
    Object.assign(box.style, { left: o.x - o.w / 2 + 'px', top: o.y - o.h / 2 + 'px', width: o.w + 'px', height: o.h + 'px' });
    o.el = box;
    o.frame = makeShape(svg, { o: 'rect', w: o.w + 24, h: o.h + 24, seed: o.seed, sw: 6 });
    o.frame.g.style.pointerEvents = 'none';
    return o;
  }
  if (o.o === 'arrow') {
    const [x1, y1] = o.from, [x2, y2] = o.to;
    const mx = (x1 + x2) / 2 + (o.bend || 0) * (y2 - y1) * 0.3, my = (y1 + y2) / 2 - (o.bend || 0) * (x2 - x1) * 0.3;
    const a = Math.atan2(y2 - my, x2 - mx), L = 40;
    SH._arrow = (rc, oo) => [
      rc.path(`M${x1} ${y1} Q${mx} ${my} ${x2} ${y2}`, opt({ seed: oo.seed, strokeWidth: o.sw || 7, stroke: col(o.color) })),
      rc.linearPath([[x2 - L * Math.cos(a - 0.45), y2 - L * Math.sin(a - 0.45)], [x2, y2], [x2 - L * Math.cos(a + 0.45), y2 - L * Math.sin(a + 0.45)]], opt({ seed: oo.seed + 1, strokeWidth: o.sw || 7, stroke: col(o.color) })),
    ];
    o.shape = makeShape(svg, { o: '_arrow', seed: o.seed });
    o.abs = true;
    return o;
  }
  if (o.o === 'mark') {
    // Textmarker: gelber Streifen, wird von links nach rechts gezogen
    SH._mark = (rc, oo) => [rc.rectangle(o.x - o.w / 2, o.y - o.h / 2, o.w, o.h, opt({ fill: col(o.color || 'yellow'), fillStyle: 'solid', stroke: 'none', seed: oo.seed, roughness: 2.2 }))];
    o.shape = makeShape(svg, { o: '_mark', seed: o.seed });
    o.shape.g.style.mixBlendMode = 'multiply';
    o.shape.g.style.opacity = 0.75;
    svg.insertBefore(o.shape.g, svg.firstChild === defs ? defs.nextSibling : svg.firstChild);
    o.abs = true;
    return o;
  }
  if (o.o === 'count') {
    const e = div('txt marker', panel, '');
    Object.assign(e.style, { left: o.x - 450 + 'px', top: o.y + 'px', width: '900px', fontSize: (o.size || 220) + 'px', color: col(o.color || 'ink'), textAlign: 'center' });
    o.el = e;
    return o;
  }
  if (o.o === 'waves') {
    // Funk-/Schallwellen: Bögen laufen fortlaufend nach außen
    o.rings = Array.from({ length: o.n || 4 }, (_, k) => {
      SH._ring = (rc, oo) => [rc.arc(0, 0, 200, 200, (o.a0 ?? -0.9), (o.a1 ?? 0.9), false, opt({ seed: oo.seed, strokeWidth: 7, stroke: col(o.color || 'blue') }))];
      const sh = makeShape(svg, { o: '_ring', seed: o.seed + k * 5 });
      return sh;
    });
    return o;
  }
  if (!SH[o.o]) throw new Error('Unbekanntes Element: ' + o.o);
  o.shape = makeShape(svg, o);
  if (o.o === 'key') {
    const label = svgEl('text', { x: 0, y: 22, 'text-anchor': 'middle', 'font-family': 'Kalam', 'font-weight': 700, 'font-size': 68, fill: INK }, o.shape.g);
    label.textContent = o.label;
    o.label_el = label;
  }
  if (o.o === 'folder' && o.label) {
    const label = svgEl('text', { x: 0, y: 40, 'text-anchor': 'middle', 'font-family': 'Kalam', 'font-weight': 700, 'font-size': 56, fill: INK }, o.shape.g);
    label.textContent = o.label;
  }
  if (o.o === 'clock') o.hands = [svgEl('line', { x1: 0, y1: 0, x2: 0, y2: -80, stroke: INK, 'stroke-width': 9, 'stroke-linecap': 'round' }, o.shape.g), svgEl('line', { x1: 0, y1: 0, x2: 0, y2: -55, stroke: COL.red, 'stroke-width': 9, 'stroke-linecap': 'round' }, o.shape.g)];
  if (o.label2) {
    const l = svgEl('text', { x: 0, y: o.label2y || 0, 'text-anchor': 'middle', 'font-family': 'Kalam', 'font-weight': 700, 'font-size': o.label2size || 52, fill: col(o.label2color) }, o.shape.g);
    l.textContent = o.label2;
  }
  return o;
}

// ---------------------------------------------------------------- Zeitleiste
const DUR = [], STARTS = [];
let TOTAL = 0;
function timeline() {
  // ein Absatz = eine Szene
  SPEC.scenes.forEach((_, i) => {
    STARTS.push(TOTAL);
    DUR.push(C.durations[i] || 3);
    TOTAL += DUR[i];
  });
  window.TOTAL = TOTAL;
}
const at = (D, v) => (v <= 1 ? v * D : v); // Bruchteil der Szene oder Sekunden

function kfPos(lt, D, o) {
  let x = o.x, y = o.y, s = o.s, r = o.r;
  if (o.move) {
    const keys = o.move.map(([f, kx, ky, ks, kr]) => [at(D, f), kx ?? x, ky ?? y, ks ?? s, kr ?? r]);
    const k = keys.findIndex(([t]) => lt < t);
    if (k === -1) [, x, y, s, r] = keys[keys.length - 1];
    else if (k > 0) {
      const [t0, x0, y0, s0, r0] = keys[k - 1], [t1, x1, y1, s1, r1] = keys[k];
      const e = E.io(clamp((lt - t0) / (t1 - t0)));
      x = lerp(x0, x1, e); y = lerp(y0, y1, e); s = lerp(s0, s1, e); r = lerp(r0, r1, e);
    } else [, x, y, s, r] = keys[0];
  }
  if (o.bob) y += Math.sin(lt * 2.4 + o.seed) * o.bob;
  if (o.sway) r += Math.sin(lt * 1.8 + o.seed) * o.sway;
  if (o.spin) r += lt * o.spin;
  if (o.pulse) s *= 1 + Math.sin(lt * 5) * o.pulse;
  if (o.shake && lt > at(D, o.shakeAt || 0)) x += Math.sin(lt * 40) * o.shake;
  return { x, y, s, r };
}

function drawItem(o, lt, D, boil) {
  const t0 = at(D, o.at);
  const k = clamp((lt - t0) / o.draw);
  const out = o.out !== undefined ? E.io(clamp((lt - at(D, o.out)) / 0.35)) : 0;
  const vis = k > 0 && out < 1;
  if (o.el) {
    o.el.style.display = vis ? '' : 'none';
    if (o.frame && !vis) o.frame.g.style.display = 'none';
    if (!vis) return;
    const pos = kfPos(lt, D, o);
    if (o.o === 'count') {
      const v = lerp(o.from || 0, o.to, E.out(clamp((lt - t0) / (o.dur || 1.4))));
      o.el.textContent = (o.prefix || '') + v.toLocaleString('en-US', { maximumFractionDigits: o.dec || 0, minimumFractionDigits: o.dec || 0 }) + (o.suffix || '');
      o.el.style.transform = `translate(${pos.x - o.x}px, ${pos.y - o.y}px) scale(${pos.s * (0.7 + 0.3 * E.back(k))}) rotate(${pos.r + (boil - 1) * 0.6}deg)`;
      return;
    }
    if (o.o === 'img') {
      o.el.style.opacity = E.out(clamp((lt - t0 - 0.3) / 0.4)) * (1 - out);
      o.el.style.transform = `translate(${pos.x - o.x}px, ${pos.y - o.y}px) scale(${pos.s}) rotate(${pos.r}deg)`;
      showShape(o.frame, k, boil, out, `translate(${pos.x} ${pos.y}) scale(${pos.s}) rotate(${pos.r})`);
      return;
    }
    // Text: wird von links nach rechts „geschrieben“ (Schnitt wandert mit), leicht verwackelt
    const kw = clamp((lt - t0) / (o.draw * Math.max(1, String(o.t).length / 14)));
    o.el.style.clipPath = `inset(-20% ${100 - kw * 100}% -20% -5%)`;
    o.el.style.opacity = 1 - out;
    o.el.style.transform = `translate(${pos.x - o.x}px, ${pos.y - o.y}px) rotate(${pos.r + (boil - 1) * 0.4}deg) scale(${pos.s})`;
    return;
  }
  if (o.rings) {
    o.rings.forEach((sh, j) => {
      const ph = ((lt - t0) * (o.speed || 0.7) + j / o.rings.length) % 1;
      const on = lt > t0 && out < 1;
      sh.g.style.display = on ? '' : 'none';
      if (!on) return;
      sh.variants.forEach((v, vi) => (v.style.display = vi === boil ? '' : 'none'));
      const sc = (o.s || 1) * (0.3 + ph * (o.spread || 1.6));
      sh.g.setAttribute('transform', `translate(${o.x} ${o.y}) rotate(${o.r || 0}) scale(${sc})`);
      sh.g.style.opacity = (1 - ph) * (1 - out);
    });
    return;
  }
  const pos = o.abs ? { x: 0, y: 0, s: 1, r: 0 } : kfPos(lt, D, o);
  let extra = '';
  if (o.o === 'key' && o.press !== undefined) {
    const presses = [].concat(o.press);
    const down = presses.some((pt) => lt > at(D, pt) && lt < at(D, pt) + 0.25);
    extra = down ? ' translate(4 14)' : '';
  }
  const pop = o.pop === false ? 1 : 0.85 + 0.15 * E.back(clamp((lt - t0) / 0.5));
  showShape(o.shape, k, boil, out, `translate(${pos.x} ${pos.y}) rotate(${pos.r}) scale(${pos.s * pop})${extra}`);
  if (o.hands) {
    const tt = (lt - t0) * (o.speed || 1);
    o.hands[0].setAttribute('transform', `rotate(${tt * 30})`);
    o.hands[1].setAttribute('transform', `rotate(${tt * 360 * 0.2})`);
  }
}

function showShape(sh, k, boil, out, transform) {
  const vis = k > 0 && out < 1;
  sh.g.style.display = vis ? '' : 'none';
  if (!vis) return;
  sh.g.setAttribute('transform', transform);
  sh.g.style.opacity = 1 - out;
  sh.variants.forEach((v, vi) => {
    v.style.display = vi === boil ? '' : 'none';
    if (vi !== boil) return;
    // Selbst-Zeichnen: alle Striche gleichzeitig vom Anfang zum Ende, Flächen blenden ein
    v.querySelectorAll('path').forEach((pa) => {
      if (pa._fill) pa.style.fillOpacity = clamp((k - 0.4) / 0.6);
      pa.style.strokeDasharray = '1 1';
      pa.style.strokeDashoffset = String(1 - E.out(k));
    });
  });
}

// ---------------------------------------------------------------- Untertitel (Handschrift, aktuelles Wort unterstrichen)
const cap = div('cap', stage);
function drawCaptions(t) {
  const c = C.captions.find((x) => t >= x.t0 && t < x.t1);
  if (!c) { cap.innerHTML = ''; return; }
  const words = c.text.split(' ');
  const per = (c.t1 - c.t0) / words.length;
  cap.innerHTML = words.map((w, i) => {
    const on = t >= c.t0 + i * per && t < c.t0 + (i + 1) * per;
    return `<span class="${on ? 'on' : ''}">${w}</span>`;
  }).join(' ');
}

// ---------------------------------------------------------------- Kamera + Bild
const PAN = 0.7;
let fitted = false;
/** Überschriften (ohne Umbruch) verkleinern, bis sie in ihre Breite passen – erst wenn die Schriften geladen sind */
function fitTitles() {
  panels.forEach((pn) => pn.items.forEach((o) => {
    if (o.o !== 'title' || !o.el) return;
    const w = o.w || 960;
    let fs = parseFloat(o.el.style.fontSize);
    o.el.style.display = '';
    while (o.el.scrollWidth > w + 2 && fs > 40) { fs -= 4; o.el.style.fontSize = fs + 'px'; }
  }));
}
window.render = async (t) => {
  if (!fitted) { await document.fonts.ready; fitTitles(); fitted = true; }
  const boil = Math.floor(t * FPS / 4) % 3;
  let i = STARTS.findIndex((s, k) => t >= s && t < s + DUR[k]);
  if (i < 0) i = t < 0 ? 0 : panels.length - 1;
  const lt = t - STARTS[i];
  // Kamera: fährt in den ersten 0,7 s der Szene von der vorigen Tafel herüber, danach langsames Heranzoomen
  const cur = panels[i].pos, prev = panels[Math.max(0, i - 1)].pos;
  const e = i > 0 ? E.io(clamp(lt / PAN)) : 1;
  const cx = lerp(prev.x, cur.x, e), cy = lerp(prev.y, cur.y, e);
  const zoom = 1 + 0.035 * clamp(lt / DUR[i]) - (i > 0 ? 0.06 * Math.sin(Math.PI * clamp(lt / PAN)) : 0);
  const rot = (panels[i].sc.tilt || 0) * e;
  world.style.transform = `translate(${W / 2}px, ${H / 2}px) scale(${zoom}) rotate(${rot}deg) translate(${-cx - W / 2}px, ${-cy - H / 2}px)`;
  panels.forEach((pn, k) => {
    const on = Math.abs(k - i) <= 1;
    pn.panel.style.display = on ? '' : 'none';
    if (!on) return;
    const D = DUR[k], plt = t - STARTS[k];
    // vorige Tafel bleibt stehen (fertig gezeichnet), nächste ist noch leer
    pn.items.forEach((o) => drawItem(o, k < i ? D : plt, D, boil));
  });
  drawCaptions(t);
  await document.fonts.ready;
};

build();
timeline();
window.SFX = [];
SPEC.scenes.forEach((sc, i) => {
  if (i > 0) window.SFX.push({ t: STARTS[i] + 0.05, type: 'whoosh' });
  (sc.items || []).forEach((o) => {
    if (o.o === 'key' && o.press !== undefined) [].concat(o.press).forEach((pt) => window.SFX.push({ t: STARTS[i] + at(DUR[i], pt), type: 'click' }));
    if (o.sfx) window.SFX.push({ t: STARTS[i] + at(DUR[i], o.at) + 0.05, type: o.sfx });
  });
});
