"""Ab wo ein Song „richtig losgeht“ (ruhiges Intro überspringen): erste Stelle mit ≥ 70 % der typischen Lautheit.
  python3 musicstart.py SONG.mp3  → Sekunden
"""
import subprocess, sys
import numpy as np
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', sys.argv[1], '-t', '60', '-ac', '1', '-ar', '8000', '-f', 's16le', '-'], capture_output=True).stdout
a = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
win = 4000  # 0,5 s
rms = np.sqrt(np.convolve(a * a, np.ones(win) / win, mode='valid'))[::400]  # alle 0,05 s
typ = np.median(rms[rms > 0.01]) if (rms > 0.01).any() else 0
i = int(np.argmax(rms >= 0.7 * typ)) if typ else 0
print(round(max(0, i * 0.05 - 0.1), 2))
