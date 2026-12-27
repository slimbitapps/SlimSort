"""Testfotos für „Aufräumen“ (v2.1): normale Fotos + je ein unscharfes, dunkles, helles, Bildschirmfoto und ein fast gleiches.

  python3 make-cleanup-fixtures.py ZIEL
"""
import os, sys, random, datetime
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance

out = sys.argv[1]
os.makedirs(out, exist_ok=True)


def scene(seed, w=1600, h=1200):
    rnd = random.Random(seed)
    img = Image.new('RGB', (w, h), (rnd.randint(60, 200), rnd.randint(60, 200), rnd.randint(60, 200)))
    d = ImageDraw.Draw(img)
    for _ in range(30):
        x, y, r = rnd.randint(0, w), rnd.randint(0, h), rnd.randint(30, 300)
        d.ellipse([x - r, y - r, x + r, y + r], fill=tuple(rnd.randint(0, 255) for _ in range(3)))
    for _ in range(900):
        x, y = rnd.randint(0, w), rnd.randint(0, h)
        d.line([x, y, x + rnd.randint(-40, 40), y + rnd.randint(-40, 40)], fill=tuple(rnd.randint(0, 255) for _ in range(3)), width=2)
    return img


def save(img, name, day):
    exif = Image.Exif()
    t = datetime.datetime(2024, 6, 1, 10, 0, 0) + datetime.timedelta(days=day)
    exif[0x8769] = {0x9003: t.strftime('%Y:%m:%d %H:%M:%S')}
    img.save(os.path.join(out, name), quality=90, exif=exif)


for i in range(1, 15):
    save(scene(i), f'Foto_{i:02d}.jpg', i)
save(scene(101).filter(ImageFilter.GaussianBlur(14)), 'Verwackelt.jpg', 20)
save(ImageEnhance.Brightness(scene(102)).enhance(0.06), 'Tasche.jpg', 21)
save(ImageEnhance.Brightness(scene(103)).enhance(6), 'Hell.jpg', 22)
# fast gleich wie Foto_03 (etwas heller, Monate später) – zeitlich weit weg, also keine Serie
save(ImageEnhance.Brightness(scene(3)).enhance(1.06), 'Nochmal_03.jpg', 200)
shot = Image.new('RGB', (1170, 2532), (245, 245, 247))
d = ImageDraw.Draw(shot)
for k in range(12):
    d.rectangle([60, 200 + k * 180, 1110, 330 + k * 180], fill=(255, 255, 255), outline=(220, 220, 225))
shot.save(os.path.join(out, 'Screenshot_20240601-101010.png'))
print('Testfotos:', out)
# kaputte Datei: Aufräumen darf daran nicht hängen bleiben
open(os.path.join(out, 'Kaputt.jpg'), 'wb').write(b'\xff\xd8\xff\xe0' + os.urandom(2000))
