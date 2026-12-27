export type Kind = 'image' | 'video';

export interface Item {
  id: number;
  path: string;
  dir: string;
  name: string;
  ext: string;
  kind: Kind;
  size: number;
  mtime: number;
  sidecars: string[];
  live: string | null;
  liveSize: number;
  /** Aufnahmezeit aus EXIF (ms), falls vorhanden */
  t?: number;
  /** Bildanalyse (für Serien): Fingerabdruck, Schärfe, Belichtung */
  hash?: [number, number];
  sharp?: number;
  expo?: number;
  /** v2.1: mittlere Helligkeit 0..1 */
  bright?: number;
  analyzed?: boolean;
}

export interface Target {
  id: string;
  name: string;
  path: string;
  key: string; // z. B. "1", "A", "F5" – leer = keine Taste
  color: string;
  groupId?: string | null;
  /** v2: Unterordner nach Aufnahmedatum anlegen */
  subfolders?: DateFolders;
}

export type DateFolders = 'none' | 'year' | 'month' | 'day';
export type RenameMode = 'keep' | 'date' | 'dateName';
export type Accent = 'blue' | 'violet' | 'pink' | 'orange' | 'green' | 'teal';
export type ViewerBg = 'black' | 'dark' | 'gray' | 'theme';

/** Frei belegbare Tasten für die Grundaktionen (KeyboardEvent.key) */
export interface ActionKeys {
  skip: string;
  trash: string;
  other: string;
}

export interface Group {
  id: string;
  name: string;
  collapsed: boolean;
}

export interface Profile {
  id: string;
  name: string;
  targets: Target[];
  groups: Group[];
}

export interface QuickStart {
  id: string;
  name: string;
  source: string;
  profileId: string;
  trashDir: string | null; // null = Standard "_Gelöscht" im Quellordner
  startView: 'grid' | 'single';
  recursive: boolean;
  fullscreen: boolean;
  lastUsed?: number;
  pinned?: boolean;
  /** mehrere Quellordner (neuere Versionen); "source" ist der erste */
  sources?: string[];
  /** v2: wo man aufgehört hat (Pfad des aktuellen Fotos) und übersprungene Fotos */
  resume?: { current: string | null; skipped: string[]; t: number };
}

export type Lang = 'de' | 'en' | 'fr' | 'es' | 'it';
export type Theme = 'dark' | 'light' | 'system';
export type SortBy = 'name' | 'date' | 'size' | 'type';
export type Filter = 'all' | 'images' | 'videos' | 'skipped' | 'duplicates';

export interface Prefs {
  lang: Lang;
  theme: Theme;
  mode: 'simple' | 'expert';
  transferMode: 'move' | 'copy';
  liveVideo: 'move' | 'trash' | 'keep';
  liveAutoplay: boolean;
  /** Videos: automatisch mit Ton, automatisch lautlos oder erst auf Play */
  videoPlay?: 'auto' | 'muted' | 'click';
  recursive: boolean;
  showEta: boolean;
  suggest: boolean;
  suggestWindowSec: number;
  trashMode: 'source' | 'custom';
  customTrash: string;
  thumbSize: number;
  sortBy: SortBy;
  sortDir: 'asc' | 'desc';
  filter: Filter;
  activeProfileId: string;
  zenFlash: boolean;
  showFilmstrip: boolean;
  /** Serien erkennen und vergleichen */
  seriesEnabled: boolean;
  seriesGapSec: number;
  seriesStrict: 'loose' | 'normal' | 'strict';
  autoCompare: boolean;
  preselectBest: boolean;
  /** Info-Anzeige (Kamera, Belichtung …) in der Einzelansicht */
  showInfo: boolean;
  /** Gesichter mit Namen im Foto zeigen (wenn Gesichtserkennung an) */
  showFaces: boolean;
  /** v2.1: Sekunden pro Foto in der Diashow */
  slideSec: number;
  /** v2: Dateinamen beim Einsortieren */
  renameMode: RenameMode;
  /** v2: Aussehen */
  accent: Accent;
  viewerBg: ViewerBg;
  uiScale: number;
  /** v2: eigene Tasten für Überspringen/Löschen/Anderer Ordner */
  keys: ActionKeys;
  /** v2: Löschordner beim Leeren in den Papierkorb des Systems (wiederherstellbar) */
  emptyToSystemTrash: boolean;
  /** v2: an der letzten Stelle weitermachen (gleicher Ordner) */
  resume: boolean;
  /** v2: einmal am Tag nach neuer Version schauen (nur GitHub) */
  updateCheck: boolean;
  /** KI: komplett an/aus (aus = beim Start passiert nichts) */
  aiEnabled: boolean;
  /** KI: Stufe – Sparsam (klein), Ausgewogen (genauer + Chat), Maximal (für starke Computer); '' = noch nicht gewählt */
  aiTier: AiTier | '';
  /** KI: Rechenleistung – schonend (1 Kern), normal, schnell */
  aiPerf: 'low' | 'normal' | 'high';
  /** KI: Zielordner vorschlagen */
  aiSuggest: boolean;
  /** KI: aus vorhandenen Fotos in den Zielordnern lernen */
  aiLearnFolders: boolean;
  /** KI: sichere Fotos ohne Nachfrage einsortieren */
  aiAutopilot: boolean;
  /** KI: ab dieser Sicherheit (0–1) gilt ein Vorschlag als sicher */
  aiAutoConf: number;
  /** KI-Rechte: was die KI im Chat selbst tun darf */
  aiAllowMove: boolean;
  aiAllowDelete: boolean;
  aiAllowSettings: boolean;
  aiAllowFolders: boolean;
  /** KI führt ohne Nachfrage aus (z. B. Löschen) */
  aiNoConfirm: boolean;
  /** KI erkennt Gesichter (eigener Schalter, Datenschutz) */
  aiFaces: boolean;
  /** Freigegebene Ordner: die KI lernt aus allen Fotos darin und sortiert auch in ihre Unterordner */
  aiLibrary: string[];
  /** Wo die KI Ordner anlegen und hinverschieben darf: nur Zielordner, freigegebene Ordner oder überall */
  aiFsScope: 'off' | 'shared' | 'all';
  /** Bei der Fotosuche einen Satz vom Sprachmodell dazu schreiben */
  aiSearchText: boolean;
}

/** Etwas, das sich die KI auf Wunsch merkt */
export interface AiMemory {
  id: string;
  /** concept: "Fotos mit Autos → Ordner"; people: Personen/Gruppe → Ordner; faces: alte Gruppenform; note: freie Notiz */
  kind: 'concept' | 'people' | 'thing' | 'faces' | 'note';
  /** so wie der Nutzer es gesagt hat */
  text: string;
  /** concept: wonach gesucht wird (z. B. "Autos") */
  concept?: string;
  /** concept: Suchtext für das Bildmodell (z. B. "ein Foto von Autos") */
  query?: string;
  /** Zielordner (Pfad) */
  targetPath?: string;
  /** faces: Name der Gruppe ("Familie") und die Gesichter (je 128 Zahlen) */
  label?: string;
  faces?: number[][];
  /** people: diese Personen (ids) oder alle einer Gruppe ("Familie") */
  personIds?: string[];
  group?: string;
  /** thing: diese gemerkten Dinge */
  thingIds?: string[];
  created: number;
}

/** Eine Person, deren Gesicht die KI kennt */
export interface Person {
  id: string;
  /** "Anna Weiß", "Lukas", "Ich" */
  name: string;
  /** Rolle ("Mutter", "Bruder") – findet die Person auch über "Mama", "meine Mutter" */
  role?: string;
  /** das bin ich (für "ich", "mir", "mich") */
  me?: boolean;
  /** Gruppen ("Familie", "Freunde") */
  groups?: string[];
  /** Gesichts-Beispiele (je 128 Zahlen); mehr Beispiele = sicherer */
  embs: number[][];
  /** Gesichter, die ausdrücklich NICHT diese Person sind (Korrekturen) */
  not?: number[][];
  /** kleines Bild des Gesichts (data:-Adresse) */
  crop?: string;
  created: number;
  updated: number;
}

/** Ein Ding, das sich die KI merkt (Auto, Haus, Haustier …) – gelernt aus Beispielen */
export interface Thing {
  id: string;
  name: string;
  /** Beispiele: Foto und ggf. markierter Bereich (zum Neuberechnen bei anderer KI-Stufe) */
  examples: { path: string; box?: [number, number, number, number] }[];
  /** Fingerabdrücke der Beispiele je KI-Stufe */
  embs: Record<string, number[][]>;
  /** Gegenbeispiele ("das ist nicht mein Auto") je KI-Stufe */
  not?: Record<string, number[][]>;
  /** von der KI erkannte Art ("Traktor", "Auto") – automatische Überschrift */
  category?: string;
  crop?: string;
  created: number;
  updated: number;
}

/** Gesichter auf einem Foto; Kasten relativ zur Bildgröße (x, y, Breite, Höhe) */
export interface PhotoFaces {
  id: number;
  faces: { box: [number, number, number, number]; person: number | null; p: number; emb?: number[] }[];
}

export interface FaceCluster {
  members: { id: number; face: number; box: [number, number, number, number] }[];
  samples: number[][];
}

export interface SettingsData {
  version: 1;
  prefs: Prefs;
  profiles: Profile[];
  quickStarts: QuickStart[];
  recentSources: string[];
  onboarded?: boolean;
  tutorialDone?: boolean;
  /** zuletzt gezeigte „Tipps & Neues“ */
  newsSeen?: string;
  /** v2: wann zuletzt nach einer neuen Version geschaut wurde */
  lastUpdateCheck?: number;
  /** KI: was sie sich merken soll */
  aiMemory?: AiMemory[];
  /** KI: Personen, deren Gesichter sie kennt */
  people?: Person[];
  /** KI: gemerkte Dinge */
  things?: Thing[];
}

export interface OpResult {
  id: number;
  ok: boolean;
  error?: string;
  detail?: string;
  to?: string;
  path?: string;
  live?: string | null;
}

export interface OpDoneEvent {
  opId: number;
  kind: 'transfer' | 'undo';
  results: OpResult[];
  destDir?: string;
  missing?: boolean;
}

export interface ProgressEvent {
  opId: number;
  name: string;
  fileDone: number;
  fileTotal: number;
  bytesDone: number;
  pending: number;
  pendingBytes: number;
}

export interface AppInfo {
  version: string;
  platform: string;
  arch: string;
  userData: string;
  journal: string;
}

/** Details zum Foto für die Info-Anzeige (nur, was vorhanden ist) */
export interface PhotoInfo {
  width?: number | null;
  height?: number | null;
  taken?: number | null;
  camera?: string | null;
  lens?: string | null;
  focal?: string | null;
  aperture?: string | null;
  exposure?: string | null;
  iso?: string | null;
  flash?: boolean | null;
  lat?: number | null;
  lon?: number | null;
}

export interface FileDropEvent {
  type: 'enter' | 'leave' | 'drop';
  paths: string[];
}

export interface Api {
  getSettings(): Promise<Partial<SettingsData>>;
  setSettings(d: SettingsData): Promise<boolean>;
  appInfo(): Promise<AppInfo>;
  pickFolder(o?: { title?: string; defaultPath?: string }): Promise<string | null>;
  confirm(o: { message: string; detail?: string; buttons: string[]; type?: string }): Promise<number>;
  checkDir(dir: string): Promise<{ ok: boolean; code?: string }>;
  countMedia(o: { dirs: string[]; recursive: boolean }): Promise<{ images: number; videos: number; total: number; sample: string[]; perDir: number[] }>;
  createFolder(o: { parent: string; name: string }): Promise<string>;
  parentDir(p: string): Promise<string>;
  setTheme(theme: Theme): Promise<boolean>;
  log(msg: string): Promise<void>;
  mkdir(dir: string): Promise<boolean>;
  openSession(o: { sourceDirs: string[]; recursive: boolean; trashDir?: string | null }): Promise<{ items: Item[]; trashDir: string }>;
  transfer(o: {
    opId: number;
    itemIds: number[];
    destDir?: string;
    action: 'move' | 'copy' | 'trash';
    liveVideo: Prefs['liveVideo'];
    /** Unterordner je Eintrag, z. B. "2025/08" */
    subdirs?: Record<number, string>;
    /** neuer Dateiname (ohne Endung) je Eintrag */
    names?: Record<number, string>;
  }): Promise<boolean>;
  /** Aufnahmezeiten lesen – erst aufrufen, wenn die Sitzung in der Oberfläche steht */
  exifStart(): Promise<void>;
  undo(opId: number): Promise<boolean>;
  undoItems(opId: number, ids: number[]): Promise<boolean>;
  removeEmptyDir(path: string): Promise<boolean>;
  scanFolders(roots: string[]): Promise<{ path: string; rel: string; count: number }[]>;
  thumbStore(path: string, size: number, data: number[]): Promise<boolean>;
  pending(): Promise<number>;
  trashInfo(dir?: string): Promise<{ dir: string; dirs?: string[]; count: number; bytes: number }>;
  emptyTrash(systemTrash?: boolean): Promise<{ removed: number; pruned: number[]; kept: number }>;
  setWatchedDirs(dirs: string[]): Promise<Record<string, boolean>>;
  checkReach(): Promise<Record<string, boolean>>;
  findLost(o: { missing: string[]; hints: string[] }): Promise<Record<string, string[]>>;
  setFullscreen(on: boolean): Promise<boolean>;
  isFullscreen(): Promise<boolean>;
  showItem(p: string): Promise<void>;
  openPath(p: string): Promise<string>;
  openExternal(url: string): Promise<void>;
  clearCache(): Promise<void>;
  photoInfo(path: string): Promise<PhotoInfo>;
  storeGet(name: 'chats'): Promise<any>;
  storeSet(name: 'chats', data: unknown): Promise<void>;
  ai: {
    status(): Promise<AiStatus>;
    config(enabled: boolean, perf: string, tier: string, faces: boolean): Promise<void>;
    rules(texts: string[], ids: number[], min?: number): Promise<{ id: number; rule: number; p: number }[]>;
    faceMatches(groups: number[][][], ids: number[], min?: number): Promise<{ id: number; rule: number; p: number }[]>;
    faceEmbs(ids: number[]): Promise<number[][]>;
    faceCount(id: number): Promise<number | null>;
    peopleOn(ids: number[], people: number[][][], min?: number, emb?: boolean): Promise<PhotoFaces[]>;
    faceClusters(ids: number[], people: number[][][], minSize?: number): Promise<FaceCluster[]>;
    faceCrop(path: string, box: [number, number, number, number], size?: number): Promise<string | null>;
    embedRegion(path: string, box: [number, number, number, number] | null): Promise<number[]>;
    thingScores(ids: number[], things: { pos: number[][]; neg: number[][] }[]): Promise<{ id: number; s: number[] }[]>;
    exportFile(data: unknown, name: string): Promise<string | null>;
    importFile(): Promise<any | null>;
    importLearned(data: unknown, remap: Record<string, string>): Promise<number>;
    chat(id: number, req: LlmRequest): Promise<{ text: string; tokens: number; ms: number; cancelled?: boolean }>;
    chatCancel(id: number): Promise<void>;
    chatWarm(): Promise<boolean>;
    tags(id: number): Promise<[string, number][]>;
    download(): Promise<void>;
    cancelDownload(): Promise<void>;
    remove(): Promise<void>;
    index(items: { id: number; path: string }[]): Promise<void>;
    prioritize(ids: number[]): Promise<void>;
    learn(ids: number[], target: string | null): Promise<void>;
    learnFolders(targets: { target: string; dir: string; all?: boolean; again?: boolean }[]): Promise<void>;
    forget(): Promise<void>;
    renameTarget(from: string, to: string | null): Promise<void>;
    search(text: string, among?: number[] | null, limit?: number): Promise<AiHit[]>;
    similar(id: number, among?: number[] | null, limit?: number): Promise<AiHit[]>;
    suggest(ids: number[], targets: string[]): Promise<AiSuggestion[]>;
  };
  fileHashes(paths: string[]): Promise<Record<string, string>>;
  openWithDefault(p: string): Promise<void>;
  showWindow(): Promise<void>;
  pathForFile(f: File): string;
  platform: string;
  on(channel: string, cb: (payload: any) => void): () => void;
  onFileDrop(cb: (e: FileDropEvent) => void): () => void;
  win: {
    minimize(): Promise<void>;
    toggleMaximize(): Promise<void>;
    close(): Promise<void>;
    isMaximized(): Promise<boolean>;
    onResized(cb: () => void): () => void;
  };
}

declare global {
  interface Window {
    api: Api;
  }
}

export type AiTier = 'eco' | 'balanced' | 'max';

export interface AiHardware {
  ramGb: number;
  cores: number;
  chatOk: boolean;
  appleGpu: boolean;
  recommended: AiTier;
}

export interface AiStatus {
  enabled: boolean;
  tier: AiTier;
  installed: boolean;
  /** Bildmodell da */
  vision: boolean;
  /** Sprachmodell + Helfer da */
  chat: boolean;
  chatRunning: boolean;
  faces: boolean;
  facesReady: boolean;
  /** Gefundene Gesichter insgesamt */
  faceTotal: number;
  /** Fotos, deren Gesichter noch gesucht werden */
  facesPending: number;
  /** Fotos aus Ordnern, die noch gelernt werden */
  learning: number;
  /** letzter Fehler der Gesichtserkennung */
  faceError: string | null;
  /** Helfer-Programm ist veraltet und wird neu geladen */
  helperOld: boolean;
  hw: AiHardware;
  downloading: boolean;
  received: number;
  size: number;
  indexed: number;
  total: number;
  examples: number;
  threads: number;
  error: string | null;
}

export interface LlmRequest {
  prompt: string;
  max?: number;
  temp?: number;
  grammar?: string | null;
  stop?: string[];
}

export interface AiHit {
  id: number;
  score: number;
}

export interface AiSuggestion {
  id: number;
  /** Zielordner (Pfad) oder "trash" */
  target: string;
  conf: number;
}
