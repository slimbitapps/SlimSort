"""Große Wort-Untertitel (wie in Shorts üblich) als ASS-Datei aus Sprechtext + Kokoro-Absätzen.

  python3 captions.py TEXT.txt VOICE_DIR OUT.ass [--y 1250]

Zeiten: je Absatz wird der gesprochene Bereich in absatz-NN.wav gesucht (Lautstärke), die Wörter werden
nach Buchstabenzahl darauf verteilt. Pro Einblendung 1–3 Wörter (höchstens ~14 Zeichen), Zahlen gelb.
"""
import re, sys, os
import numpy as np
import soundfile as sf

txt, vdir, out = sys.argv[1], sys.argv[2], sys.argv[3]
Y = int(sys.argv[sys.argv.index('--y') + 1]) if '--y' in sys.argv else 1250
paras = [p.strip() for p in open(txt, encoding='utf-8').read().split('\n\n') if p.strip()]


def speech_span(path):
    a, sr = sf.read(path)
    if a.ndim > 1:
        a = a.mean(axis=1)
    win = int(sr * 0.02)
    e = np.sqrt(np.convolve(a ** 2, np.ones(win) / win, mode='same'))
    idx = np.where(e > max(e.max() * 0.06, 1e-4))[0]
    return idx[0] / sr, idx[-1] / sr, len(a) / sr


def chunks(words):
    out, cur = [], []
    for w in words:
        if cur and (len(' '.join(cur + [w])) > 14 or len(cur) == 3 or re.search(r'[.,!?]$', cur[-1])):
            out.append(cur)
            cur = []
        cur.append(w)
    if cur:
        out.append(cur)
    return out


def ts(t):
    h, t = divmod(t, 3600)
    m, s = divmod(t, 60)
    return f'{int(h)}:{int(m):02d}:{s:05.2f}'


ev = []
t0 = 0.0
for i, p in enumerate(paras):
    a, b, total = speech_span(os.path.join(vdir, f'absatz-{i + 1:02d}.wav'))
    cs = chunks(p.split())
    lens = [sum(len(w) for w in c) + 2 for c in cs]
    pos = a
    for c, n in zip(cs, lens):
        d = (b - a) * n / sum(lens)
        words = []
        for w in c:
            w = w.rstrip(',.')
            words.append('{\\c&H00C8FF&}' + w + '{\\c&HFFFFFF&}' if re.search(r'\d', w) else w)
        ev.append((t0 + pos, t0 + pos + d, ' '.join(words)))
        pos += d
    t0 += total

head = f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: W,Inter Display Black,112,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,0,0,0,0,100,100,0,0,1,9,4,5,40,40,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
with open(out, 'w', encoding='utf-8') as f:
    f.write(head)
    for a, b, t in ev:
        f.write(f'Dialogue: 0,{ts(a)},{ts(b)},W,,0,0,0,,{{\\pos(540,{Y})\\fscx82\\fscy82\\t(0,90,\\fscx100\\fscy100)}}{t}\n')
print(len(ev), 'Einblendungen →', out)
