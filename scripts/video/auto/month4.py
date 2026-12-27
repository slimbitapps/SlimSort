"""Video-Monat 2 (endgültig): altes Design (dunkel, Animationen aus auto.js), Inhalte = Erklärvideos + Werbung aus month3.py,
Stimme Puck, echte Musik von NCS (Namensnennung steht automatisch in den Beschreibungen).
Nur YouTube + TikTok.   python3 scripts/video/auto/month4.py  → month4.json
Musik: WORK/music/<Titel>.mp3 von https://incompetech.com/music/royalty-free/mp3-royaltyfree/<Titel>.mp3
"""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = {v['id']: v for v in json.load(open(os.path.join(HERE, 'month3.json'), encoding='utf-8'))}
# Musik: NCS (NoCopyrightSounds) – vom Nutzer ausgewählt, „Mortals“ gefiel am besten (läuft in jedem 5. Video).
# Erlaubt auch in eigenen Werbe-Posts (keine bezahlte Werbung), Namensnennung Pflicht. Dateien: WORK/music/ncs-<key>.mp3 (audio.ncs.io)
NCS = {'mortals': ('Warriyo - Mortals (feat. Laura Brehm)', 'Mortals'), 'skyhigh': ('Elektronomia - Sky High', 'SkyHigh'), 'invincible': ('DEAF KEV - Invincible', 'Invincible'),
       'blank': ('Disfigure - Blank', 'Blank'), 'myheart': ('Different Heaven & EH!DE - My Heart', 'MyHeart'), 'hope': ('Speo, Morley - Hope', 'Hope'),
       'fearless': ('Lost Sky - Fearless', 'Fearless'), 'dreams': ('Lost Sky - Dreams', 'Dreams'), 'superhero': ('Unknown Brain - Superhero (feat. Chris Linton)', 'Superhero'),
       'feelgood': ('Syn Cole - Feel Good', 'FeelGood'), 'fireflypt2': ('Jim Yosef - Firefly pt. II (ft. STARLYTE)', 'Firefly'), 'invisible': ('Zeus X Crona, Julius Dreisig - Invisible', 'Invisible'),
       'shine': ('Spektrem - Shine', 'Shine'), 'royalty': ('Egzod, Maestro Chives, Neoni - Royalty', 'Royalty'), 'lost': ('Lost Sky - Lost', 'Lost')}
OTHERS = [k for k in NCS if k != 'mortals']


def song_for(n):
    return 'mortals' if n % 5 == 0 else OTHERS[(n - n // 5 - 1) % len(OTHERS)]


def credit(key):
    title, slug = NCS[key]
    return f'Song: {title} [NCS Release]\nMusic provided by NoCopyrightSounds\nFree Download/Stream: http://ncs.io/{slug}'


def Ti(text, emoji=None, sub=None, size=None, hint=None):
    d = {'type': 'title', 'text': text}
    if emoji: d['emoji'] = emoji
    if sub: d['sub'] = sub
    if size: d['size'] = size
    if hint: d['hint'] = hint
    return d


def Li(head, items, **k): return {'type': 'list', 'head': head, 'items': items, **k}
def St(head, steps): return {'type': 'steps', 'head': head, 'steps': steps}
def Nu(head, value, **k): return {'type': 'number', 'head': head, 'value': value, **k}
def Vs(head, left, right, **k): return {'type': 'vs', 'head': head, 'left': left, 'right': right, **k}
def Ba(head, bars, **k): return {'type': 'bars', 'head': head, 'bars': bars, **k}
def Ke(head, keys=None, combos=None, **k): return {'type': 'keys', 'head': head, **({'keys': keys} if keys else {'combos': combos}), **k}
def Im(head, src, **k): return {'type': 'image', 'head': head, 'src': src, **k}
def Ph(head, imgs, marks, remove=False): return {'type': 'photos', 'head': head, 'imgs': imgs, 'marks': marks, 'remove': remove}
def Cta(p, app): return {'type': 'cta', 'product': p, 'app': app}
def Fo(topic='more things explained'): return {'type': 'follow', 'topic': topic}


CLEAN = {'src': 'ss-clean-dialog', 'frame': 'shot', 'w': 900, 'h': 936, 'top': 380}

S = {
    's25': [Ti('Your camera roll is full of junk', '🧹', 'blurry · duplicates · screenshots'),
            Ph('Blurry, dark, <span class="grad">copies</span>', ['beach-1', 'blur-city-1', 'forest-2', 'screenshot-1', 'mountains-1', 'dark-lake-1', 'sunset-2', 'blur-flowers-2', 'sunset-2'],
               {1: 'Blurry', 3: 'Screenshot', 5: 'Too dark', 7: 'Blurry', 8: 'Copy'}, True),
            Im('New in SlimSort <span class="grad">2.1</span>', **CLEAN),
            Li('You stay in <span class="grad">control</span>', [['👀', 'Look first'], ['⚖️', 'Compare similar ones'], ['↩️', 'Undo anything']]),
            Cta('SlimSort', 'ss-clean')],
    's26': [Ti('Why is the sky blue?', '🌤️', 'and not white?'),
            Li('Sunlight = <span class="grad">all colors</span>', [['🔴', 'Red'], ['🟢', 'Green'], ['🔵', 'Blue'], ['⚪', 'Together: white']]),
            Vs('Air scatters…', {'big': '🔴', 't': 'red light<br>goes straight'}, {'big': '🔵', 't': 'blue light<br>bounces everywhere'}),
            Ti('Blue comes from every direction', '👀'),
            Vs('At sunset', {'big': '☀️', 't': 'noon:<br>short way<br>through air'}, {'big': '🌅', 't': 'sunset:<br>long way –<br>blue is gone'}),
            Fo()],
    's27': [Ti('How does GPS find you?', '🛰️', 'even without internet'),
            Nu('GPS satellites', 30, prefix='~', sub='circling the Earth'),
            Ti('Each one sends the exact time', '⏱️'),
            Li('Your phone measures', [['🛰️', 'Signal 1', '20,200 km'], ['🛰️', 'Signal 2', '21,000 km'], ['🛰️', 'Signal 3', '22,400 km']]),
            Nu('Satellites needed', 4, sub='→ your position, often within meters'),
            Fo()],
    's28': [Ti('Why don’t gloves work on phones?', '🧤'),
            Ti('A grid of invisible wires', '🔲', 'under the glass'),
            Vs('Your finger', {'big': '🧤', 't': 'glove<br>does not conduct'}, {'big': '👆', 't': 'finger<br>conducts electricity'}),
            Ti('It knows the exact spot', '📍', 'x 412 · y 690'),
            Vs('Gloves', {'big': '❌', 't': 'normal glove'}, {'big': '✅', 't': 'touchscreen glove<br>conductive threads'}),
            Fo()],
    's29': [Ti('Why does ice float?', '🧊', 'almost nothing else does'),
            Ti('Frozen water has more empty space', '❄️'),
            Nu('More room as ice', 9, prefix='+', suffix=' %'),
            Vs('Same weight', {'big': '💧', 't': 'water<br>heavier per cup'}, {'big': '🧊', 't': 'ice<br>lighter → floats'}),
            Ti('Lakes freeze from the top', '🐟', 'fish survive below'),
            Fo()],
    's30': [Ti('What is your PC really doing?', '📊'),
            Im('Everything in <span class="grad">one view</span>', 'sm-hero-app'),
            Im('Live on your <span class="grad">phone</span>', 'sm-boost-phone', frame='phone'),
            Im('One-click <span class="grad">Game Boost</span>', 'sm-boost-app'),
            Cta('SlimManager', 'sm-hero-app')],
    's31': [Ti('How does a microwave heat food?', '🍲'),
            Ti('Microwaves = radio waves with more energy', '📡', size=96),
            Ti('Water molecules wiggle', '💧', 'billions of times a second'),
            Vs('Motion → heat', {'big': '💧', 't': 'wiggling<br>molecules'}, {'big': '🔥', 't': 'warm<br>food'}),
            Ti('That is why the plate turns', '🔄', 'even heating'),
            Fo()],
    's32': [Ti('How does noise cancelling work?', '🎧'),
            Ti('Sound = waves of air pressure', '〰️'),
            Ti('A tiny mic listens', '🎙️', 'to the noise around you'),
            Vs('Opposite wave', {'big': '📈', 't': 'noise<br>goes up'}, {'big': '📉', 't': 'headphones<br>go down'}),
            Ti('They cancel out', '🤫', 'almost silence'),
            Fo()],
    's33': [Ti('Why QR codes still work when damaged', '📱', size=96),
            Vs('Every square', {'big': '⬛', 't': '= 1'}, {'big': '⬜', 't': '= 0'}),
            Ti('3 big squares = which way is up', '🧭'),
            Nu('Up to this much can be missing', 30, suffix=' %', sub='and it still reads'),
            Fo()],
    's34': [Ti('Why does your battery get worse?', '🔋'),
            Ti('Every charge wears it a little', '🔁'),
            Li('Worst case', [['🎮', 'Gaming'], ['🔌', 'while charging'], ['☀️', 'in the sun']]),
            Ba('Comfort zone', [['0–20 %', 20, 'linear-gradient(90deg,#ff6b6b,#ff9b6b)', ' % stress'], ['20–80 %', 60, 'linear-gradient(90deg,#2fbf71,#3ee089)', ' % ok'], ['80–100 %', 20, 'linear-gradient(90deg,#ff6b6b,#ff9b6b)', ' % stress']], max=60),
            Li('Battery tips', [['❄️', 'Keep it cool'], ['🚫', 'Avoid 0 %'], ['🔌', 'Not always 100 %']]),
            Fo('more tech tips')],
    's35': [Ti('New year, same folders?', '📁'),
            Im('Copy the <span class="grad">structure</span>', 'sk-structure-app'),
            Vs('It even updates the year', {'big': '2026', 't': 'Photos 2026', 'size': 110}, {'big': '2027', 't': 'Photos 2027', 'size': 110}),
            Cta('SlimKit', 'sk-structure-app')],
    's36': [Ti('Where does the internet travel?', '🌍'),
            Vs('Not space', {'big': '🛰️', 't': 'satellites<br>a tiny part'}, {'big': '🌊', 't': 'sea-floor cables<br>almost all'}),
            Ti('Data = flashes of light', '💡', 'in thin glass fibers'),
            Nu('Some cables are longer than', 20000, suffix=' km', size=170),
            Fo()],
    's37': [Ti('How does your phone know your finger?', '👆', size=100),
            Ti('Ridges and valleys', '🌀', 'unique to you'),
            Li('Sensors read it with', [['💡', 'Light'], ['⚡', 'Tiny charges'], ['🔊', 'Ultrasound']]),
            Vs('Compare', {'big': '👆', 't': 'your finger<br>→ numbers'}, {'big': '✅', 't': 'saved pattern<br>match!'}),
            Ti('It stays on your phone', '🔒'),
            Fo()],
    's38': [Ti('Why does February have 29 days?', '🗓️'),
            Nu('Days for one trip around the Sun', 365.25, decimals=2, size=200),
            Li('Every 4 years', [['¼', '+ ¼ + ¼ + ¼'], ['=', '1 extra day'], ['📅', 'February 29']]),
            Vs('Tiny exception', {'big': '1900', 't': 'no leap day', 'size': 110}, {'big': '2000', 't': 'leap day', 'size': 110}),
            Fo()],
    's39': [Ti('What is a CPU core?', '🧠'),
            Ti('One core = one fast worker', '👷'),
            Li('More cores', [['👷', 'Worker 1', 'game'], ['👷', 'Worker 2', 'Discord'], ['👷', 'Worker 3', 'music'], ['👷', 'Worker 4', 'browser']]),
            Ti('Games: speed per core matters', '🎮'),
            Fo('more tech explained')],
    's40': [Ti('Thousands of photos. No folders.', '😩'),
            Ke('One key per folder', combos=[['1'], ['2'], ['3']], result='Family · Holiday · Nature'),
            Im('Press – the <span class="grad">next one</span> appears', 'ss-sort'),
            Im('Burst shots: <span class="grad">compare</span>', 'ss-compare'),
            Cta('SlimSort', 'ss-sort')],
    's41': [Ti('How does sunlight become electricity?', '☀️', size=96),
            Ti('Sunlight = tiny packets: photons', '✨'),
            Ti('They knock electrons loose', '⚛️', 'in the silicon'),
            Ti('Flowing electrons = electricity', '⚡'),
            Fo()],
    's42': [Ti('Why is the sea salty?', '🌊', 'rivers are not'),
            Ti('Rain wears away rocks', '🌧️', 'and picks up minerals'),
            Ti('Rivers carry them to the sea', '🏞️', 'for millions of years'),
            Vs('The sun', {'big': '💨', 't': 'water<br>evaporates'}, {'big': '🧂', 't': 'salt<br>stays'}),
            Fo()],
    's43': [Vs('Which is safer?', {'big': 'Tr0b!', 't': 'short + weird', 'size': 90}, {'big': 'purple-tiger-river', 't': 'long + simple', 'size': 50}),
            Nu('Guesses per second', 1000000000, sub='a fast computer can try billions', size=105),
            Nu('8 lowercase letters', 209000000000, sub='≈ 209 billion options – cracked fast', size=88),
            Nu('12 lowercase letters', 95, suffix=' quadrillion', size=130, sub='length beats symbols'),
            Li('Password tips', [['📏', 'Long passphrases'], ['🔁', 'Different everywhere'], ['🗝️', 'Password manager']]),
            Fo('more tech tips')],
    's44': [Ti('Presenting tomorrow?', '🎤'),
            Im('Scan – your phone is the <span class="grad">remote</span>', 'sc-20-phone-remote', frame='phone'),
            Im('Laser & <span class="grad">spotlight</span>', 'sc-22-phone-laser', frame='phone'),
            Im('A timer only <span class="grad">you</span> see', 'sc-24-phone-timer', frame='phone'),
            Cta('SlimClick', 'sc-10-home-qr')],
    's45': [Ti('Why does your phone get hot – and slow?', '🔥', size=96),
            Ti('Work = heat', '🧠', 'billions of calculations'),
            Li('It adds up', [['🎮', 'Games'], ['📹', 'Video calls'], ['🔌', 'Charging'], ['☀️', 'Sun']]),
            Ti('It slows down to protect itself', '🐢'),
            Vs('Do this', {'big': '❌', 't': 'charging under<br>a pillow'}, {'big': '✅', 't': 'thick case off<br>while gaming'}),
            Fo('more tech tips')],
    's46': [Ti('How do earbuds talk to your phone?', '🎧', size=100),
            Ti('Short-range radio: 2.4 GHz', '📶', 'like many Wi-Fi networks'),
            Nu('Channel jumps per second', 1600, sub='between 79 channels (classic Bluetooth)', size=200),
            Ti('Same jumping pattern = always connected', '🤝', size=96),
            Fo()],
    's47': [Ti('Lightning first, thunder later. Why?', '⚡', size=100),
            Nu('Light: km per second', 300000, sub='almost instant', size=150),
            Nu('Sound needs', 3, suffix=' s', sub='for one kilometer'),
            Li('Count it', [['⚡', 'Flash'], ['⏱️', '9 seconds'], ['➗', '÷ 3 = 3 km']]),
            Fo()],
    's48': [Ti('Before you game, your PC is busy', '😤'),
            Ti('Game Boost freezes the clutter', '❄️'),
            Li('Pick a <span class="grad">level</span>', [['🟢', 'Standard', 'safe'], ['🟠', 'Strong', 'more'], ['🔴', 'Extreme', 'only your game']]),
            Li('Keeps running', [['💬', 'Discord', '✓'], ['🎵', 'Music', '✓'], ['↺', 'After the game', 'all normal']]),
            Cta('SlimManager', 'sm-boost-app')],
    's49': [Ti('How does a 3D printer work?', '🖨️'),
            Nu('It melts plastic at', 200, prefix='~', suffix=' °C'),
            Ti('The nozzle draws one layer', '✏️', 'like a hot glue pen'),
            Nu('Each layer', 0.2, decimals=1, suffix=' mm'),
            Nu('Layers after a few hours', 500, sub='= one solid object'),
            Fo()],
    's50': [Ti('Is a deleted file really gone?', '🗑️'),
            Ti('The space is just marked free', '🏷️'),
            Ti('The data stays until overwritten', '🔍', 'recovery tools can find it'),
            Ti('SSDs: TRIM wipes it soon', '💾'),
            Ti('Selling a drive? Full wipe first', '🧽'),
            Fo('more tech tips')],
    's51': [Ti('File too big to send?', '📸', '8 MB – max 2 MB'),
            Im('Say what it is <span class="grad">for</span>', 'sk-images-app'),
            Vs('Smaller', {'big': '8 MB', 't': 'original stays', 'size': 110}, {'big': '320 KB', 't': 'ready to send', 'size': 110}),
            Cta('SlimKit', 'sk-images-app')],
    's52': [Ti('Why does cold kill your battery?', '❄️'),
            Ti('Cold slows the chemistry down', '🧪'),
            Ti('Not enough power → shuts down', '📴'),
            Ti('Warm again? The charge comes back', '☀️', size=96),
            Ti('Inside pocket in winter', '🧥'),
            Fo()],
    's53': [Ti('Your screen has only 3 colors', '🖥️'),
            Li('Every pixel', [['🔴', 'Red light'], ['🟢', 'Green light'], ['🔵', 'Blue light']]),
            Vs('Mixing', {'big': '🔴+🟢', 't': '= yellow', 'size': 100}, {'big': '🔴🟢🔵', 't': '= white', 'size': 90}),
            Nu('256 × 256 × 256', 16777216, sub='colors', size=150),
            Fo()],
    's54': [Ti('4 free apps for your PC', '🎁', 'no ads · no account'),
            Im('Slim<span class="grad">Sort</span> – photos', **CLEAN),
            Im('Slim<span class="grad">Manager</span> – gaming', 'sm-hero-app'),
            Im('Slim<span class="grad">Kit</span> – folders', 'sk-structure-app'),
            Im('Slim<span class="grad">Click</span> – presenting', 'sc-20-phone-remote', frame='phone')],
}


# ---------------------------------------------------------------- Nur Technik: 5 Themen ersetzt (Nutzer: „Erklärvideos zu technischen Themen“)
def up(title, desc, tags, pinned, caption, ttitle):
    return {'youtube': {'title': title, 'description': desc + '\nFree tools by SlimBit Apps: https://slimbitapps.github.io/\n\n#tech #explained #techfacts', 'tags': tags + ['explained', 'shorts'],
                        'pinned': pinned, 'category': 'SCIENCE_TECHNOLOGY'}, 'tiktok': {'caption': caption, 'title': ttitle, 'ownBrand': False}}


NEW = {
    's26': ('Why-Games-Need-A-GPU', {'t': 1.6, 'title': 'Why games need a <span class="g">graphics card</span>'}, [
        ('Why do games need a graphics card, when your PC already has a processor?', Ti('Why do games need a GPU?', '🎮')),
        ('A 4K screen has more than eight million pixels, and a game redraws all of them up to a hundred times a second.', Nu('Pixels on a 4K screen', 8294400, size=150, sub='redrawn up to 100× per second')),
        ('A processor has a few very smart cores. A graphics card has thousands of small, simple ones.', Vs('Different workers', {'big': '🧠', 't': 'CPU<br>few smart cores'}, {'big': '🐜', 't': 'GPU<br>thousands of small cores'})),
        ('Each small core calculates a few pixels at the same time as all the others. That is why it is so fast.', Ti('All pixels at the same time', '⚡')),
        ('That is also why graphics cards are great for A I, which also needs millions of simple calculations at once.', Ti('Same trick powers AI', '🤖')),
        ('Follow for more tech, explained simply.', Fo('more tech explained'))],
        up('Why games need a graphics card 🎮 #shorts', 'A 4K screen has about 8.3 million pixels, redrawn up to 100 times per second. A CPU has a few smart cores, a GPU has thousands of small ones that calculate many pixels at the same time – the same trick makes GPUs great for AI.',
           ['gpu', 'graphics card', 'cpu vs gpu', 'gaming pc', 'pc explained', 'tech explained'], 'Which graphics card do you have? 👇', 'Why games need a graphics card 🎮 #techtok #pcgaming #explained', 'Why games need a GPU 🎮')),
    's29': ('How-Wireless-Charging-Works', {'t': 1.6, 'title': 'How <span class="g">wireless charging</span> works'}, [
        ('How can a phone charge without a cable?', Ti('Charging without a cable?', '🔋')),
        ('Inside the pad is a coil of wire. Electricity flowing through it creates a changing magnetic field.', Ti('Coil in the pad → magnetic field', '🧲', size=96)),
        ('Your phone has a coil too. The magnetic field makes electricity flow in it, and that charges the battery.', Vs('Two coils', {'big': '🌀', 't': 'pad coil<br>makes the field'}, {'big': '📱', 't': 'phone coil<br>turns it into power'})),
        ('The coils have to line up. That is why charging stops when the phone slips to the side.', Ti('Coils must line up', '🎯')),
        ('Some energy turns into heat, so wireless charging is a bit slower and warmer than a cable.', Vs('Cable vs wireless', {'big': '🔌', 't': 'cable<br>faster, cooler'}, {'big': '〰️', 't': 'wireless<br>easier, warmer'})),
        ('Follow for more tech, explained simply.', Fo('more tech explained'))],
        up('How does wireless charging work? 🔋 #shorts', 'A coil in the charging pad creates a changing magnetic field. A coil in the phone turns it back into electricity. The coils must line up, and some energy becomes heat – so it is a bit slower and warmer than a cable.',
           ['wireless charging', 'qi charging', 'induction', 'how it works', 'smartphone', 'tech explained'], 'Wireless or cable? 👇', 'How wireless charging works 🔋 #techtok #explained #smartphone', 'Wireless charging 🔋')),
    's38': ('How-Face-ID-Works', {'t': 1.6, 'title': 'Why a photo can’t <span class="g">unlock</span> an iPhone'}, [
        ('Why can a photo of your face not unlock an iPhone?', Ti('Can a photo fool Face ID?', '🤳')),
        ('The iPhone projects more than thirty thousand invisible infrared dots onto your face.', Nu('Invisible dots on your face', 30000, prefix='> ', size=170)),
        ('An infrared camera sees how the dots bend, and builds a 3D map of your face.', Ti('A 3D map of your face', '🗺️')),
        ('A photo is flat. It has no depth, so it does not match.', Vs('Photo vs face', {'big': '🖼️', 't': 'flat<br>no depth ❌'}, {'big': '🙂', 't': '3D<br>depth ✓'})),
        ('And because it uses infrared light, it even works in the dark.', Ti('Works in the dark', '🌙')),
        ('Follow for more tech, explained simply.', Fo('more tech explained'))],
        up('Why a photo can’t unlock Face ID 🤳 #shorts', 'Face ID projects more than 30,000 invisible infrared dots and an infrared camera builds a 3D map of your face. A photo is flat, so it doesn’t match – and it works in the dark. (Many Android face unlocks use only the normal camera.)',
           ['face id', 'face unlock', 'iphone', 'infrared', 'biometrics', 'tech explained'], 'Face ID or fingerprint? 👇', 'Why a photo can’t unlock Face ID 🤳 #techtok #iphone #explained', 'Can a photo fool Face ID? 🤳')),
    's42': ('WiFi-Slow-Evening', {'t': 1.6, 'title': 'Why your Wi-Fi is <span class="r">slow</span> at night'}, [
        ('Why is your Wi-Fi slower in the evening?', Ti('Slow Wi-Fi in the evening?', '🐌')),
        ('In the evening, everyone is home, streaming, gaming and scrolling at the same time.', Li('8 pm everywhere', [['📺', 'Streaming'], ['🎮', 'Gaming'], ['📱', 'Scrolling']])),
        ('Your neighbors\' Wi-Fi networks use the same radio channels, and they get in each other\'s way.', Ti('Neighbors on the same channel', '🏢')),
        ('On two point four gigahertz, there are only three channels that do not overlap. In an apartment building, that gets crowded fast.', Nu('Non-overlapping channels on 2.4 GHz', 3, size=260)),
        ('Use five gigahertz if you are close to the router, and a cable for gaming.', Li('Fix it', [['📶', 'Use 5 GHz', 'near router'], ['🔌', 'Cable', 'for gaming']])),
        ('Follow for more tech tips.', Fo('more tech tips'))],
        up('Why your Wi-Fi is slow in the evening 🐌 #shorts', 'In the evening everyone streams and games at the same time, and neighbors’ networks share the same radio channels – 2.4 GHz has only three channels that don’t overlap. Use 5 GHz near the router and a cable for gaming.',
           ['slow wifi', 'wifi channels', '2.4 ghz', '5 ghz', 'router tips', 'internet speed', 'tech tips'], 'Is your Wi-Fi slow in the evening too? 👇', 'Why your Wi-Fi is slow in the evening 🐌 #techtok #wifi #techtips', 'Slow Wi-Fi at night 🐌')),
    's47': ('What-A-VPN-Does', {'t': 1.6, 'title': 'What a <span class="g">VPN</span> really does'}, [
        ('Everyone talks about VPNs. But what does a VPN actually do?', Ti('What does a VPN do?', '🔐')),
        ('It builds an encrypted tunnel from your device to a VPN server.', Ti('An encrypted tunnel', '🚇')),
        ('The Wi-Fi in the café, or your internet provider, only sees scrambled data going to that server.', Vs('Who sees what', {'big': '☕', 't': 'café Wi-Fi<br>only scrambled data'}, {'big': '🌐', 't': 'websites<br>see the server, not you'})),
        ('Websites see the address of the VPN server, not yours.', Ti('Your address stays hidden', '🕶️')),
        ('But it does not make you invisible. If you log in, the website still knows it is you.', Ti('Not invisible: logins still count', '⚠️', size=96)),
        ('Follow for more tech, explained simply.', Fo('more tech explained'))],
        up('What does a VPN actually do? 🔐 #shorts', 'A VPN builds an encrypted tunnel to a VPN server. Public Wi-Fi and your provider only see scrambled data, websites see the server’s address instead of yours. It does not make you invisible – if you log in, the site still knows it’s you.',
           ['vpn', 'what is a vpn', 'privacy', 'encryption', 'public wifi', 'cyber security', 'tech explained'], 'Do you use a VPN? 👇', 'What a VPN really does 🔐 #techtok #privacy #explained', 'What a VPN does 🔐')),
}
for vid, (slug, cover, pairs, upl) in NEW.items():
    SRC[vid] = {**SRC[vid], 'file': f'SlimBit-Short{vid[1:]}-{slug}', 'cover': cover, 'upload': upl, 'scenes': [{'say': a} for a, _ in pairs]}
    S[vid] = [b for _, b in pairs]

# Termine: Metricool (kostenlos) veröffentlicht nur 20 Posts je Kalendermonat, jedes Netzwerk zählt einzeln.
# Je Video 2 Posts (YouTube + TikTok) → höchstens 9 Videos = 18 Posts pro Monat (Puffer). Dezember: 12 schon verbraucht → 3 Videos.
DATES = ['2026-12-29', '2026-12-30', '2026-12-31',
         '2027-01-02', '2027-01-05', '2027-01-09', '2027-01-12', '2027-01-16', '2027-01-19', '2027-01-23', '2027-01-26', '2027-01-30',
         '2027-02-02', '2027-02-05', '2027-02-08', '2027-02-11', '2027-02-14', '2027-02-17', '2027-02-20', '2027-02-23', '2027-02-26',
         '2027-03-01', '2027-03-04', '2027-03-08', '2027-03-11', '2027-03-15', '2027-03-18', '2027-03-22', '2027-03-25', '2027-03-29']
from collections import Counter
assert max(Counter(d[:7] for d in DATES).values()) <= 9 and Counter(d[:7] for d in DATES)['2026-12'] == 3

V = []
for n, (vid, scenes) in enumerate(S.items()):
    src = SRC[vid]
    assert len(scenes) == len(src['scenes']), (vid, len(scenes), len(src['scenes']))
    song = song_for(n)
    up = json.loads(json.dumps(src['upload']))
    up['youtube']['description'] += '\n\n' + credit(song)
    up['tiktok']['caption'] += f' · Music: {NCS[song][0]} [NCS]'
    cov = dict(src['cover'])
    cov['crop'] = [40, 300, 1000, 1000]
    V.append({'id': vid, 'file': src['file'], 'date': DATES[n], 'voice': 'am_puck', 'speed': 1.0, 'music': 'ncs-' + song, 'seed': src['seed'],
              'cover': cov, 'scenes': [{**sc, 'say': s0['say']} for sc, s0 in zip(scenes, src['scenes'])], 'upload': up})
json.dump(V, open(os.path.join(HERE, 'month4.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(V), 'Videos · Musik:', ' | '.join(v['music'][4:] for v in V))
