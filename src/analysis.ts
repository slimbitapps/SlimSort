/**
 * Verteilt Bildanalysen auf Hintergrund-Threads.
 * Fotos in der Nähe des aktuellen Bildes werden zuerst analysiert.
 */
import type { Hash } from './series';
// Direkt eingebunden (funktioniert auch, wenn die App aus lokalen Dateien läuft)
import AnalysisWorker from './analysis.worker.ts?worker&inline';

export interface AnalysisResult {
  hash: Hash;
  sharp: number;
  expo: number;
  /** mittlere Helligkeit 0..1 (v2.1 Aufräumen) */
  bright: number;
}

type Job = { id: number; url: string; fallback?: string };

const POOL = Math.max(1, Math.min(2, (navigator.hardwareConcurrency || 4) - 2));
let workers: Worker[] = [];
const busy = new Set<Worker>();
/** welcher Auftrag gerade in welchem Thread läuft (um ihn bei einem Absturz abzuschließen) */
const running = new Map<Worker, { id: number; gen: number }>();
const queue = new Map<number, Job>();
let priority: (id: number) => number = () => 0;
let onResult: (id: number, r: AnalysisResult | null) => void = () => {};
let generation = 0;

function ensureWorkers() {
  if (workers.length) return;
  for (let i = 0; i < POOL; i++) {
    const w = new AnalysisWorker();
    w.onmessage = (e) => {
      const { id, ok, hash, sharp, expo, bright, gen } = e.data;
      busy.delete(w);
      running.delete(w);
      if (gen === generation) onResult(id, ok ? { hash, sharp, expo, bright } : null);
      pump();
    };
    // Absturz im Thread (z. B. kaputtes Bild): Auftrag als „fertig ohne Ergebnis“ melden,
    // sonst bliebe das Foto für immer „in Arbeit“ (Aufräumen hinge bei 99 %).
    w.onerror = (ev) => {
      ev.preventDefault?.();
      const job = running.get(w);
      busy.delete(w);
      running.delete(w);
      if (job && job.gen === generation) onResult(job.id, null);
      pump();
    };
    workers.push(w);
  }
}

function pump() {
  for (const w of workers) {
    if (busy.has(w) || !queue.size) continue;
    // Auftrag mit der höchsten Priorität (kleinster Wert) wählen
    let best: Job | null = null;
    let bestP = Infinity;
    for (const job of queue.values()) {
      const p = priority(job.id);
      if (p < bestP) {
        bestP = p;
        best = job;
      }
    }
    if (!best) return;
    queue.delete(best.id);
    busy.add(w);
    running.set(w, { id: best.id, gen: generation });
    w.postMessage({ id: best.id, url: best.url, fallback: best.fallback, gen: generation });
  }
}

export function configureAnalysis(o: { priority: (id: number) => number; onResult: (id: number, r: AnalysisResult | null) => void }) {
  priority = o.priority;
  onResult = o.onResult;
}

export function requestAnalysis(jobs: Job[]) {
  ensureWorkers();
  for (const j of jobs) if (!queue.has(j.id)) queue.set(j.id, j);
  pump();
}

export function resetAnalysis() {
  generation++;
  queue.clear();
}
