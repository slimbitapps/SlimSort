# Automatische Videos (eigene Stimme, ohne Clipchamp)

Seit Video-Monat 2 entstehen Shorts komplett automatisch: Text + Szenen als Beschreibung → Computerstimme →
Animation → Untertitel → Titelbilder → Musik → fertige MP4. Kein Einsprechen, kein Schneiden.

## Einmal einrichten (neue Cloud-Sitzung)
```bash
pip install kokoro-onnx soundfile
mkdir -p ~/.cache/kokoro && cd ~/.cache/kokoro
curl -LO https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx
curl -LO https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin
# Bilder der Apps: Repos SlimManager, SlimKit, SlimClick neben fotosortierter klonen, dann
python3 scripts/video/auto/assets.py WORK ..
```
Stimme: **Kokoro** (Apache-2.0), Sprecher `am_michael`, Tempo 1.05 – vom Nutzer ausgewählt. Läuft offline.

## Ein Video beschreiben
Eine Liste (z. B. `scripts/video/auto/month2.py` → `month2.json`). Je Video:
```json
{ "id": "s25", "file": "SlimBit-Short25-…", "date": "2026-12-28", "music": "pop", "seed": 25,
  "cover": { "t": 2.0, "title": "Text mit <span class=\"g\">Verlauf</span>", "sub": "…" },
  "scenes": [ { "type": "title", "emoji": "🧹", "text": "…", "say": "Was die Stimme sagt." }, … ],
  "upload": { "youtube": {…}, "tiktok": {…, "ownBrand": true}, "instagram": {…} } }
```
**Eine Szene = ein Satz/Absatz der Stimme.** Die Szene dauert genau so lange, wie die Stimme spricht.

| type | Felder | zeigt |
|---|---|---|
| `title` | `emoji`, `text`, `sub`, `hint` | großes Emoji, Text Wort für Wort |
| `keys` | `head`, `keys` oder `combos`, `result`, `emoji` | Tasten groß, werden gedrückt |
| `list` | `head`, `items: [[emoji, text, wert?]]` | Zeilen erscheinen nacheinander |
| `steps` | `head`, `steps: [text]` | nummerierte Schritte |
| `settings` | `head`, `title`, `rows: [[name, wert]]`, `hi`, `toggle`, `set` | neutrales Einstellungsfenster, Maus klickt Zeile `hi` |
| `bars` | `head`, `bars: [[name, wert, farbe?, einheit]]`, `max` | Balken wachsen |
| `number` | `head`, `value`, `prefix`, `suffix`, `sub` | Zahl zählt hoch |
| `vs` | `head`, `left`/`right: {big, t}` | zwei Karten (schlecht/gut) |
| `image` | `head`, `src`, `frame: laptop/phone/shot`, `w`, `h`, `top` | App-Bild (Namen aus `assets.py`) |
| `photos` | `head`, `imgs`, `marks: {index: "Schild"}`, `remove` | Fotoraster, markierte fliegen raus |
| `cta` | `product`, `app` | Abschluss Werbung (App + „Link in profile“) |
| `follow` | `topic` | Abschluss „Follow for …“ |

## Bauen
```bash
python3 scripts/video/auto/make.py scripts/video/auto/month2.json WORK WORK/out --stills   # erst Standbilder prüfen
python3 scripts/video/auto/make.py scripts/video/auto/month2.json WORK WORK/out            # alle Videos (≈ 3 min je Video)
python3 scripts/video/auto/make.py … --only s25,s26                                        # nur einzelne
```
Ergebnis je Video: `<file>.mp4`, `<file>-YouTube.jpg`, `<file>-TikTok-Instagram.jpg`, `<file>.json` (Upload-Texte).

## Veröffentlichen
Wie in `docs/VIDEO-PIPELINE.md`: Videos + TikTok/Instagram-Cover auf den Zweig `social-media` (Ordner je Runde) pushen,
dann je Video drei Metricool-Posts (YouTube Short, Instagram Reel, TikTok) um 18:30 Uhr am `date` des Videos.

## Regeln für gute Texte
- Hook im ersten Satz, ein Gedanke pro Video, 25–35 s, Englisch, kurze Sätze.
- Zahlen ausschreiben, wenn die Stimme sie sonst falsch liest („one hundred forty one“), Abkürzungen buchstabieren („F P S“).
- Nur Fakten, die sicher stimmen; Windows-Fenster nur neutral nachgebaut (kein echtes Windows-Design).
- Nur eigene Bilder (gemalte Fotos, eigene App-Bildschirmfotos) – nie Fotos von Nutzern.
