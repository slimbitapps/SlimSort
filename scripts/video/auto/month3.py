"""Video-Monat 2 (neu, Zeichen-Stil): 29.12.2026 – 27.01.2027, jeden Tag ein Short. Stimme: Puck.
22 Erklärvideos zu allem Möglichen + 8 Werbevideos (alle Apps). Nur YouTube + TikTok.
   python3 scripts/video/auto/month3.py   → month3.json für make.py
"""
import datetime, json, os

V = []
START = datetime.date(2026, 12, 29)
SITES = {'SlimSort': 'https://slimbitapps.github.io/SlimSort/', 'SlimManager': 'https://slimbitapps.github.io/SlimManager/',
         'SlimKit': 'https://slimbitapps.github.io/SlimKit/', 'SlimClick': 'https://slimbitapps.github.io/SlimClick/'}
MUSIC = ['lofi', 'happy', 'pop', 'lofi', 'house']


# ---------------------------------------------------------------- Bausteine
def T(t, y=170, size=110, at=0, **k):
    return {'o': 'title', 't': t, 'x': 540, 'y': y, 'size': size, 'at': at, 'draw': 0.45, **k}


def X(t, x=540, y=1350, size=72, at=0.3, **k):
    return {'o': 'text', 't': t, 'x': x, 'y': y, 'size': size, 'at': at, **k}


def O(o, x=540, y=900, s=1.4, at=0.1, **k):
    return {'o': o, 'x': x, 'y': y, 's': s, 'at': at, **k}


def A(fx, fy, tx, ty, at=0.4, **k):
    return {'o': 'arrow', 'from': [fx, fy], 'to': [tx, ty], 'at': at, **k}


def M(x, y, w, h, at=0.3, color='yellow'):
    return {'o': 'mark', 'x': x, 'y': y, 'w': w, 'h': h, 'at': at, 'color': color, 'draw': 0.5}


def N(to, y=760, at=0.15, size=260, **k):
    return {'o': 'count', 'x': 540, 'y': y, 'to': to, 'at': at, 'size': size, **k}


def keys(labels, y=900, at=0.12, press=0.5, s=1.15):
    ws = [max(150, 60 + 46 * len(l)) * s for l in labels]
    gap = 70 * s
    total = sum(ws) + gap * (len(labels) - 1)
    x = 540 - total / 2
    out = []
    for i, (l, w) in enumerate(zip(labels, ws)):
        out.append({'o': 'key', 'label': l, 'x': x + w / 2, 'y': y, 's': s, 'at': at + i * 0.06, 'press': press})
        if i < len(labels) - 1:
            out.append({'o': 'text', 't': '+', 'x': x + w + gap / 2, 'y': y - 60 * s, 'size': 90, 'at': at + i * 0.06, 'w': 100})
        x += w + gap
    return out


def img(src, x=540, y=820, w=940, h=530, at=0.12, r=-1.5, **k):
    return {'o': 'img', 'src': src, 'x': x, 'y': y, 'w': w, 'h': h, 'at': at, 'r': r, **k}


def S(say, *items, tilt=0, tint=None):
    sc = {'say': say, 'items': list(items)}
    if tilt:
        sc['tilt'] = tilt
    if tint:
        sc['tint'] = tint
    return sc


def follow(topic='things explained simply', say='Follow for more things, explained simply.'):
    return S(say, T('Follow for more', y=560, size=120), X(topic, y=760, size=70, at=0.2, color='blue'),
             X('@slimbitapps', y=880, size=64, at=0.35), O('star', 540, 1200, 1.2, 0.45, spin=25))


ICON = {'SlimSort': 'icon-ss', 'SlimManager': 'icon-sm', 'SlimKit': 'icon-sk', 'SlimClick': 'icon-sc'}


def cta(product, say=None):
    return S(say or f'{product} is free for Windows and Mac. Link in profile.',
             img(ICON[product], 540, 560, 300, 300, 0.05, r=0), T(product, y=780, size=130, at=0.2),
             X('free · Windows &amp; Mac', y=960, size=72, at=0.35), M(540, 1205, 640, 90, 0.5), X('link in profile ↓', y=1150, size=80, at=0.5, color='red'))


def video(slug, cover, scenes, yt, tiktok, product=None):
    n = len(V)
    num = 25 + n
    V.append({'id': f's{num}', 'file': f'SlimBit-Short{num}-{slug}', 'date': str(START + datetime.timedelta(days=n)), 'style': 'doodle',
              'voice': 'am_puck', 'speed': 1.0, 'music': MUSIC[n % len(MUSIC)], 'seed': num,
              'cover': {'t': cover.get('t', 1.6), 'title': cover['title'], 'sub': cover.get('sub', ''), 'crop': [40, 120, 1000, 1000]},
              'scenes': scenes,
              'upload': {'youtube': {**yt, 'category': yt.get('category', 'EDUCATION' if not product else 'SCIENCE_TECHNOLOGY')},
                         'tiktok': {**tiktok, 'ownBrand': bool(product)}}})


def yt(title, desc, tags, pinned, product=None, hashtags='#explained #science #learnontiktok'):
    link = f"\nFree for Windows & Mac: {SITES[product]}" if product else '\nFree tools by SlimBit Apps: https://slimbitapps.github.io/'
    return {'title': title, 'description': f'{desc}{link}\n\n{hashtags}', 'tags': tags + ['explained', 'shorts'], 'pinned': pinned}


# ================================================================= 1 SlimSort Aufräumen (Werbung)
video('SlimSort-Cleanup', {'title': 'Delete the <span class="g">bad photos</span> first', 'sub': 'SlimSort 2.1'}, [
    S('Your photo library is full of photos you will never keep.', T('Photo chaos?'),
      *[O('photo', 270 + (i % 2) * 540, 640 + (i // 2) * 330, 1.05, 0.08 + i * 0.07, r=(-6 + i * 3), seed=40 + i, blur=(i in (1, 4))) for i in range(6)]),
    S('Blurry ones, photos taken in your pocket, screenshots, and five copies of the same moment.',
      O('photo', 300, 640, 1.2, 0.05, blur=True, seed=71), X('blurry', 300, 830, 64, 0.15, color='red', w=400),
      O('phone', 790, 680, 1.0, 0.25, screen='white'), X('screenshot', 790, 930, 64, 0.35, color='red', w=420),
      *[O('photo', 260 + i * 70, 1180 + i * 20, 0.9, 0.5 + i * 0.05, r=-8 + i * 5, seed=90) for i in range(4)], X('× 5 copies', 760, 1170, 70, 0.7, color='red', w=420)),
    S('SlimSort two point one finds them for you, in one place.', T('New: Clean up'), img('ss-clean-dialog', 540, 860, 760, 790, 0.15, r=-1.5),
      A(140, 520, 280, 640, 0.6, color='red', bend=0.5)),
    S('Nothing is deleted automatically. You look first, compare the similar ones, and you can undo everything.',
      O('magnifier', 260, 700, 1.0, 0.05), X('look first', 260, 900, 66, 0.15, w=440),
      O('check', 800, 700, 1.4, 0.35), X('you decide', 800, 900, 66, 0.4, w=440),
      O('clock', 540, 1240, 0.9, 0.6), X('undo anything', 540, 1440, 66, 0.65)),
    cta('SlimSort'),
], yt('Clean up your photos in one click 🧹 SlimSort 2.1 #shorts',
      'SlimSort 2.1 finds blurry, too dark and too bright photos, duplicates, nearly identical shots and screenshots. Look first, compare, then move them to the delete folder – everything can be undone. Runs 100% on your computer.',
      ['SlimSort', 'photo cleaner', 'delete blurry photos', 'duplicate photos', 'screenshots', 'photo organizer', 'declutter', 'free software'],
      'How many screenshots are on your phone right now? 👀', 'SlimSort', '#photography #declutter #organization'),
   {'caption': 'Clean up your camera roll 🧹 SlimSort 2.1 – free (link in bio) #photography #declutter #techtok', 'title': 'Clean up your photos 🧹'}, 'SlimSort')

# ================================================================= 2 Warum ist der Himmel blau
video('Why-Sky-Blue', {'title': 'Why is the sky <span class="g">blue?</span>'}, [
    S('Why is the sky blue, and not white, like sunlight?', T('Why is the sky blue?'), O('sun', 280, 700, 1.3, 0.1, spin=8),
      O('cloud', 760, 640, 1.0, 0.25, bob=10), O('house', 540, 1180, 1.2, 0.35, color='orange')),
    S('Sunlight looks white, but it is a mix of all colors.', O('sun', 220, 820, 1.0, 0.05),
      *[A(320, 820, 980, 560 + i * 110, 0.2 + i * 0.05, color=c, sw=8) for i, c in enumerate(['red', 'orange', 'yellow', 'green', 'blue', 'purple'])],
      X('all colors = white', 540, 1300, 76, 0.55)),
    S('When it hits the air, the tiny air molecules scatter blue light much more than red light.',
      *[O('circle', 230 + (i % 4) * 210, 620 + (i // 4) * 260, 0.25, 0.05 + i * 0.03, d=80, fill='gray') for i in range(12)],
      A(80, 760, 440, 690, 0.4, color='blue', bend=0.6), A(440, 690, 760, 1050, 0.5, color='blue', bend=-0.5), A(80, 1240, 1000, 1240, 0.45, color='red'),
      X('blue bounces everywhere', 540, 1380, 66, 0.6, color='blue')),
    S('So blue light comes at you from every direction of the sky. That is why it looks blue.',
      O('person', 540, 1120, 1.1, 0.05), *[A(160 + i * 190, 420, 450 + i * 45, 900, 0.2 + i * 0.05, color='blue') for i in range(5)], X('blue from everywhere', 540, 1440, 66, 0.5)),
    S('At sunset, the light travels through much more air. The blue is scattered away, and red and orange are left.',
      O('sun', 540, 1050, 1.0, 0.05, move=[[0, 540, 820], [0.9, 540, 1080]]), O('water', 540, 1260, 1.1, 0.2), X('sunset = red', 540, 450, 90, 0.45, color='orange'), tint='orange'),
    follow(),
], yt('Why is the sky blue? 🌤️ Explained in 30 seconds #shorts', 'Sunlight contains all colors. Air molecules scatter blue light much more than red, so blue reaches you from every direction. At sunset the light travels through more air – the blue is scattered away and red/orange is left.',
      ['why is the sky blue', 'rayleigh scattering', 'science explained', 'sunset', 'physics', 'light', 'fun facts'], 'Did you know why sunsets are red? 🌅'),
   {'caption': 'Why is the sky blue? 🌤️ #science #learnontiktok #explained', 'title': 'Why is the sky blue? 🌤️'})

# ================================================================= 3 GPS
video('How-GPS-Works', {'title': 'How does <span class="g">GPS</span> find you?'}, [
    S('Your phone knows where you are, even without internet. How?', T('How does GPS work?'), O('phone', 540, 900, 1.6, 0.1, screen='green'),
      O('pin', 540, 820, 0.7, 0.4, bob=12), X('no internet needed', 540, 1320, 72, 0.55)),
    S('High above us, about thirty GPS satellites circle the Earth.', O('globe', 540, 1050, 1.8, 0.05, spin=6),
      O('satellite', 220, 520, 0.6, 0.25, bob=10), O('satellite', 820, 460, 0.6, 0.35, bob=12), O('satellite', 900, 900, 0.5, 0.45, bob=8), X('~30 satellites', 540, 1480, 72, 0.55)),
    S('Each one constantly sends out a signal with the exact time it was sent.', O('satellite', 540, 560, 1.0, 0.05),
      {'o': 'waves', 'x': 540, 'y': 620, 'at': 0.15, 'r': 90, 'n': 4, 'color': 'blue', 'a0': -0.6, 'a1': 0.6, 's': 1.6}, O('clock', 540, 1150, 1.0, 0.3)),
    S('Your phone measures how long each signal took, and from that, how far away each satellite is.',
      O('satellite', 200, 480, 0.6, 0.05), O('satellite', 880, 520, 0.6, 0.1), O('satellite', 540, 380, 0.6, 0.15), O('phone', 540, 1180, 0.8, 0.2),
      A(220, 560, 520, 1080, 0.35, color='blue'), A(860, 600, 560, 1080, 0.4, color='green'), A(540, 460, 540, 1060, 0.45, color='orange')),
    S('With four satellites, it can work out exactly where you are, often within a few meters.',
      O('circle', 420, 900, 1.0, 0.05, d=420), O('circle', 660, 900, 1.0, 0.15, d=420), O('circle', 540, 1080, 1.0, 0.25, d=420), O('pin', 540, 920, 0.5, 0.5, color='red'),
      X('4 satellites → your spot', 540, 1360, 66, 0.6)),
    follow(),
], yt('How does GPS know where you are? 🛰️ #shorts', 'About 30 GPS satellites send signals with the exact time. Your phone measures how long each signal took, works out the distances and – with four satellites – your position, often within a few meters. No internet needed.',
      ['how gps works', 'gps', 'satellites', 'science explained', 'technology', 'navigation', 'fun facts'], 'Did you know GPS works without internet? 🛰️'),
   {'caption': 'How does GPS know where you are? 🛰️ #science #techtok #explained', 'title': 'How GPS finds you 🛰️'})

# ================================================================= 4 Touchscreen
video('How-Touchscreens-Work', {'title': 'Why gloves <span class="r">don’t work</span> on phones'}, [
    S('Why does your phone react to your finger, but not to a glove?', T('Touch vs glove'), O('phone', 540, 950, 1.6, 0.1), O('cross', 760, 700, 0.8, 0.5)),
    S('Under the glass is a grid of tiny invisible wires.', O('rect', 540, 900, 1.0, 0.05, w=600, h=800, fill='sky'),
      *[O('line', 540, 900, 1, 0.15 + i * 0.03, x1=-300, y1=-400 + i * 100, x2=300, y2=-400 + i * 100, color='blue', sw=3) for i in range(9)],
      *[O('line', 540, 900, 1, 0.3 + i * 0.03, x1=-300 + i * 100, y1=-400, x2=-300 + i * 100, y2=400, color='orange', sw=3) for i in range(7)]),
    S('They hold a small electric field. Your finger conducts electricity, so it changes the field right where you touch.',
      O('rect', 540, 1000, 1.0, 0.05, w=700, h=200, fill='sky'), O('person', 540, 560, 0.9, 0.15), {'o': 'waves', 'x': 540, 'y': 900, 'at': 0.45, 'r': -90, 'n': 3, 'color': 'yellow', 's': 1.2},
      X('finger = conductor ⚡', 540, 1250, 70, 0.55)),
    S('The phone measures that change and knows the exact spot.', O('phone', 540, 900, 1.4, 0.05), O('circle', 590, 820, 0.5, 0.3, d=120, fill='red', solid=True), X('x: 412 · y: 690', 540, 1320, 66, 0.5)),
    S('A normal glove does not conduct, so nothing changes. Touchscreen gloves have conductive threads in the fingertips.',
      O('cross', 300, 800, 1.0, 0.1), X('normal glove', 300, 960, 62, 0.15, w=440), O('check', 790, 800, 1.2, 0.4), X('touch glove', 790, 960, 62, 0.45, w=440)),
    follow(),
], yt('Why touchscreens don’t work with gloves 🧤 #shorts', 'A capacitive touchscreen has a grid of tiny electrodes with an electric field. Your finger conducts and changes the field at that spot. Normal gloves don’t conduct – touchscreen gloves have conductive threads.',
      ['how touchscreens work', 'capacitive touchscreen', 'gloves', 'smartphone', 'technology explained', 'science'], 'Do you have touchscreen gloves? 🧤'),
   {'caption': 'Why touchscreens don’t work with gloves 🧤 #techtok #explained #science', 'title': 'Touchscreen vs glove 🧤'})

# ================================================================= 5 Eis schwimmt
video('Why-Ice-Floats', {'title': 'Why does <span class="g">ice float?</span>'}, [
    S('Almost everything gets heavier when it freezes, but ice floats. Why?', T('Why does ice float?'), O('water', 540, 1100, 1.4, 0.05), O('ice', 540, 930, 1.2, 0.3, bob=10)),
    S('When water freezes, its molecules lock into a pattern with lots of empty space.',
      *[O('circle', 300 + (i % 4) * 160, 640 + (i // 4) * 160, 0.4, 0.05 + i * 0.03, d=110, fill='blue') for i in range(12)], X('liquid', 540, 450, 70, 0.1),
      X('frozen = more space', 540, 1250, 70, 0.55, color='blue')),
    S('So the same water takes up about nine percent more room as ice.', O('drop', 330, 900, 1.0, 0.05), A(450, 900, 640, 900, 0.3), O('ice', 800, 900, 1.3, 0.4),
      N(9, y=1150, at=0.5, suffix=' %', prefix='+', size=200)),
    S('More room, same weight, means ice is lighter than the water around it, so it floats.', O('water', 540, 1050, 1.4, 0.05), O('ice', 540, 900, 1.0, 0.2, bob=12),
      A(540, 760, 540, 560, 0.45, color='green'), X('lighter → floats', 540, 420, 80, 0.5)),
    S('That is why lakes freeze from the top, and fish survive the winter underneath.', O('water', 540, 1050, 1.4, 0.05), O('rect', 540, 880, 1.2, 0.2, w=600, h=40, fill='white', solid=True),
      O('star', 420, 1120, 0.4, 0.4, color='orange'), X('fish stay safe 🐟', 540, 1360, 72, 0.5)),
    follow(),
], yt('Why does ice float? 🧊 #shorts', 'When water freezes, the molecules lock into a pattern with more empty space – ice takes up about 9% more room. Same weight, more volume: ice is lighter than water and floats. Lakes freeze from the top, so fish survive below.',
      ['why does ice float', 'ice', 'water', 'science explained', 'physics', 'chemistry', 'fun facts'], 'Did you know this? 🧊'),
   {'caption': 'Why does ice float? 🧊 #science #learnontiktok #explained', 'title': 'Why ice floats 🧊'})

# ================================================================= 6 SlimManager auf dem Handy (Werbung)
video('SlimManager-Phone', {'title': 'Your PC stats <span class="g">on your phone</span>', 'sub': 'SlimManager'}, [
    S('While you game, you never see what your PC is actually doing.', T('What is your PC doing?'), O('monitor', 540, 900, 1.6, 0.1, screen='purple'), O('gamepad', 540, 1350, 0.8, 0.3), X('?', 880, 600, 160, 0.5, color='red', w=200)),
    S('SlimManager shows CPU, GPU, RAM and temperatures in one clean dashboard.', img('sm-hero-app', 540, 850, 960, 540, 0.1), A(150, 1300, 300, 1130, 0.5, color='red', bend=0.4), X('everything in one view', 540, 1300, 66, 0.5)),
    S('And you can see it live on your phone, next to your keyboard.', img('sm-boost-phone', 540, 860, 400, 800, 0.1, r=2), A(900, 1200, 760, 1050, 0.5, color='red', bend=-0.4)),
    S('With one click, Game Boost freezes background clutter so your game gets the power.', O('bolt', 540, 820, 1.6, 0.05, pulse=0.04), X('Game Boost', 540, 1150, 90, 0.3), X('one click', 540, 1270, 64, 0.45, color='blue')),
    cta('SlimManager'),
], yt('Your PC stats live on your phone 📊 #shorts', 'SlimManager: CPU, GPU, RAM and temperatures in one dashboard – live on your phone while you game. One-click Game Boost.',
      ['SlimManager', 'pc monitor', 'cpu temperature', 'gaming setup', 'pc gaming', 'game boost', 'free software'], 'What temperature does your CPU hit while gaming? 🌡️', 'SlimManager', '#pcgaming #gamingsetup #pcperformance'),
   {'caption': 'Your PC stats live on your phone 📊 SlimManager – free (link in bio) #pcgaming #gamingsetup #techtok', 'title': 'PC stats on your phone 📊'}, 'SlimManager')

# ================================================================= 7 Mikrowelle
video('How-Microwaves-Work', {'title': 'How does a <span class="g">microwave</span> heat food?'}, [
    S('A microwave heats your food in seconds, without any flame. How?', T('How microwaves work'), O('rect', 540, 900, 1.3, 0.05, w=560, h=360, fill='white', solid=True),
      O('rect', 480, 900, 1.3, 0.15, w=380, h=280, fill='sky'), O('circle', 820, 840, 0.4, 0.25, d=60), O('circle', 820, 960, 0.4, 0.3, d=60)),
    S('Inside, it sends out microwaves. A kind of radio wave, just with more energy.', O('wave', 540, 900, 1.2, 0.05, color='orange', freq=0.9, amp=70), X('microwaves', 540, 1100, 80, 0.3)),
    S('Food contains water. The waves make the water molecules wiggle back and forth, billions of times a second.',
      *[O('drop', 300 + (i % 3) * 240, 700 + (i // 3) * 300, 0.5, 0.1 + i * 0.05, shake=6) for i in range(6)], X('wiggle wiggle', 540, 1350, 80, 0.55, color='blue')),
    S('All that wiggling rubs and turns into heat. That is what warms your food.', O('thermo', 540, 900, 1.3, 0.05, level=0.8), X('motion → heat', 540, 1300, 80, 0.45, color='red')),
    S('That is also why the plate turns. The waves are uneven, and turning heats more evenly.', O('circle', 540, 950, 1.4, 0.05, d=360, spin=60), A(820, 700, 820, 1150, 0.45, bend=0.5, color='blue'), X('even heating', 540, 1350, 72, 0.5)),
    follow(),
], yt('How does a microwave heat food? 🍲 #shorts', 'A microwave oven sends out microwaves that make the water molecules in food wiggle back and forth extremely fast. That motion turns into heat. The plate turns because the waves are uneven.',
      ['how microwaves work', 'microwave oven', 'science explained', 'physics', 'kitchen science', 'fun facts'], 'Did you know why the plate turns? 🍲'),
   {'caption': 'How does a microwave heat food? 🍲 #science #learnontiktok #explained', 'title': 'How microwaves work 🍲'})

# ================================================================= 8 Noise Cancelling
video('Noise-Cancelling', {'title': 'How <span class="g">noise cancelling</span> works'}, [
    S('How can headphones make noise disappear by playing more sound?', T('Noise cancelling?'), O('person', 540, 1000, 1.3, 0.05), O('circle', 470, 830, 0.6, 0.25, d=90, fill='purple', solid=True), O('circle', 610, 830, 0.6, 0.3, d=90, fill='purple', solid=True)),
    S('Sound is a wave of air pressure. Up, down, up, down.', O('wave', 540, 900, 1.3, 0.05, color='red', freq=0.5, amp=90), X('sound wave', 540, 1150, 80, 0.3, color='red')),
    S('A tiny microphone in the headphones listens to the noise around you.', O('speaker', 300, 900, 1.0, 0.05), {'o': 'waves', 'x': 420, 'y': 900, 'at': 0.15, 'n': 4, 'color': 'red', 's': 1.2}, O('circle', 820, 900, 1.0, 0.3, d=160, fill='purple'), X('mic', 820, 1050, 64, 0.4, w=300)),
    S('Then it plays the exact opposite wave. Where the noise goes up, the new wave goes down.',
      O('wave', 540, 700, 1.0, 0.05, color='red', freq=0.5, amp=80), O('wave', 540, 980, 1.0, 0.3, color='blue', freq=0.5, amp=-80), X('opposite', 540, 1180, 74, 0.5, color='blue')),
    S('The two waves cancel each other out, and what is left is almost silence.', O('line', 540, 900, 1.3, 0.1, x1=-300, y1=0, x2=300, y2=0, color='green', sw=8), X('= silence', 540, 1100, 90, 0.35, color='green')),
    follow(),
], yt('How do noise cancelling headphones work? 🎧 #shorts', 'A microphone listens to the noise around you, then the headphones play the exact opposite sound wave. The two waves cancel each other out – almost silence.',
      ['noise cancelling', 'anc', 'headphones', 'how it works', 'sound waves', 'physics', 'technology explained'], 'Do you use noise cancelling? 🎧'),
   {'caption': 'How noise cancelling works 🎧 #techtok #science #explained', 'title': 'How noise cancelling works 🎧'})

# ================================================================= 9 QR-Codes
video('How-QR-Codes-Work', {'title': 'Why QR codes still work <span class="r">damaged</span>'}, [
    S('A QR code still works even when part of it is scratched off. How?', T('QR code secret'), O('qr', 540, 900, 1.6, 0.1), O('rect', 700, 1050, 0.9, 0.5, w=200, h=160, fill='paper', solid=True)),
    S('Every little black or white square is one bit. A one or a zero.', O('qr', 540, 900, 1.4, 0.05), X('■ = 1   □ = 0', 540, 1300, 90, 0.35)),
    S('The three big squares in the corners tell your camera which way is up.', O('qr', 540, 900, 1.4, 0.05), O('circle', 330, 690, 0.5, 0.3, d=200, stroke='red'), O('circle', 750, 690, 0.5, 0.35, d=200), O('circle', 330, 1110, 0.5, 0.4, d=200), X('which way is up', 540, 1380, 70, 0.5)),
    S('And the code stores extra backup data, so up to about thirty percent can be missing and it still reads.', O('qr', 540, 860, 1.3, 0.05), N(30, y=1180, at=0.4, suffix=' %', size=200, color='green'), X('can be missing', 540, 1420, 66, 0.55)),
    follow(),
], yt('How QR codes work – and why they survive damage 📱 #shorts', 'Each small square is one bit. The three big corner squares tell the camera the orientation. QR codes store extra error-correction data, so up to about 30% can be damaged and the code still reads.',
      ['how qr codes work', 'qr code', 'error correction', 'technology explained', 'fun facts', 'tech facts'], 'Did you know QR codes can be damaged and still work? 📱'),
   {'caption': 'Why QR codes still work when damaged 📱 #techtok #explained #techfacts', 'title': 'QR code secret 📱'})

# ================================================================= 10 Akku altert
video('Why-Batteries-Age', {'title': 'Why your battery gets <span class="r">worse</span>'}, [
    S('A new phone lasts all day. Two years later, it is dead by lunch. Why?', T('Why batteries age'), O('battery', 330, 850, 1.0, 0.1, level=1), A(500, 850, 600, 850, 0.35), O('battery', 790, 850, 1.0, 0.45, level=0.2)),
    S('Every time you charge and drain the battery, tiny parts inside wear out a little.', O('battery', 540, 850, 1.3, 0.05, level=0.6), O('cross', 540, 850, 0.4, 0.4, color='red'), X('every charge = a little wear', 540, 1200, 64, 0.45)),
    S('Heat makes it much worse. Gaming while charging in the sun is the worst case.', O('sun', 270, 700, 0.9, 0.05, spin=10), O('phone', 650, 900, 1.2, 0.2), O('thermo', 900, 900, 0.9, 0.35, level=0.95), X('heat = damage', 540, 1350, 76, 0.55, color='red')),
    S('Very full and very empty are also stressful. The middle is the comfort zone.', O('battery', 540, 850, 1.4, 0.05, level=0.6, color='green'), X('20 % – 80 %', 540, 1150, 100, 0.35, color='green')),
    S('So keep it cool, avoid zero percent, and do not leave it at one hundred all the time if you can.', O('check', 300, 800, 0.9, 0.05), X('cool', 300, 950, 62, 0.1, w=300), O('check', 540, 800, 0.9, 0.25), X('no 0 %', 540, 950, 62, 0.3, w=300), O('check', 780, 800, 0.9, 0.45), X('not 100 % always', 780, 950, 56, 0.5, w=320)),
    follow(),
], yt('Why your phone battery gets worse 🔋 #shorts', 'Lithium-ion batteries wear out a little with every charge cycle. Heat makes it much worse, and very full or very empty is stressful. Keep it cool, avoid 0%, and don’t keep it at 100% all the time if you can.',
      ['battery health', 'phone battery', 'lithium ion', 'battery tips', 'smartphone tips', 'science explained'], 'What is your battery health? 🔋', hashtags='#tech #smartphone #explained'),
   {'caption': 'Why your phone battery gets worse 🔋 #techtok #smartphone #explained', 'title': 'Why batteries age 🔋'})

# ================================================================= 11 SlimKit neues Jahr (Werbung)
video('SlimKit-New-Year', {'title': '2026 folders → <span class="g">2027</span>', 'sub': 'SlimKit'}, [
    S('New year, same folders? Do not build them all again by hand.', T('New year, same folders?'),
      *[O('folder', 300 + (i % 2) * 480, 700 + (i // 2) * 300, 0.95, 0.1 + i * 0.08, label=l, color=c) for i, (l, c) in enumerate([('School', 'yellow'), ('Holidays', 'blue'), ('Projects', 'green'), ('Invoices', 'orange')])]),
    S('SlimKit copies your whole folder structure. Only the folders, without any files.', img('sk-structure-app', 540, 820, 960, 520, 0.1), X('folders only, no files', 540, 1250, 70, 0.45)),
    S('And it even updates the year in the names. Photos twenty twenty six becomes photos twenty twenty seven.', O('folder', 290, 850, 1.0, 0.05, label='2026'), A(450, 850, 620, 850, 0.3, color='green'), O('folder', 790, 850, 1.0, 0.45, label='2027', color='green')),
    cta('SlimKit'),
], yt('Copy your folder structure for the new year 📁 #shorts', 'SlimKit copies a folder structure without the files – and updates the year in the name: “Photos 2026” becomes “Photos 2027”.',
      ['SlimKit', 'folder structure', 'copy folders', 'new year', 'organization', 'productivity', 'free software'], 'How many folders do you have? 😅', 'SlimKit', '#productivity #organization #newyear'),
   {'caption': 'New year, same folders 📁 SlimKit – free (link in bio) #productivity #organization #techtok', 'title': 'Folders for 2027 📁'}, 'SlimKit')

# ================================================================= 12 Unterseekabel
video('Internet-Under-Ocean', {'title': 'The internet is <span class="g">under the ocean</span>'}, [
    S('When you watch a video from another continent, where does the data travel?', T('Where does the internet go?'), O('globe', 540, 950, 1.9, 0.1, spin=5)),
    S('Not through space. Almost all of it goes through cables at the bottom of the ocean.', O('satellite', 300, 600, 0.6, 0.05), O('cross', 300, 600, 0.6, 0.25), O('water', 540, 1100, 1.4, 0.35),
      O('line', 540, 1240, 1, 0.5, x1=-300, y1=0, x2=300, y2=0, sw=10, color='ink'), X('cables on the sea floor', 540, 1400, 64, 0.6)),
    S('Inside are thin glass fibers. The data travels as flashes of light.', O('line', 540, 900, 1, 0.05, x1=-400, y1=0, x2=400, y2=0, sw=14, color='sky'),
      {'o': 'circle', 'x': 140, 'y': 900, 's': 0.3, 'at': 0.2, 'd': 80, 'fill': 'yellow', 'solid': True, 'move': [[0.2, 140, 900], [0.9, 940, 900]]}, X('light pulses', 540, 1100, 80, 0.4, color='orange')),
    S('Hundreds of these cables connect the continents, some longer than twenty thousand kilometers.', O('globe', 540, 950, 1.8, 0.05), A(380, 880, 700, 1000, 0.25, color='red', bend=0.3), A(400, 1050, 700, 800, 0.35, color='red', bend=-0.3), X('hundreds of cables', 540, 1400, 70, 0.5)),
    follow(),
], yt('The internet is under the ocean 🌊 #shorts', 'Almost all intercontinental internet traffic travels through undersea fiber-optic cables, not satellites. The data moves as flashes of light through thin glass fibers. Hundreds of cables connect the continents.',
      ['undersea cables', 'internet', 'fiber optic', 'how the internet works', 'technology explained', 'fun facts'], 'Did you think the internet came from satellites? 🛰️'),
   {'caption': 'The internet is under the ocean 🌊 #techtok #explained #funfacts', 'title': 'Internet under the ocean 🌊'})

# ================================================================= 13 Fingerabdruck
video('Fingerprint-Sensor', {'title': 'How your phone knows <span class="g">your finger</span>'}, [
    S('How does your phone know it is your finger and not someone else\'s?', T('Fingerprint unlock'), O('fingerprint', 540, 950, 1.6, 0.1)),
    S('Your fingertip has ridges and valleys. The pattern is unique to you.', O('fingerprint', 540, 850, 1.8, 0.05), O('magnifier', 760, 760, 0.8, 0.35), X('unique pattern', 540, 1250, 76, 0.5)),
    S('The sensor reads that pattern, using light, or tiny electric charges, or sound.', O('rect', 540, 1000, 1.0, 0.05, w=500, h=200, fill='gray'), O('fingerprint', 540, 760, 0.9, 0.2), X('light · charge · sound', 540, 1250, 70, 0.45)),
    S('It turns key points into a pattern of numbers, and compares them to what it saved when you set it up.', O('fingerprint', 300, 860, 0.9, 0.05), A(430, 860, 600, 860, 0.3), X('0110<br>1011<br>0101', 790, 760, 64, 0.4, w=300), O('check', 540, 1250, 1.0, 0.6)),
    S('And on most phones, this stays on the device. It is not uploaded as a photo of your finger.', O('phone', 540, 900, 1.3, 0.05), O('lock', 540, 880, 0.6, 0.3), X('stays on your phone', 540, 1350, 70, 0.5)),
    follow(),
], yt('How does a fingerprint sensor work? 👆 #shorts', 'Your fingertip has a unique pattern of ridges and valleys. The sensor reads it with light, tiny electric charges or ultrasound, turns key points into numbers and compares them with what was saved – usually on the device itself.',
      ['fingerprint sensor', 'how it works', 'biometrics', 'smartphone', 'technology explained', 'security'], 'Fingerprint or face unlock? 👆'),
   {'caption': 'How a fingerprint sensor knows your finger 👆 #techtok #explained #tech', 'title': 'Fingerprint unlock 👆'})

# ================================================================= 14 Schaltjahr
video('Leap-Years', {'title': 'Why February has <span class="g">29 days</span>'}, [
    S('Why does February sometimes have twenty nine days?', T('Why leap years?'), O('rect', 540, 900, 1.2, 0.05, w=500, h=500, fill='white', solid=True), X('29', 540, 760, 260, 0.3, color='red')),
    S('One trip around the Sun takes not three hundred sixty five days, but about three hundred sixty five and a quarter.', O('sun', 540, 900, 1.0, 0.05), O('circle', 540, 900, 1.0, 0.1, d=700), O('globe', 890, 900, 0.3, 0.2, move=[[0.2, 890, 900], [0.9, 540, 550]]), N(365.25, y=1330, at=0.45, size=150, dec=2, suffix=' days')),
    S('After four years, those quarters add up to one extra day. So we add February twenty ninth.', X('¼ + ¼ + ¼ + ¼', 540, 700, 110, 0.05), A(540, 880, 540, 1020, 0.35), X('= 1 day', 540, 1080, 120, 0.45, color='green')),
    S('But it is a tiny bit less than a quarter. So years like nineteen hundred skipped the leap day, but two thousand did not.', X('1900 ✗', 300, 800, 110, 0.15, color='red', w=420), X('2000 ✓', 780, 800, 110, 0.35, color='green', w=420), X('every 400 years', 540, 1100, 72, 0.55)),
    follow(),
], yt('Why does February have 29 days sometimes? 📅 #shorts', 'A year (one orbit around the Sun) is about 365.25 days. Every four years the quarters add up to one extra day: February 29. Because it is slightly less than a quarter, century years skip the leap day unless they are divisible by 400 (1900 no, 2000 yes).',
      ['leap year', 'february 29', 'calendar', 'science explained', 'astronomy', 'fun facts'], 'Do you know someone born on February 29? 📅'),
   {'caption': 'Why February has 29 days sometimes 📅 #science #learnontiktok #funfacts', 'title': 'Why leap years? 📅'})

# ================================================================= 15 CPU-Kerne
video('What-Is-A-CPU-Core', {'title': 'What is a <span class="g">CPU core?</span>'}, [
    S('Your PC says eight cores. But what is a core?', T('What is a CPU core?'), O('cpu', 540, 950, 1.8, 0.1)),
    S('Think of a core as one worker who can do one job at a time, very, very fast.', O('person', 540, 950, 1.3, 0.05, color='orange'), O('rect', 800, 1100, 0.7, 0.3, w=200, h=160, fill='yellow'), X('one worker', 540, 1380, 76, 0.45)),
    S('More cores means more workers. They can handle lots of jobs at the same time.', *[O('person', 200 + i * 230, 950, 0.8, 0.05 + i * 0.08, color=c) for i, c in enumerate(['orange', 'blue', 'green', 'purple'])], X('more cores = more at once', 540, 1380, 66, 0.5)),
    S('But many games mostly use a few workers. Then it matters more how fast each one is.', O('gamepad', 540, 760, 1.0, 0.05), O('person', 380, 1150, 0.8, 0.2, color='orange'), O('person', 700, 1150, 0.8, 0.25, color='blue', wave=True), X('speed per core matters', 540, 1450, 64, 0.5)),
    follow(),
], yt('What is a CPU core? 🧠 Explained simply #shorts', 'A core is like one worker that does one job at a time, very fast. More cores = more jobs at the same time. Many games mostly use a few cores, so the speed of each core matters too.',
      ['cpu core', 'what is a cpu', 'processor', 'pc explained', 'gaming pc', 'tech explained', 'computer basics'], 'How many cores does your PC have? 👇', hashtags='#tech #pcbuild #explained'),
   {'caption': 'What is a CPU core? 🧠 #techtok #pcbuild #explained', 'title': 'CPU core explained 🧠'})

# ================================================================= 16 SlimSort Tasten (Werbung)
video('SlimSort-Keys', {'title': '1,000 photos in <span class="g">10 minutes</span>', 'sub': 'SlimSort'}, [
    S('Thousands of photos, and not a single folder.', T('Thousands of photos…'), *[O('photo', 250 + (i % 3) * 290, 650 + (i // 3) * 300, 0.8, 0.05 + i * 0.05, r=-10 + i * 4, seed=200 + i) for i in range(6)]),
    S('In SlimSort, every folder gets a key. One for family, two for holiday, three for nature.', *keys(['1', '2', '3'], y=700, press=[0.4, 0.55, 0.7]),
      O('folder', 260, 1100, 0.7, 0.4, label='Family'), O('folder', 540, 1100, 0.7, 0.55, label='Holiday', color='blue'), O('folder', 820, 1100, 0.7, 0.7, label='Nature', color='green')),
    S('Press a key, the photo moves, and the next one appears. About a thousand photos in ten minutes.', img('ss-sort', 540, 820, 960, 540, 0.05), N(1000, y=1180, at=0.45, size=170, suffix=' photos')),
    S('Burst shots are compared side by side, and it suggests the sharpest one.', img('ss-compare', 540, 820, 960, 540, 0.05), O('check', 820, 640, 1.0, 0.5)),
    cta('SlimSort'),
], yt('Sort 1,000 photos in 10 minutes 📸 #shorts', 'SlimSort: every folder gets a key. Press it, the photo moves, the next one appears – about 1,000 photos in 10 minutes. Burst shots are compared side by side.',
      ['SlimSort', 'sort photos', 'photo organizer', 'organize photos', 'burst photos', 'free software'], 'How many unsorted photos do you have? 😅', 'SlimSort', '#photography #organization #productivity'),
   {'caption': 'Sort 1,000 photos in 10 minutes 📸 SlimSort – free (link in bio) #photography #organization #techtok', 'title': '1,000 photos, 10 min 📸'}, 'SlimSort')

# ================================================================= 17 Solarzelle
video('How-Solar-Panels-Work', {'title': 'How sunlight becomes <span class="g">electricity</span>'}, [
    S('How does a solar panel turn sunlight into electricity, with no moving parts?', T('How solar panels work'), O('sun', 300, 600, 1.0, 0.05, spin=10), O('rect', 600, 1050, 1.2, 0.2, w=600, h=340, fill='blue', r=-12)),
    S('Sunlight is made of tiny packets of energy, called photons.', O('sun', 250, 700, 0.9, 0.05), *[O('circle', 450 + i * 120, 760 + i * 60, 0.3, 0.2 + i * 0.07, d=60, fill='yellow', solid=True) for i in range(4)], X('photons', 640, 1200, 80, 0.5)),
    S('When they hit the silicon in the panel, they knock tiny electrons loose.', O('rect', 540, 1000, 1.2, 0.05, w=700, h=260, fill='blue'), O('circle', 540, 700, 0.3, 0.15, d=60, fill='yellow', solid=True, move=[[0.15, 540, 600], [0.4, 540, 900]]),
      O('circle', 540, 960, 0.25, 0.45, d=60, fill='green', solid=True, move=[[0.45, 540, 960], [0.9, 860, 760]]), X('electron free!', 540, 1300, 70, 0.55)),
    S('The panel is built so those electrons can only flow one way. Flowing electrons are electricity.', O('rect', 540, 850, 1.0, 0.05, w=600, h=220, fill='blue'), A(260, 1050, 820, 1050, 0.3, color='green', sw=10), O('bolt', 540, 1300, 0.7, 0.5)),
    follow(),
], yt('How do solar panels make electricity? ☀️ #shorts', 'Sunlight is made of photons. When they hit the silicon in a solar cell, they knock electrons loose. The cell is built so the electrons can only flow one way – and flowing electrons are electric current.',
      ['solar panel', 'how solar works', 'photovoltaic', 'renewable energy', 'science explained', 'physics'], 'Would you put solar panels on your roof? ☀️'),
   {'caption': 'How sunlight becomes electricity ☀️ #science #learnontiktok #explained', 'title': 'How solar panels work ☀️'})

# ================================================================= 18 Salziges Meer
video('Why-Sea-Salty', {'title': 'Why is the sea <span class="g">salty?</span>'}, [
    S('Rivers are not salty, so why is the sea?', T('Why is the sea salty?'), O('water', 540, 1050, 1.5, 0.1), O('sun', 820, 600, 0.8, 0.3)),
    S('Rain slowly wears away rocks, and picks up tiny amounts of minerals and salt.', O('cloud', 540, 560, 1.1, 0.05), *[O('drop', 380 + i * 110, 760, 0.25, 0.2 + i * 0.05, move=[[0.2 + i * 0.05, 380 + i * 110, 700], [0.7, 380 + i * 110, 980]]) for i in range(4)], O('rect', 540, 1100, 1.0, 0.25, w=600, h=160, fill='gray')),
    S('Rivers carry that salt into the sea, for millions of years.', O('line', 540, 900, 1, 0.05, x1=-400, y1=-150, x2=300, y2=100, color='blue', sw=40), O('water', 700, 1200, 1.0, 0.3), X('millions of years', 540, 1450, 70, 0.5)),
    S('The sun evaporates the water, but the salt stays behind. So the sea keeps getting salty.', O('water', 540, 1100, 1.4, 0.05), O('sun', 780, 560, 0.8, 0.1), A(400, 980, 400, 700, 0.35, color='blue'), X('water goes up', 400, 600, 60, 0.4, w=400), X('salt stays', 540, 1320, 76, 0.55, color='red')),
    follow(),
], yt('Why is the sea salty? 🌊 #shorts', 'Rain slowly wears away rocks and picks up tiny amounts of minerals and salt. Rivers carry it to the sea for millions of years. The sun evaporates the water, but the salt stays behind.',
      ['why is the sea salty', 'ocean', 'science explained', 'geography', 'nature', 'fun facts'], 'Did you know this? 🌊'),
   {'caption': 'Why is the sea salty? 🌊 #science #learnontiktok #explained', 'title': 'Why the sea is salty 🌊'})

# ================================================================= 19 Passwörter
video('Strong-Passwords', {'title': 'Why <span class="g">longer</span> passwords win'}, [
    S('Which password is harder to crack? A short weird one, or a long simple one?', T('Which is safer?'), X('Tr0b!', 540, 600, 110, 0.15, color='red'), X('vs', 540, 780, 70, 0.3), X('purple-tiger-river', 540, 900, 90, 0.4, color='green')),
    S('Computers can try billions of guesses per second.', O('monitor', 540, 850, 1.4, 0.05), N(1000000000, y=1250, at=0.25, size=120, suffix=' / s', dur=1.8)),
    S('Every extra character multiplies the possibilities. Eight lowercase letters give about two hundred billion options.', X('8 letters', 540, 650, 90, 0.05), N(209000000000, y=800, at=0.25, size=110), X('cracked fast', 540, 1050, 70, 0.5, color='red')),
    S('Twelve letters already give about ninety five quadrillion. Length beats strange symbols.', X('12 letters', 540, 650, 90, 0.05), N(95, y=720, at=0.2, size=220), X('quadrillion', 540, 980, 90, 0.35), O('lock', 540, 1300, 0.8, 0.5)),
    S('So use long passphrases, a different one everywhere, and a password manager to remember them.', O('check', 230, 800, 0.8, 0.05), X('long', 230, 940, 58, 0.1, w=290), O('check', 540, 800, 0.8, 0.25), X('different', 540, 940, 58, 0.3, w=290), O('check', 850, 800, 0.8, 0.45), X('manager', 850, 940, 58, 0.5, w=290)),
    follow('more tech tips', 'Follow for more tech tips.'),
], yt('Why longer passwords beat weird ones 🔐 #shorts', 'Computers can try billions of guesses per second. Every extra character multiplies the options: 8 lowercase letters ≈ 209 billion, 12 lowercase letters ≈ 95 quadrillion. Use long passphrases, a different one everywhere, and a password manager.',
      ['password security', 'strong password', 'passphrase', 'cyber security', 'online safety', 'tech tips'], 'How long is your password? 🔐 (don’t post it 😅)', hashtags='#cybersecurity #tech #explained'),
   {'caption': 'Why longer passwords win 🔐 #cybersecurity #techtok #explained', 'title': 'Long passwords win 🔐'})

# ================================================================= 20 SlimClick (Werbung)
video('SlimClick-Presenter', {'title': 'Your phone is your <span class="g">clicker</span>', 'sub': 'SlimClick'}, [
    S('Presenting tomorrow? Leave the laptop on the table.', T('Presenting tomorrow?'), O('person', 380, 1000, 1.2, 0.05, wave=True), O('laptop', 780, 1100, 0.8, 0.2)),
    S('With SlimClick, your phone becomes the remote. Just scan the QR code, no app needed.', O('qr', 300, 880, 0.9, 0.05), A(480, 880, 620, 880, 0.3), img('sc-20-phone-remote', 790, 900, 300, 620, 0.35, r=3)),
    S('Next slide, back, a laser pointer, and a spotlight, right from your hand.', img('sc-22-phone-laser', 540, 860, 380, 790, 0.05, r=-2), A(880, 1200, 720, 1050, 0.5, color='red', bend=-0.4)),
    S('And a timer that only you can see, so you never run out of time.', img('sc-24-phone-timer', 540, 860, 380, 790, 0.05, r=2), O('clock', 860, 520, 0.6, 0.4)),
    cta('SlimClick'),
], yt('Your phone is your presentation clicker 📱 #shorts', 'SlimClick turns your phone into a presentation remote: next/back, laser pointer, spotlight and a timer only you see. Scan the QR code – no app needed.',
      ['SlimClick', 'presentation remote', 'phone as clicker', 'powerpoint', 'presentation tips', 'school', 'free software'], 'When is your next presentation? 😬', 'SlimClick', '#presentation #school #studytips'),
   {'caption': 'Your phone is your clicker 📱 SlimClick – free (link in bio) #presentation #studytok #school', 'title': 'Phone = clicker 📱'}, 'SlimClick')

# ================================================================= 21 Handy wird heiß
video('Why-Phones-Get-Hot', {'title': 'Why your phone gets <span class="r">hot</span>'}, [
    S('Why does your phone get hot, and why does it suddenly get slow?', T('Hot phone?'), O('phone', 540, 950, 1.5, 0.1, screen='red', shake=3), O('thermo', 860, 900, 0.8, 0.35, level=0.9)),
    S('The processor does billions of calculations every second, and that work makes heat.', O('cpu', 540, 900, 1.4, 0.05, color='red'), X('work = heat', 540, 1300, 80, 0.4, color='red')),
    S('Games, video calls, charging and sunshine all add up.', O('gamepad', 280, 760, 0.6, 0.05), O('bolt', 780, 760, 0.6, 0.2), O('sun', 280, 1140, 0.6, 0.35), O('camera', 780, 1140, 0.5, 0.5)),
    S('To protect itself, the phone slows the processor down. That is why it lags when it is hot.', O('phone', 540, 900, 1.2, 0.05), O('clock', 540, 900, 0.5, 0.3, speed=0.3), X('slow = protection', 540, 1300, 76, 0.5)),
    S('So take off a thick case while gaming, and do not charge it under your pillow or in the sun.', O('check', 300, 850, 0.9, 0.05), X('case off', 300, 1000, 62, 0.1, w=360), O('cross', 780, 850, 0.9, 0.35), X('no pillow, no sun', 780, 1000, 58, 0.4, w=380)),
    follow('more tech tips', 'Follow for more tech tips.'),
], yt('Why your phone gets hot – and slow 🔥 #shorts', 'The processor turns work into heat. Games, video calls, charging and sun add up. To protect itself, the phone slows the processor down (thermal throttling). Take off thick cases while gaming and don’t charge under a pillow or in the sun.',
      ['phone overheating', 'thermal throttling', 'hot phone', 'smartphone tips', 'tech explained', 'battery'], 'Does your phone get hot while gaming? 🔥', hashtags='#tech #smartphone #explained'),
   {'caption': 'Why your phone gets hot – and slow 🔥 #techtok #smartphone #explained', 'title': 'Why phones get hot 🔥'})

# ================================================================= 22 Bluetooth
video('How-Bluetooth-Works', {'title': 'How <span class="g">Bluetooth</span> works'}, [
    S('Your earbuds talk to your phone with no cable. How?', T('How Bluetooth works'), O('phone', 300, 950, 1.0, 0.05), {'o': 'waves', 'x': 420, 'y': 900, 'at': 0.2, 'n': 4, 'color': 'blue', 's': 1.1}, O('circle', 820, 900, 0.9, 0.35, d=150, fill='white', solid=True)),
    S('Bluetooth is a short range radio, using the same band as many Wi-Fi networks.', O('router', 300, 950, 0.8, 0.05), O('phone', 780, 950, 0.8, 0.2), X('2.4 GHz', 540, 650, 110, 0.35, color='blue'), X('same band', 540, 1300, 72, 0.5)),
    S('To avoid getting in each other\'s way, classic Bluetooth jumps between seventy nine channels, sixteen hundred times a second.',
      *[O('rect', 160 + i * 110, 1000 - (i * 37 % 5) * 70, 0.5, 0.05 + i * 0.05, w=60, h=60, fill='blue' if i % 2 else 'orange') for i in range(8)], N(1600, y=650, at=0.3, size=170, suffix=' / s')),
    S('Both devices know the same jumping pattern, so they always meet on the right channel.', O('phone', 330, 950, 0.9, 0.05), O('circle', 780, 950, 0.8, 0.15, d=150, fill='white', solid=True), A(430, 820, 690, 820, 0.35, color='green', bend=0.4), X('same pattern', 540, 1300, 76, 0.5)),
    follow(),
], yt('How does Bluetooth work? 🎧 #shorts', 'Bluetooth is short-range radio in the 2.4 GHz band, like many Wi-Fi networks. To avoid interference, classic Bluetooth hops between 79 channels 1,600 times per second – both devices follow the same pattern.',
      ['how bluetooth works', 'bluetooth', 'wireless', 'earbuds', 'technology explained', 'tech facts'], 'Did you know it jumps 1,600 times a second? 🎧'),
   {'caption': 'How Bluetooth works 🎧 #techtok #explained #techfacts', 'title': 'How Bluetooth works 🎧'})

# ================================================================= 23 Blitz und Donner
video('Lightning-Thunder', {'title': 'How far away is the <span class="g">storm?</span>'}, [
    S('You see the lightning first, and hear the thunder later. Why?', T('Lightning first, why?'), O('cloud', 540, 600, 1.4, 0.05, fill='gray'), O('bolt', 540, 900, 1.3, 0.25, color='yellow', sfx='pop'), O('house', 540, 1280, 0.9, 0.35)),
    S('Light is incredibly fast. It reaches you almost instantly.', O('bolt', 300, 850, 1.0, 0.05), A(420, 850, 900, 850, 0.2, color='yellow', sw=10), X('300,000 km per second', 540, 1150, 66, 0.35)),
    S('Sound is much slower. It needs about three seconds for one kilometer.', O('speaker', 300, 850, 0.9, 0.05), A(420, 850, 600, 850, 0.3, color='blue'), N(3, y=1000, at=0.4, size=200, suffix=' s'), X('= 1 km', 540, 1260, 100, 0.55)),
    S('So count the seconds between flash and thunder, and divide by three. That is the distance in kilometers.', X('9 seconds', 540, 650, 110, 0.05), X('÷ 3', 540, 850, 110, 0.3), X('= 3 km', 540, 1050, 130, 0.5, color='green')),
    follow(),
], yt('How far away is the storm? ⚡ #shorts', 'Light reaches you almost instantly, sound needs about 3 seconds per kilometer. Count the seconds between flash and thunder and divide by 3 – that is the distance in kilometers.',
      ['lightning', 'thunder', 'storm distance', 'speed of sound', 'science explained', 'physics', 'fun facts'], 'Do you count the seconds too? ⚡'),
   {'caption': 'How far away is the storm? ⚡ #science #learnontiktok #explained', 'title': 'How far is the storm? ⚡'})

# ================================================================= 24 SlimManager Boost-Stufen (Werbung)
video('SlimManager-Boost', {'title': 'Game Boost in <span class="g">3 levels</span>', 'sub': 'SlimManager'}, [
    S('Before you even start your game, your PC is already busy.', T('Your PC is busy'), O('monitor', 540, 850, 1.4, 0.05), *[X(t, 540, 1150 + i * 85, 58, 0.25 + i * 0.1) for i, t in enumerate(['cloud sync', 'updaters', 'helpers', '…'])]),
    S('SlimManager\'s Game Boost freezes that clutter, so your game gets the power.', O('bolt', 540, 820, 1.4, 0.05, pulse=0.04), O('snow', 300, 1150, 0.6, 0.3), O('snow', 780, 1150, 0.6, 0.4), X('clutter: frozen', 540, 1350, 70, 0.5)),
    S('Choose standard, strong, or extreme. Extreme freezes everything except your game.', X('Standard', 540, 600, 90, 0.05, color='green'), X('Strong', 540, 780, 90, 0.25, color='orange'), X('Extreme', 540, 960, 90, 0.45, color='red'), img('sm-boost-app', 540, 1300, 700, 390, 0.6, r=2)),
    S('Discord and music keep running. And after the game, everything goes back to normal.', O('check', 300, 850, 1.0, 0.05), X('Discord', 300, 1000, 62, 0.1, w=360), O('check', 780, 850, 1.0, 0.25), X('music', 780, 1000, 62, 0.3, w=360), X('↺ back to normal', 540, 1250, 76, 0.5)),
    cta('SlimManager'),
], yt('Game Boost in 3 levels ⚡ SlimManager #shorts', 'SlimManager Game Boost freezes background clutter so your game gets the power. Standard, Strong or Extreme (everything except your game is frozen). Discord & music keep running; everything returns to normal afterwards.',
      ['SlimManager', 'game boost', 'game booster', 'pc performance', 'gaming pc', 'fps boost', 'free software'], 'Standard, Strong or Extreme? 👇', 'SlimManager', '#pcgaming #gamingsetup #pcperformance'),
   {'caption': 'Game Boost in 3 levels ⚡ SlimManager – free (link in bio) #pcgaming #gamingsetup #techtok', 'title': 'Game Boost: 3 levels ⚡'}, 'SlimManager')

# ================================================================= 25 3D-Druck
video('How-3D-Printing-Works', {'title': 'How a <span class="g">3D printer</span> works'}, [
    S('How does a 3D printer make a solid object out of nothing?', T('How 3D printing works'), O('rect', 540, 950, 1.3, 0.05, w=500, h=560, fill='white', solid=True), O('star', 540, 1080, 0.6, 0.4, color='orange')),
    S('It melts a thin plastic thread, at about two hundred degrees.', O('circle', 300, 800, 1.0, 0.05, d=260), O('line', 540, 800, 1, 0.2, x1=-110, y1=0, x2=200, y2=0, sw=10, color='orange'), O('thermo', 860, 850, 0.8, 0.35, level=0.9), X('~200 °C', 540, 1150, 90, 0.45)),
    S('A tiny nozzle draws the first layer, like a hot glue pen.', O('rect', 540, 1150, 1.0, 0.05, w=600, h=30, fill='orange', solid=True), O('rect', 540, 750, 1.0, 0.15, w=80, h=200, fill='gray', move=[[0.15, 300, 750], [0.9, 780, 750]])),
    S('Then it moves up a fraction of a millimeter and draws the next layer on top. Layer by layer.', *[O('rect', 540, 1200 - i * 45, 1.0, 0.05 + i * 0.1, w=500 - i * 40, h=34, fill='orange') for i in range(7)], X('0.2 mm per layer', 540, 600, 76, 0.6)),
    S('After a few hours, hundreds of layers have become a solid object.', O('star', 540, 900, 1.5, 0.05, color='orange'), N(500, y=1250, at=0.3, size=150, suffix=' layers')),
    follow(),
], yt('How does a 3D printer work? 🖨️ #shorts', 'A 3D printer melts a thin plastic thread (about 200 °C) and a nozzle draws one layer at a time – each about 0.2 mm – stacking hundreds of layers into a solid object.',
      ['3d printing', 'how 3d printers work', 'fdm', 'maker', 'technology explained', 'engineering'], 'What would you print? 🖨️'),
   {'caption': 'How a 3D printer works 🖨️ #techtok #3dprinting #explained', 'title': 'How 3D printing works 🖨️'})

# ================================================================= 26 Gelöschte Dateien
video('Deleted-Files', {'title': 'Deleted files are <span class="r">not gone</span>'}, [
    S('When you delete a file, is it really gone?', T('Deleted = gone?'), O('trash', 540, 950, 1.4, 0.05), O('rect', 540, 650, 0.8, 0.3, w=200, h=260, fill='white', solid=True, move=[[0.3, 540, 600], [0.7, 540, 850]])),
    S('Not right away. The computer just marks the space as free to use.', O('rect', 540, 900, 1.2, 0.05, w=600, h=300, fill='sky'), X('FREE', 540, 830, 130, 0.35, color='green')),
    S('The data is still there until something new is written over it. That is why recovery tools can sometimes bring files back.', O('rect', 540, 900, 1.2, 0.05, w=600, h=300, fill='sky'), X('data still here', 540, 830, 80, 0.2), O('magnifier', 820, 1150, 0.8, 0.5)),
    S('On SSDs, a command called TRIM usually wipes it soon, so recovery is much harder.', O('ssd', 540, 900, 1.3, 0.05), X('TRIM', 540, 1150, 110, 0.35, color='red')),
    S('So if you sell an old drive, do not just delete. Use a full wipe or reset first.', O('ssd', 540, 800, 1.0, 0.05), A(540, 920, 540, 1080, 0.3), X('full wipe first', 540, 1150, 90, 0.45, color='green')),
    follow('more tech tips', 'Follow for more tech tips.'),
], yt('Deleted files are not really gone 🗑️ #shorts', 'Deleting usually just marks the space as free – the data stays until it is overwritten, so recovery tools can sometimes bring files back. On SSDs, TRIM usually wipes it soon. Before selling a drive, do a full wipe or reset.',
      ['deleted files', 'data recovery', 'trim', 'ssd', 'privacy', 'tech explained', 'pc tips'], 'Did you know this? 🗑️', hashtags='#tech #privacy #explained'),
   {'caption': 'Deleted files are not really gone 🗑️ #techtok #privacy #explained', 'title': 'Deleted ≠ gone 🗑️'})

# ================================================================= 27 SlimKit Fotos verkleinern (Werbung)
video('SlimKit-Smaller-Photos', {'title': 'Photo too big to <span class="g">send?</span>', 'sub': 'SlimKit'}, [
    S('The form says: maximum two megabytes. Your photo has eight.', T('File too big!'), O('photo', 540, 850, 1.4, 0.05), X('8 MB', 540, 1150, 130, 0.3, color='red'), X('max 2 MB', 540, 1330, 76, 0.45)),
    S('SlimKit makes photos smaller. Just say what you need them for. Email, WhatsApp, or a form.', img('sk-images-app', 540, 820, 960, 520, 0.05), X('email · WhatsApp · form', 540, 1230, 66, 0.45)),
    S('Eight megabytes becomes a few hundred kilobytes, and your originals stay untouched.', O('photo', 300, 850, 1.2, 0.05), A(460, 850, 620, 850, 0.3, color='green'), O('photo', 800, 850, 0.6, 0.4), O('check', 540, 1250, 0.9, 0.55), X('originals stay', 540, 1400, 66, 0.6)),
    cta('SlimKit'),
], yt('Photo too big to send? Make it smaller 📸 #shorts', 'SlimKit makes photos smaller for email, WhatsApp or forms – just say what you need them for. The originals stay untouched.',
      ['SlimKit', 'resize photos', 'compress images', 'make photos smaller', 'email attachment', 'productivity', 'free software'], 'What do you usually send photos with? 👇', 'SlimKit', '#productivity #photography #techtips'),
   {'caption': 'Photo too big to send? 📸 SlimKit – free (link in bio) #productivity #techtok #photography', 'title': 'Photo too big? 📸'}, 'SlimKit')

# ================================================================= 28 Kälte leert den Akku
video('Cold-Battery', {'title': 'Why cold <span class="r">kills</span> your battery'}, [
    S('In winter, your phone suddenly shows ten percent, and then turns off. Why?', T('Winter battery?'), O('snow', 300, 650, 0.8, 0.05, spin=20), O('phone', 600, 950, 1.3, 0.2), O('battery', 600, 1350, 0.7, 0.4, level=0.1)),
    S('A battery makes power through chemical reactions. In the cold, those reactions slow down.', O('battery', 540, 850, 1.3, 0.05, level=0.6), O('snow', 540, 850, 0.4, 0.3), X('reactions slow down', 540, 1150, 72, 0.45)),
    S('So the battery cannot deliver enough power at once, and the phone shuts down to be safe.', O('phone', 540, 900, 1.2, 0.05, screen='ink'), X('off', 540, 1250, 110, 0.4, color='red')),
    S('The good news: the energy is not lost. When it warms up, the charge comes back.', O('sun', 300, 800, 0.8, 0.05), A(430, 850, 620, 850, 0.3), O('battery', 800, 850, 0.8, 0.45, level=0.6)),
    S('So keep your phone in an inside pocket in winter, close to your body.', O('person', 540, 950, 1.3, 0.05), O('phone', 540, 880, 0.3, 0.3), O('heart', 760, 650, 0.4, 0.45)),
    follow(),
], yt('Why cold kills your phone battery ❄️ #shorts', 'Batteries make power through chemical reactions that slow down in the cold, so the battery can’t deliver enough power and the phone shuts down. The energy isn’t lost – it comes back when warm. Keep the phone in an inside pocket.',
      ['phone battery cold', 'winter battery', 'battery', 'smartphone tips', 'science explained', 'chemistry'], 'Has your phone died in the cold before? ❄️', hashtags='#tech #smartphone #explained'),
   {'caption': 'Why cold kills your battery ❄️ #techtok #science #explained', 'title': 'Cold battery ❄️'})

# ================================================================= 29 Pixel / Bildschirm-Farben
video('Screen-Colors', {'title': 'Your screen has only <span class="g">3 colors</span>'}, [
    S('Your screen shows millions of colors, but it only has three.', T('Only 3 colors?'), O('monitor', 540, 900, 1.5, 0.05, screen='pink')),
    S('Every pixel is made of a tiny red, green and blue light.', O('rect', 380, 900, 1.0, 0.05, w=140, h=420, fill='red', solid=True), O('rect', 540, 900, 1.0, 0.15, w=140, h=420, fill='green', solid=True), O('rect', 700, 900, 1.0, 0.25, w=140, h=420, fill='blue', solid=True), X('R · G · B', 540, 1250, 110, 0.4)),
    S('Mix red and green, and your eyes see yellow. All three at full power look white.', O('circle', 450, 800, 1.0, 0.05, d=320, fill='red'), O('circle', 630, 800, 1.0, 0.2, d=320, fill='green'), X('= yellow', 540, 1100, 90, 0.4, color='orange'), X('all = white', 540, 1300, 76, 0.55)),
    S('Each light has two hundred fifty six brightness levels. That makes over sixteen million colors.', X('256 × 256 × 256', 540, 650, 100, 0.05), N(16777216, y=850, at=0.35, size=130, dur=1.6), X('colors', 540, 1100, 80, 0.6)),
    follow(),
], yt('Your screen only has 3 colors 🎨 #shorts', 'Every pixel has a tiny red, green and blue light. Your eyes mix them: red + green looks yellow, all three look white. With 256 brightness levels each, that is 256³ = 16,777,216 colors.',
      ['rgb', 'pixels', 'how screens work', 'colors', 'science explained', 'tech facts', 'display'], 'Did you know this? 🎨'),
   {'caption': 'Your screen only has 3 colors 🎨 #techtok #science #explained', 'title': 'Only 3 colors 🎨'})

# ================================================================= 30 Alle Apps (Werbung)
video('SlimBit-4-Apps', {'title': '4 free apps for <span class="g">your PC</span>', 'sub': 'SlimBit Apps'}, [
    S('Four free apps that make your computer better. No ads, no account.', T('4 free apps'), *[img(ICON[p], 300 + (i % 2) * 480, 720 + (i // 2) * 420, 260, 260, 0.1 + i * 0.1, r=(-4 + i * 3)) for i, p in enumerate(['SlimSort', 'SlimManager', 'SlimKit', 'SlimClick'])]),
    S('SlimSort sorts your photos with one key, and cleans up the blurry ones.', T('SlimSort'), img('ss-clean-dialog', 540, 880, 700, 730, 0.1)),
    S('SlimManager shows your PC stats, even on your phone, and boosts your games.', T('SlimManager'), img('sm-hero-app', 540, 850, 960, 540, 0.1)),
    S('SlimKit copies folder structures and makes photos smaller.', T('SlimKit'), img('sk-structure-app', 540, 850, 960, 520, 0.1)),
    S('And SlimClick turns your phone into a presentation remote. All free, link in profile.', T('SlimClick'), img('sc-20-phone-remote', 540, 900, 380, 790, 0.1, r=2), A(880, 1350, 720, 1200, 0.6, color='red', bend=-0.4)),
], yt('4 free apps for your PC 🎁 no ads, no account #shorts', 'SlimSort (photos), SlimManager (PC stats & Game Boost), SlimKit (folders & smaller photos), SlimClick (phone as presentation remote). All free for Windows & Mac – no ads, no account.',
      ['free software', 'free apps', 'windows apps', 'mac apps', 'SlimSort', 'SlimManager', 'SlimKit', 'SlimClick'], 'Which one would you try first? 👇', 'SlimSort', '#freesoftware #pctips #productivity'),
   {'caption': '4 free apps for your PC 🎁 no ads, no account (link in bio) #freesoftware #techtok #pctips', 'title': '4 free PC apps 🎁'}, 'SlimSort')

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'month3.json')
json.dump(V, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(V), 'Videos →', out, '·', V[0]['date'], '–', V[-1]['date'], '· Werbung:', sum(1 for v in V if v['upload']['tiktok']['ownBrand']))
