"""Automatische Shorts von A bis Z: Szenen-Beschreibung (JSON) → Stimme → Animation → Titelbilder → Musik → fertiges Video.

  python3 scripts/video/auto/make.py LISTE.json WORK AUSGABE [--only s25,s26] [--preview] [--stills]

LISTE.json: Liste von Videos (Format siehe docs/VIDEO-AUTO.md). Je Video entstehen in AUSGABE:
  <file>.mp4, <file>-YouTube.jpg, <file>-TikTok-Instagram.jpg, <file>.json (Upload-Texte)
Vorher einmal: python3 scripts/video/auto/assets.py WORK
"""
import json, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
VID = os.path.dirname(HERE)
LIST, WORK, OUT = (os.path.abspath(x) for x in sys.argv[1:4])
args = sys.argv[4:]
only = args[args.index('--only') + 1].split(',') if '--only' in args else None
PREVIEW = '--preview' in args
STILLS = '--stills' in args
REUSE = '--reuse' in args  # vorhandenes master.mp4 + Titelbild behalten, nur Musik/Fertigstellung neu
os.makedirs(OUT, exist_ok=True)


def run(*cmd, **kw):
    print('  $', ' '.join(str(c) for c in cmd)[:160])
    subprocess.run([str(c) for c in cmd], check=True, **kw)


for v in json.load(open(LIST, encoding='utf-8')):
    if only and v['id'] not in only:
        continue
    print(f"== {v['id']} {v['file']}")
    d = os.path.join(WORK, 'auto', v['id'])
    os.makedirs(d, exist_ok=True)
    spec = os.path.join(d, 'spec.json')
    json.dump(v, open(spec, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    text = os.path.join(d, 'text.txt')
    open(text, 'w', encoding='utf-8').write('\n\n'.join(sc['say'].strip() for sc in v['scenes']) + '\n')
    voice = os.path.join(d, 'voice')
    master = os.path.join(d, 'master.mp4')
    reuse = REUSE and os.path.exists(master) and os.path.exists(os.path.join(OUT, v['file'] + '-YouTube.jpg'))
    if not reuse: run(sys.executable, os.path.join(HERE, 'tts.py'), text, voice, v.get('voice', 'am_michael'), v.get('speed', 1.05))
    durs = open(os.path.join(voice, 'durations.txt')).read().strip()
    page = os.path.join(VID, 'doodle', 'doodle.html') if v.get('style') == 'doodle' else os.path.join(VID, 'shorts', 'auto.html')
    render = ['node', os.path.join(VID, 'intro', 'render.cjs'), WORK, '--page', page, '--w', 1080, '--h', 1920,
              '--durations', durs, '--spec', spec, '--text', text, '--voicedir', voice, '--cap-lead', 0.1, '--cap-tail', 0.42]
    total = sum(float(x) for x in durs.split(','))
    if STILLS:
        ts = []
        acc = 0
        for x in durs.split(','):
            ts.append(round(acc + float(x) * 0.7, 2))
            acc += float(x)
        run(*render, '--stills', ','.join(map(str, ts)), '--out', os.path.join(d, 'stills', 'x.mp4'))
        continue
    if not reuse: run(*render, '--voice', os.path.join(voice, 'voice.wav'), '--out', master, *(['--preview'] if PREVIEW else []))
    # Titelbild: Standbild aus der Szene cover.t (Sekunden) – ohne Untertitel-Bereich
    cv = v.get('cover', {})
    t = cv.get('t', min(2.5, total * 0.3))
    if not reuse: run(*render, '--stills', t, '--out', os.path.join(d, 'cover', 'x.mp4'))
    still = os.path.join(d, 'cover', f'still-{round(t * 10):05d}.jpg')
    cj = os.path.join(d, 'covers.json')
    json.dump([{'name': v['file'], 'image': still, 'crop': cv.get('crop', [40, 300, 1000, 1000]), 'title': cv['title'], 'sub': cv.get('sub', '')}], open(cj, 'w'), ensure_ascii=False)
    if not reuse: run('node', os.path.join(VID, 'shorts', 'covers.cjs'), cj, OUT)
    final = os.path.join(OUT, v['file'] + '.mp4')
    # Musik: echter Song aus WORK/music/<name>.mp3 (z. B. Kevin MacLeod), sonst eigener Stil aus music.py
    mus = v.get('music', 'pop')
    song = os.path.join(WORK, 'music', mus + '.mp3')
    run('bash', os.path.join(VID, 'finish.sh'), master, os.path.join(OUT, v['file'] + '-YouTube.jpg'), final, -14, song if os.path.exists(song) else mus, v.get('seed', 1))
    # TikTok/YouTube-Cover für den Ablage-Zweig gleich mitkopieren
    json.dump(v['upload'], open(os.path.join(OUT, v['file'] + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('fertig →', OUT)
