/**
 * v2.1 Aufräumen: findet Fotos, die man meist nicht behalten will –
 * unscharf, viel zu dunkel/hell, Bildschirmfotos, sehr ähnliche Fotos (auch zeitlich weit auseinander)
 * und große Videos. Reine Funktionen ohne Oberfläche – dadurch gut testbar.
 * Gelöscht wird nie automatisch: Die App zeigt nur, der Nutzer entscheidet (und kann alles rückgängig machen).
 */
import type { Hash } from './series';

// Eigene Kopie (statt Import), damit die Datei ohne Bundler testbar bleibt
function popcount(n: number) {
  n = n - ((n >>> 1) & 0x55555555);
  n = (n & 0x33333333) + ((n >>> 2) & 0x33333333);
  return (((n + (n >>> 4)) & 0x0f0f0f0f) * 0x01010101) >>> 24;
}
const hamming = (a: Hash, b: Hash) => popcount((a[0] ^ b[0]) >>> 0) + popcount((a[1] ^ b[1]) >>> 0);

export type CleanCat = 'blurry' | 'dark' | 'bright' | 'screenshots' | 'similar' | 'big';
export const CLEAN_CATS: CleanCat[] = ['blurry', 'dark', 'bright', 'screenshots', 'similar', 'big'];

export interface CleanInput {
  id: number;
  name: string;
  dir: string;
  ext: string;
  kind: 'image' | 'video';
  size: number;
  /** Aufnahmezeit aus den Fotodaten (fehlt bei Bildschirmfotos meist) */
  t?: number;
  hash?: Hash;
  sharp?: number;
  bright?: number;
}

export interface CleanResult {
  cats: Record<CleanCat, number[]>;
  /** Gruppen sehr ähnlicher Fotos (je ≥ 2 IDs) */
  groups: number[][];
}

/** Unter diesem Wert ist ein Foto sicher unscharf (Laplace-Streuung auf 320 px Breite, siehe analysis.worker.ts). */
export const BLUR_ABS = 10;
/** Ab so vielen analysierten Fotos zählt zusätzlich der Vergleich mit dem typischen Foto der Sammlung. */
const BLUR_MIN_SAMPLE = 12;
export const DARK = 0.06; // streng: Nachtfotos (Sternenhimmel, Feuerwerk) sollen nicht als „zu dunkel“ gelten
export const BRIGHT = 0.92;
/** Höchstabstand der Fingerabdrücke (von 64 Bit) für „sehr ähnlich“ – deutlich strenger als bei Serien. */
export const SIMILAR_DIST = 5;
export const BIG_VIDEO = 500 * 1024 * 1024;

const SCREEN_NAME = /(screenshot|screen[ _-]?shot|bildschirmfoto|bildschirmaufnahme|capture d[’'`]?\s?[ée]cran|captura de pantalla|captura|schermata|istantanea|screencap|^scr[_-]|^screen[_-])/i;
const SCREEN_DIR = /(^|[\\/])(screenshots?|bildschirmfotos|captures d[’']?écran|capturas de pantalla|istantanee)([\\/]|$)/i;

export function isScreenshot(it: Pick<CleanInput, 'name' | 'dir' | 'ext' | 'kind' | 't'>) {
  if (it.kind !== 'image') return false;
  if (SCREEN_NAME.test(it.name)) return true;
  // PNG ohne Aufnahmedaten in einem Ordner „Screenshots“
  return SCREEN_DIR.test(it.dir) && it.t === undefined;
}

function median(xs: number[]) {
  if (!xs.length) return 0;
  const s = xs.slice().sort((a, b) => a - b);
  const m = s.length >> 1;
  return s.length % 2 ? s[m] : (s[m - 1] + s[m]) / 2;
}

export function isBlurry(sharp: number, typical: number) {
  if (sharp < BLUR_ABS) return true;
  // Deutlich unschärfer als die übrigen Fotos der Sammlung
  return typical > 0 && sharp < typical * 0.3 && sharp < 25;
}

/**
 * Gruppen sehr ähnlicher Fotos.
 * Schnell auch bei vielen Fotos: Der 64-Bit-Fingerabdruck wird in 6 Abschnitte (je ≤ 11 Bit) geteilt. Unterscheiden
 * sich zwei Fotos in höchstens 5 Bits, ist mindestens ein Abschnitt gleich – verglichen wird nur innerhalb gleicher Abschnitte.
 */
export function similarGroups(items: { id: number; hash: Hash }[], maxDist = SIMILAR_DIST): number[][] {
  const n = items.length;
  const parent = Int32Array.from({ length: n }, (_, i) => i);
  const find = (i: number): number => {
    while (parent[i] !== i) {
      parent[i] = parent[parent[i]];
      i = parent[i];
    }
    return i;
  };
  const BANDS = Math.max(maxDist + 1, 6);
  const width = Math.ceil(64 / BANDS);
  const band = (h: Hash, b: number) => {
    let v = 0;
    for (let k = b * width; k < Math.min(64, (b + 1) * width); k++) {
      const bit = k < 32 ? (h[0] >>> k) & 1 : (h[1] >>> (k - 32)) & 1;
      v = (v << 1) | bit;
    }
    return v;
  };
  for (let b = 0; b < BANDS; b++) {
    const buckets = new Map<number, number[]>();
    for (let i = 0; i < n; i++) {
      const k = band(items[i].hash, b);
      const l = buckets.get(k);
      if (l) l.push(i);
      else buckets.set(k, [i]);
    }
    for (const l of buckets.values()) {
      // Sehr volle Fächer (z. B. einfarbige Bilder) begrenzen, damit es schnell bleibt
      if (l.length < 2 || l.length > 3000) continue;
      for (let x = 0; x < l.length; x++) {
        for (let y = x + 1; y < l.length; y++) {
          const i = l[x];
          const j = l[y];
          if (hamming(items[i].hash, items[j].hash) <= maxDist) {
            const a = find(i);
            const c = find(j);
            if (a !== c) parent[a] = c;
          }
        }
      }
    }
  }
  const groups = new Map<number, number[]>();
  for (let i = 0; i < n; i++) {
    const r = find(i);
    const g = groups.get(r);
    if (g) g.push(items[i].id);
    else groups.set(r, [items[i].id]);
  }
  return [...groups.values()].filter((g) => g.length >= 2).map((g) => g.sort((a, b) => a - b)).sort((a, b) => b.length - a.length || a[0] - b[0]);
}

/** Alle Kategorien auf einmal. Fotos ohne Analyse zählen nur für Bildschirmfotos und große Videos. */
export function classify(items: CleanInput[]): CleanResult {
  const cats: Record<CleanCat, number[]> = { blurry: [], dark: [], bright: [], screenshots: [], similar: [], big: [] };
  const analyzed = items.filter((it) => it.kind === 'image' && it.sharp !== undefined);
  const typical = analyzed.length >= BLUR_MIN_SAMPLE ? median(analyzed.map((it) => it.sharp!)) : 0;
  for (const it of items) {
    if (it.kind === 'video') {
      if (it.size >= BIG_VIDEO) cats.big.push(it.id);
      continue;
    }
    const shot = isScreenshot(it);
    if (shot) cats.screenshots.push(it.id);
    // Bildschirmfotos sind oft einfarbig/flächig – dort sagen Schärfe und Helligkeit nichts aus
    if (shot) continue;
    if (it.bright !== undefined && it.bright < DARK) cats.dark.push(it.id);
    else if (it.bright !== undefined && it.bright > BRIGHT) cats.bright.push(it.id);
    else if (it.sharp !== undefined && isBlurry(it.sharp, typical)) cats.blurry.push(it.id);
  }
  const groups = similarGroups(analyzed.filter((it) => it.hash && !isScreenshot(it)).map((it) => ({ id: it.id, hash: it.hash! })));
  // „Ähnlich“ zählt alle Fotos außer dem ersten jeder Gruppe (das bliebe ja)
  for (const g of groups) cats.similar.push(...g.slice(1));
  return { cats, groups };
}
