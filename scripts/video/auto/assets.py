"""Bilder für automatische Videos in WORK/photos-hd sammeln (Namen = was die Szenen mit "src" benutzen).

  python3 scripts/video/auto/assets.py WORK [REPOS-ORDNER=..]

Erwartet die Repos SlimManager, SlimKit, SlimClick neben fotosortierter (git clone). Fehlt eines, werden seine
Bilder übersprungen. Dazu gemalte Fotos (gen/scenes.py) und Varianten: unscharf, dunkel, hell, Bildschirmfoto.
Nur eigene Bilder – keine Fotos von Nutzern.
"""
import os, subprocess, sys
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter

WORK = sys.argv[1]
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
REPOS = sys.argv[2] if len(sys.argv) > 2 else os.path.dirname(ROOT)
OUT = os.path.join(WORK, 'photos-hd')
os.makedirs(OUT, exist_ok=True)


def put(name, src, crop=None, size=None):
    if not os.path.exists(src):
        print('fehlt:', src)
        return
    im = Image.open(src).convert('RGB')
    if crop:
        im = im.crop(crop)
    if size:
        im.thumbnail(size)
    im.save(os.path.join(OUT, name + '.jpg'), quality=92)


R = lambda *p: os.path.join(REPOS, *p)
# Symbole
put('icon-slimbit', R('SlimManager', 'brand', 'slimbit-avatar-800.png'))
put('icon-ss', os.path.join(ROOT, 'build', 'icon.png'), size=(512, 512))
put('icon-sm', R('SlimManager', 'brand', 'icon-1024.png'), size=(512, 512))
put('icon-sk', R('SlimKit', 'build', 'icon.png'), size=(512, 512))
put('icon-sc', R('SlimClick', 'build', 'icon.png'), size=(512, 512))
# SlimSort (Bildschirmfotos mit gemalten Fotos)
for n in ['1-sort', '2-compare', '3-grid', '4-setup']:
    put('ss-' + n.split('-', 1)[1], os.path.join(ROOT, 'marketing', 'screenshots', f'en-dark-{n}.png'))
for n in ['clean', 'slideshow']:
    put('ss-' + n, os.path.join(ROOT, 'marketing', 'screenshots', f'en-dark-21-{n}.png'))
# nur das Aufräumen-Fenster (groß lesbar im Hochformat)
put('ss-clean-dialog', os.path.join(ROOT, 'marketing', 'screenshots', 'en-dark-21-clean.png'), crop=(322, 26, 1078, 812))
# SlimManager: nur das App-Fenster (ohne Werbe-Überschrift) bzw. das Handy
SM = {'1-hero': 'hero', '2-boost': 'boost', '3-skins': 'skins', '4-detail': 'detail', '6-focus': 'focus', '7-keep': 'keep', '8-light': 'light'}
for f, n in SM.items():
    put(f'sm-{n}-app', R('SlimManager', 'marketing', 'screenshots', f'en-{f}.png'), crop=(110, 378, 1360, 1080))
put('sm-boost-phone', R('SlimManager', 'marketing', 'screenshots', 'en-2-boost.png'), crop=(1420, 298, 1800, 1062))
put('sm-tablet-full', R('SlimManager', 'marketing', 'screenshots', 'en-5-tablet.png'))
put('sm-phone', R('SlimManager', 'website', 'phone.jpg'))
# SlimKit
for f in ['1-hero', '2-structure', '3-yearly', '4-rightclick', '5-images', '8-rename', '9-sort', '10-auto', '11-history']:
    put('sk-' + f.split('-', 1)[1] + '-app', R('SlimKit', 'marketing', 'screenshots', f'en-{f}.png'), crop=(110, 380, 1570, 1080))
# SlimClick (rohe Bildschirmfotos)
for f in ['10-home-qr', '12-home-timer', '20-phone-remote', '22-phone-laser', '23-phone-spotlight', '24-phone-timer']:
    put('sc-' + f, R('SlimClick', 'marketing', 'raw', 'en', f + '.png'))

# Gemalte Fotos + Varianten fürs Aufräumen
gen = os.path.join(WORK, 'gen')
if not os.path.isdir(gen) or not os.listdir(gen):
    subprocess.run([sys.executable, os.path.join(HERE, '..', 'gen', 'scenes.py'), gen, '900'], check=True, stdout=subprocess.DEVNULL)
for f in sorted(os.listdir(gen)):
    im = Image.open(os.path.join(gen, f)).convert('RGB')
    n = os.path.splitext(f)[0]
    im.save(os.path.join(OUT, n + '.jpg'), quality=90)
    im.filter(ImageFilter.GaussianBlur(9)).save(os.path.join(OUT, 'blur-' + n + '.jpg'), quality=90)
    ImageEnhance.Brightness(im).enhance(0.12).save(os.path.join(OUT, 'dark-' + n + '.jpg'), quality=90)
    ImageEnhance.Brightness(im).enhance(3.2).save(os.path.join(OUT, 'bright-' + n + '.jpg'), quality=90)
# Bildschirmfoto (Chat-artig, ohne echte Inhalte)
shot = Image.new('RGB', (900, 600), (242, 243, 247))
d = ImageDraw.Draw(shot)
for k in range(5):
    x = 60 if k % 2 == 0 else 360
    d.rounded_rectangle([x, 40 + k * 110, x + 480, 120 + k * 110], 30, fill=(255, 255, 255) if k % 2 == 0 else (59, 139, 255))
shot.save(os.path.join(OUT, 'screenshot-1.jpg'), quality=90)
print('Bilder:', len(os.listdir(OUT)), '→', OUT)
