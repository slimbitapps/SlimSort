"""Eigene Stimme (Computerstimme, läuft offline): je Absatz eine Datei + Gesamtspur + Längen.

  python3 scripts/video/auto/tts.py TEXT.txt AUSGABEORDNER [STIMME=am_michael] [TEMPO=1.05]

Absätze durch Leerzeile getrennt (ein Absatz = eine Szene). Ergebnis:
  AUSGABE/absatz-01.wav …  (mit kurzer Pause am Ende), AUSGABE/voice.wav, AUSGABE/durations.txt
Modell: Kokoro (Apache-2.0) über kokoro-onnx. Dateien kokoro-v1.0.onnx + voices-v1.0.bin liegen in $KOKORO_DIR
(Download: github.com/thewh1teagle/kokoro-onnx/releases/tag/model-files-v1.0), `pip install kokoro-onnx soundfile`.
"""
import os, sys
import numpy as np
import soundfile as sf
from kokoro_onnx import Kokoro

TEXT, OUT = sys.argv[1], sys.argv[2]
VOICE = sys.argv[3] if len(sys.argv) > 3 else 'am_michael'
SPEED = float(sys.argv[4]) if len(sys.argv) > 4 else 1.05
KD = os.environ.get('KOKORO_DIR', os.path.expanduser('~/.cache/kokoro'))
PAD = 0.4  # Pause nach jedem Absatz (s)

os.makedirs(OUT, exist_ok=True)
k = Kokoro(os.path.join(KD, 'kokoro-v1.0.onnx'), os.path.join(KD, 'voices-v1.0.bin'))
paras = [p.strip().replace('\n', ' ') for p in open(TEXT, encoding='utf-8').read().split('\n\n') if p.strip()]
parts, durs = [], []
for i, p in enumerate(paras):
    a, sr = k.create(p, voice=VOICE, speed=SPEED, lang='en-us')
    # Stille am Anfang/Ende kürzen, dann feste Pause anhängen
    nz = np.where(np.abs(a) > 0.01)[0]
    if len(nz):
        a = a[max(0, nz[0] - int(0.05 * sr)): nz[-1] + int(0.08 * sr)]
    a = np.concatenate([np.zeros(int(0.08 * sr), dtype=np.float32), a, np.zeros(int(PAD * sr), dtype=np.float32)])
    sf.write(os.path.join(OUT, f'absatz-{i + 1:02d}.wav'), a, sr)
    parts.append(a)
    durs.append(round(len(a) / sr, 3))
sf.write(os.path.join(OUT, 'voice.wav'), np.concatenate(parts), sr)
open(os.path.join(OUT, 'durations.txt'), 'w').write(','.join(str(d) for d in durs))
print(f'{len(paras)} Absätze, {sum(durs):.1f} s →', OUT)
