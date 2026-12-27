// Automatische Shorts: Szenen kommen als JSON (CONFIG.spec.scenes), ein Absatz Sprechtext = eine Szene.
// Nach motion/core.js, shorts/common.js und shorts/month.js laden. Szenentypen siehe docs/VIDEO-AUTO.md.
const SPEC = C.spec;
const IMG = (n) => (n && n.includes('/') ? n : P(n));
const PRODUCTS = {
  SlimSort: { name: 'Slim', grad: 'Sort', icon: 'icon-ss', color: 'linear-gradient(90deg, #1560f0, #0a9fd0)' },
  SlimManager: { name: 'Slim', grad: 'Manager', icon: 'icon-sm', color: 'linear-gradient(90deg,#7c4dff,#3b6cff)' },
  SlimKit: { name: 'Slim', grad: 'Kit', icon: 'icon-sk', color: 'linear-gradient(90deg,#0aa37f,#1ec8a0)' },
  SlimClick: { name: 'Slim', grad: 'Click', icon: 'icon-sc', color: 'linear-gradient(90deg,#f0590a,#ffb020)' },
};
const at = (D, f) => (typeof f === 'number' && f <= 1 ? f * D : f);

/** Überschrift oben (falls vorhanden) – erscheint weich */
function topHead(r, sc, top = 170, size = 84) {
  return sc.head ? head(r, sc.head, sc.headTop || top, sc.headSize || size) : null;
}
function hint(r, sc, top) {
  return sc.hint ? chip(r, sc.hint, sc.hintTop || top, 40) : null;
}

const TYPES = {
  // Großes Emoji + Titel Wort für Wort + Untertitel (Hook)
  title(sc) {
    scene('title', (r, s) => {
      if (sc.emoji) { s.e = el('div', 'abs head', r, sc.emoji); css(s.e, { top: '430px', fontSize: '260px' }); }
      s.t = words(r, sc.text, { left: '50px', right: '50px', top: sc.emoji ? '820px' : '640px', textAlign: 'center', fontSize: (sc.size || 112) + 'px', fontWeight: 900, letterSpacing: '-3px', lineHeight: 1.05 });
      if (sc.sub) s.s = sub(r, sc.sub, sc.emoji ? 1250 : 1080, 56);
      s.h = hint(r, sc, 1450);
    }, (s, lt, D) => {
      if (s.e) s.e.style.transform = `scale(${E.back(p(lt, 0, 0.5))}) rotate(${6 * Math.sin(lt * 2)}deg)`;
      drawWords(s.t, lt, 0.1, 0.08);
      if (s.s) fadeIn(s.s, lt, Math.min(1.2, D * 0.4));
      if (s.h) chipIn(s.h, lt, D * 0.55);
    });
    scenes[scenes.length - 1].sfx = () => [{ t: 0.05, type: 'whoosh' }];
  },

  // Tastenkürzel groß, gedrückt im Takt; danach Ergebnis-Chip
  keys(sc) {
    scene('keys', (r, s) => {
      s.h = topHead(r, sc);
      s.k = keyBox(r, sc.keysTop || 700);
      if (sc.emoji) { s.e = el('div', 'abs head', r, sc.emoji); css(s.e, { top: '1000px', fontSize: '200px' }); }
      if (sc.result) s.res = chip(r, sc.result, sc.emoji ? 1300 : 1050, 46);
      s.c = sc.combos || [sc.keys];
    }, (s, lt, D) => {
      if (s.h) fadeIn(s.h, lt, 0.05);
      const n = s.c.length;
      const presses = s.c.map((c, i) => [D * (0.25 + (0.5 * i) / Math.max(1, n)), c]);
      // Taste bleibt sichtbar (statt nur kurz aufzublitzen)
      const cur = [...presses].reverse().find(([t]) => lt >= t - 0.7) || presses[0];
      const [t, label] = cur;
      const kk = p(lt, t - 0.05, 0.1) * (1 - p(lt, t + 0.12, 0.12));
      s.k.innerHTML = label.map((x) => `<kbd style="transform:translateY(${kk * 10}px);box-shadow:0 ${12 - kk * 10}px 0 #9aa3b5,0 24px 50px rgba(0,0,0,.55)${x.length > 2 ? ';min-width:200px' : ''}">${x}</kbd>`).join('<span class="plus">+</span>');
      s.k.style.opacity = p(lt, 0.1, 0.25);
      if (s.e) s.e.style.transform = `scale(${E.back(p(lt, presses[0][0] + 0.1, 0.45))})`;
      if (s.res) chipIn(s.res, lt, presses[0][0] + 0.25);
    });
    scenes[scenes.length - 1].sfx = (D) => (sc.combos || [sc.keys]).map((_, i, a) => ({ t: D * (0.25 + (0.5 * i) / Math.max(1, a.length)), type: 'click' }));
  },

  // Liste: Zeilen erscheinen nacheinander (Emoji, Text, optional Wert rechts)
  list(sc) {
    scene('list', (r, s) => {
      s.h = topHead(r, sc);
      s.l = el('div', 'abs', r);
      css(s.l, { left: '80px', right: '80px', top: (sc.top || 470) + 'px' });
      s.rows = sc.items.map(([e, txt, v]) => {
        const row = el('div', '', s.l, `<span style="font-size:70px;width:110px;flex:none">${e}</span><span style="flex:1">${txt}</span>${v ? `<span style="color:#7cc8ff;font-weight:800">${v}</span>` : ''}`);
        css(row, { display: 'flex', alignItems: 'center', gap: '16px', padding: '26px 34px', margin: '0 0 22px', borderRadius: '30px', background: 'rgba(16,20,30,.88)',
          border: '1px solid rgba(255,255,255,.08)', fontSize: (sc.size || 50) + 'px', fontWeight: 800, boxShadow: '0 16px 40px rgba(0,0,0,.4)' });
        return row;
      });
    }, (s, lt, D) => {
      if (s.h) fadeIn(s.h, lt, 0.05);
      const n = s.rows.length, span = D * 0.75;
      s.rows.forEach((e, i) => {
        const k = E.out(p(lt, 0.25 + (span * i) / n, 0.4));
        e.style.opacity = k;
        e.style.transform = `translateX(${(1 - k) * -80}px)`;
      });
    });
    scenes[scenes.length - 1].sfx = (D) => sc.items.map((_, i, a) => ({ t: 0.25 + (D * 0.75 * i) / a.length, type: 'pop' }));
  },

  // Nummerierte Schritte
  steps(sc) {
    TYPES.list({ ...sc, items: sc.steps.map((x, i) => [`<span style="display:inline-grid;place-items:center;width:84px;height:84px;border-radius:50%;background:linear-gradient(135deg,#2f7bff,#1ec8f0);font-size:46px;font-weight:900">${i + 1}</span>`, x]) });
  },

  // Neutrales Einstellungsfenster, Mauszeiger klickt eine Zeile, optional Schalter geht an
  settings(sc) {
    scene('settings', (r, s) => {
      s.h = topHead(r, sc);
      s.w = settingsWin(r, sc.title || 'Settings', sc.rows, { y: sc.top || 480 });
      s.c = cursor(r);
      if (sc.toggle) {
        const row = s.w.rows[sc.hi];
        s.sw = el('span', '', row.querySelector('.v'), '<i></i>');
        css(s.sw, { display: 'inline-block', width: '110px', height: '60px', borderRadius: '30px', background: '#3a404c', position: 'relative', verticalAlign: 'middle' });
        css(s.sw.firstChild, { position: 'absolute', top: '6px', left: '6px', width: '48px', height: '48px', borderRadius: '50%', background: '#fff', display: 'block' });
      }
      s.h2 = hint(r, sc, 1480);
    }, (s, lt, D) => {
      if (s.h) fadeIn(s.h, lt, 0.05);
      const k = E.out(p(lt, 0.1, 0.5));
      s.w.style.opacity = k;
      s.w.style.transform = `translateY(${(1 - k) * 60}px)`;
      const row = s.w.rows[sc.hi];
      const ry = (sc.top || 480) + 120 + sc.hi * 132;
      const tc = D * 0.45;
      moveCursor(s.c, lt, [[0, 980, 1650], [tc - 0.1, 860, ry], [D, 870, ry + 10]]);
      s.c.style.opacity = p(lt, 0.2, 0.2);
      s.w.rows.forEach((e, i) => highlight(e, i === sc.hi && lt > tc - 0.4, lt));
      // optional: Wert der Zeile ändert sich nach dem Klick (z. B. „Enabled“ → „Disabled“)
      if (sc.set) { const v = row.querySelector('.v'); v.textContent = lt > tc ? sc.set : sc.rows[sc.hi][1]; v.style.color = lt > tc ? '#ff8a8a' : '#a9b3c8'; }
      if (s.sw) {
        const on = E.out(p(lt, tc, 0.25));
        s.sw.style.background = on > 0.5 ? '#2fbf71' : '#3a404c';
        s.sw.firstChild.style.left = 6 + 50 * on + 'px';
      }
      if (s.h2) chipIn(s.h2, lt, tc + 0.4);
    });
    scenes[scenes.length - 1].sfx = (D) => [{ t: D * 0.45, type: 'click' }];
  },

  // Balken zum Vergleichen
  bars(sc) {
    scene('bars', (r, s) => {
      s.h = topHead(r, sc);
      const max = sc.max || Math.max(...sc.bars.map((b) => b[1]));
      s.b = sc.bars.map(([label, v, color, suffix], i) => {
        const y = (sc.top || 520) + i * 230;
        const l = el('div', 'abs', r, label);
        css(l, { left: '90px', top: y + 'px', fontSize: '50px', fontWeight: 800 });
        const track = el('div', 'bar2', r);
        css(track, { left: '90px', width: '900px', top: y + 80 + 'px', height: '70px', borderRadius: '35px' });
        const fill = el('i', '', track);
        css(fill, { width: '0%', borderRadius: '35px', background: color || 'linear-gradient(90deg,#2f7bff,#1ec8f0)' });
        const val = el('div', 'abs', r, '');
        css(val, { right: '100px', top: y + 'px', fontSize: '50px', fontWeight: 900, color: '#7cc8ff' });
        return { fill, val, v, max, suffix: suffix || '', dec: sc.decimals || 0 };
      });
    }, (s, lt, D) => {
      if (s.h) fadeIn(s.h, lt, 0.05);
      s.b.forEach((b, i) => {
        const k = E.out(p(lt, 0.3 + i * D * 0.18, 0.9));
        b.fill.style.width = (100 * k * b.v) / b.max + '%';
        b.val.textContent = (b.v * k).toFixed(b.dec) + b.suffix;
      });
    });
  },

  // Große Zahl zählt hoch
  number(sc) {
    scene('number', (r, s) => {
      s.h = topHead(r, sc);
      s.n = big(r, '', sc.top || 640, sc.size || 230);
      if (sc.sub) s.s = sub(r, sc.sub, (sc.top || 640) + (sc.size || 230) + 60, 58);
      s.h2 = hint(r, sc, 1400);
    }, (s, lt, D) => {
      if (s.h) fadeIn(s.h, lt, 0.05);
      const k = E.out(p(lt, 0.2, Math.min(1.6, D * 0.5)));
      const v = (sc.from || 0) + (sc.value - (sc.from || 0)) * k;
      s.n.innerHTML = `<span class="grad">${sc.prefix || ''}${v.toLocaleString('en-US', { maximumFractionDigits: sc.decimals || 0, minimumFractionDigits: sc.decimals || 0 })}${sc.suffix || ''}</span>`;
      s.n.style.transform = `scale(${0.85 + 0.15 * E.back(p(lt, 0.1, 0.5))})`;
      if (s.s) fadeIn(s.s, lt, D * 0.45);
      if (s.h2) chipIn(s.h2, lt, D * 0.6);
    });
  },

  // Zwei Karten nebeneinander (links schlecht, rechts gut)
  vs(sc) {
    scene('vs', (r, s) => {
      s.h = topHead(r, sc);
      const card = (o, x, good) => {
        const c = el('div', 'abs', r, `<div style="font-size:${o.size || 130}px;font-weight:900;line-height:1.05">${o.big}</div><div style="font-size:44px;font-weight:700;color:#c7d0e2;margin-top:20px;line-height:1.25">${o.t}</div>`);
        css(c, { left: x + 'px', top: (sc.top || 560) + 'px', width: '440px', minHeight: '620px', padding: '50px 30px', borderRadius: '40px', textAlign: 'center',
          background: good ? 'linear-gradient(160deg, rgba(47,191,113,.28), rgba(16,20,30,.92))' : 'linear-gradient(160deg, rgba(255,107,107,.25), rgba(16,20,30,.92))',
          border: `2px solid ${good ? 'rgba(62,224,137,.5)' : 'rgba(255,107,107,.45)'}`, boxShadow: '0 30px 80px rgba(0,0,0,.5)' });
        return c;
      };
      s.a = card(sc.left, 70, false);
      s.b = card(sc.right, 570, true);
      s.vs = el('div', 'abs head', r, 'vs');
      css(s.vs, { top: (sc.top || 560) + 250 + 'px', fontSize: '70px', color: '#a9b3c8' });
    }, (s, lt, D) => {
      if (s.h) fadeIn(s.h, lt, 0.05);
      const ka = E.out(p(lt, 0.2, 0.5)), kb = E.out(p(lt, D * 0.4, 0.5));
      css(s.a, { opacity: ka, transform: `translateX(${(1 - ka) * -100}px)` });
      css(s.b, { opacity: kb, transform: `translateX(${(1 - kb) * 100}px) scale(${1 + 0.02 * Math.sin(lt * 4) * kb})` });
      s.vs.style.opacity = p(lt, 0.5, 0.3);
    });
    scenes[scenes.length - 1].sfx = (D) => [{ t: 0.2, type: 'whoosh' }, { t: D * 0.4, type: 'pop' }];
  },

  // Bild (App-Bildschirmfoto) im Laptop, Handy oder als Kasten
  image(sc) {
    scene('image', (r, s) => {
      s.h = topHead(r, sc);
      const src = IMG(sc.src);
      if (sc.frame === 'phone') s.o = { win: phone(r, src, { x: 350, y: sc.top || 420, w: 380 }) };
      else if (sc.frame === 'shot') s.o = { win: shot(r, src, { x: (1080 - (sc.w || 960)) / 2, y: sc.top || 460, w: sc.w || 960, h: sc.h || 540, fit: sc.fit || 'cover', pos: sc.pos || '50% 50%' }) };
      else s.o = laptop(r, src, 940, sc.cy || 900);
      if (sc.sub) s.s = sub(r, sc.sub, sc.subTop || 1380, 54);
      s.h2 = hint(r, sc, 1480);
    }, (s, lt, D) => {
      if (s.h) fadeIn(s.h, lt, 0.05);
      const k = E.out(p(lt, 0.1, 0.7));
      if (s.o.img) place(s.o, { s: 0.9 + 0.08 * k + 0.02 * (lt / D), ry: -12 * (1 - k), y: 40 * (1 - k) });
      else css(s.o.win, { opacity: k, transform: `translateY(${(1 - k) * 60}px) scale(${1 + 0.03 * (lt / D)})` });
      if (s.s) fadeIn(s.s, lt, D * 0.4);
      if (s.h2) chipIn(s.h2, lt, D * 0.5);
    });
  },

  // Fotoraster (gemalte Fotos); markierte bekommen ein Schild und werden aussortiert
  photos(sc) {
    scene('photos', (r, s) => {
      s.h = topHead(r, sc);
      const cols = 3, w = 300, gap = 24, x0 = (1080 - (cols * w + (cols - 1) * gap)) / 2, y0 = sc.top || 430;
      s.cells = sc.imgs.map((n, i) => {
        const c = el('div', 'abs', r, `<img src="${IMG(n)}" style="width:100%;height:100%;object-fit:cover;display:block">`);
        css(c, { left: x0 + (i % cols) * (w + gap) + 'px', top: y0 + Math.floor(i / cols) * (w * 0.75 + gap) + 'px', width: w + 'px', height: w * 0.75 + 'px',
          borderRadius: '20px', overflow: 'hidden', boxShadow: '0 14px 40px rgba(0,0,0,.5)' });
        const m = (sc.marks || {})[i];
        if (m) {
          c._tag = el('div', 'tag', c, m);
          css(c._tag, { left: '12px', top: '12px', background: '#ff4d5e', color: '#fff', fontSize: '28px', padding: '6px 16px' });
        }
        return c;
      });
      s.h2 = hint(r, sc, 1500);
    }, (s, lt, D) => {
      if (s.h) fadeIn(s.h, lt, 0.05);
      const tm = D * 0.4;
      s.cells.forEach((c, i) => {
        const k = E.out(p(lt, 0.1 + i * 0.04, 0.4));
        let tr = `scale(${0.9 + 0.1 * k})`;
        if (c._tag) {
          const kt = E.back(p(lt, tm + i * 0.06, 0.35));
          c._tag.style.opacity = p(lt, tm + i * 0.06, 0.1);
          c._tag.style.transform = `scale(${kt})`;
          const out = sc.remove ? E.io(p(lt, D * 0.72, 0.5)) : 0;
          c.style.boxShadow = lt > tm ? '0 0 0 6px #ff4d5e, 0 14px 40px rgba(0,0,0,.5)' : '0 14px 40px rgba(0,0,0,.5)';
          tr += ` translateY(${out * 900}px) rotate(${out * 14}deg)`;
          c.style.opacity = k * (1 - out);
        } else c.style.opacity = k;
        c.style.transform = tr;
      });
      if (s.h2) chipIn(s.h2, lt, D * 0.7);
    });
    scenes[scenes.length - 1].sfx = (D) => Object.keys(sc.marks || {}).map((_, j) => ({ t: D * 0.4 + j * 0.06, type: 'pop' })).concat(sc.remove ? [{ t: D * 0.72, type: 'whoosh' }] : []);
  },

  // Abschluss Werbung
  cta(sc) {
    const pr = PRODUCTS[sc.product];
    productCta({ name: pr.name, grad: pr.grad, icon: P(pr.icon), app: IMG(sc.app), color: pr.color, sub: sc.sub });
  },

  // Abschluss allgemeiner Videos
  follow(sc) {
    followScene(sc.topic || 'more PC tips');
  },
};

for (const sc of SPEC.scenes) {
  if (!TYPES[sc.type]) throw new Error('Unbekannter Szenentyp: ' + sc.type);
  TYPES[sc.type](sc);
}
start({ captionTop: 1680 });
