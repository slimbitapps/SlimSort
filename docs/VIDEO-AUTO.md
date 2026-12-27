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
Stimme: **Kokoro** (Apache-2.0), Sprecher **`am_puck`** (Stimme 2, vom Nutzer gewählt), Tempo 1.0. Aktuelle Liste: `scripts/video/auto/month4.py`. Läuft offline.

## Musik: NCS (aktuell)
Kevin MacLeod klang dem Nutzer zu sehr nach „Gedudel“. Jetzt **NCS (NoCopyrightSounds)**: echte EDM-/Electro-Songs, Liebling „Warriyo – Mortals“
(jedes 5. Video), dazu 14 weitere im Wechsel (`month4.py` → `NCS`). Dateien: `WORK/music/ncs-<key>.mp3` von `audio.ncs.io` (Link steht auf
`https://ncs.io/<Name>`). Erlaubt auch in eigenen Werbe-Posts der Firma, **nicht** als bezahlte Anzeige. Namensnennung (Song, „Music provided by
NoCopyrightSounds“, Link) hängt `month4.py` automatisch an. Nur Musik tauschen: `make.py … --reuse`.

## Musik früher: Kevin MacLeod (CC BY 4.0)
Seit Video-Monat 2 laufen echte, eingängige Songs unter den Videos (vom Nutzer gewählt). Chart-Songs gehen nicht (Urheberrecht → Videos gesperrt).
Songs liegen in `WORK/music/<Titel>.mp3` (Download: `https://incompetech.com/music/royalty-free/mp3-royaltyfree/<Titel>.mp3`,
Host `incompetech.com` ist in der Umgebung freigegeben). `"music": "<Titel>"` im Video → `finish.sh` nimmt den Song,
überspringt ein ruhiges Intro (`musicstart.py`), blendet aus, Lautstärke 0,16 mit Ducking unter der Stimme.
**Pflicht:** Namensnennung – `month4.py` hängt sie automatisch an YouTube-Beschreibung und TikTok-Text an.

## Stil „doodle“ (ausprobiert, vom Nutzer abgelehnt – „vorher war's besser“; Standard bleibt das dunkle Design) (Standard seit Video-Monat 2)
Der Nutzer fand den dunklen Stil mit Emojis und Glas-Karten „zu sehr nach KI“. Darum: **handgezeichnet** –
Papier, Striche zeichnen sich selbst (rough.js, MIT), leichtes Zittern wie im Trickfilm (3 Varianten je Form, 7,5×/s),
Handschrift (Kalam, Permanent Marker – OFL), die Kamera fährt von Tafel zu Tafel. Dateien: `scripts/video/doodle/`.
Ein Video mit `"style": "doodle"` hat je Szene `items` (frei platzierte Elemente auf 1080×1920, Untertitel ab y 1650):

| o | wichtige Felder |
|---|---|
| `title` / `text` | `t` (HTML, `<b>` rot, `<i>` blau), `x`, `y`, `size`, `color`, `w` |
| Zeichnungen | `monitor laptop phone key folder photo ssd ram cpu router wall house cloud globe clock battery gamepad person magnifier check cross star heart bolt trash camera bars desk shelf satellite sun moon browser qr fingerprint plane drop ice water lock chip speaker wave ruler pin tower snow thermo rect circle line` |
| `arrow` | `from`, `to`, `bend`, `color` |
| `mark` | Textmarker-Streifen `x y w h` |
| `count` | Zahl zählt hoch: `to`, `suffix`, `size` |
| `waves` | Wellen laufen nach außen (`r` = Richtung) |
| `img` | App-Bild mit gezeichnetem Rahmen: `src`, `w`, `h` |

Allgemein: `x y s r` (Ort, Größe, Drehung), `at` (Start: Bruchteil der Szene oder Sekunden), `move: [[f, x, y, s, r], …]`,
`bob`, `sway`, `spin`, `pulse`, `shake`, `blur`, `out`. Beispiele: `scripts/video/auto/month3.py`.

## Ein Video beschreiben (alter Stil, `month2.py`)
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
dann je Video **zwei** Metricool-Posts (YouTube Short + TikTok) um 18:30 Uhr am `date` des Videos.
**Kein Instagram** mehr (Nutzer spart sein monatliches Upload-Kontingent dort für wichtige Posts).

## Regeln für gute Texte
- Hook im ersten Satz, ein Gedanke pro Video, 25–35 s, Englisch, kurze Sätze.
- Zahlen ausschreiben, wenn die Stimme sie sonst falsch liest („one hundred forty one“), Abkürzungen buchstabieren („F P S“).
- Nur Fakten, die sicher stimmen; Windows-Fenster nur neutral nachgebaut (kein echtes Windows-Design).
- Nur eigene Bilder (gemalte Fotos, eigene App-Bildschirmfotos) – nie Fotos von Nutzern.
