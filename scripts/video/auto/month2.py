"""Video-Monat 2 (28.12.2026 – 26.01.2027, jeden Tag ein Short): Texte + Szenen + Upload-Texte.
Erzeugt month2.json für make.py.   python3 scripts/video/auto/month2.py
"""
import datetime, json, os

V = []
START = datetime.date(2026, 12, 28)
SITES = {
    'SlimSort': 'https://slimbitapps.github.io/SlimSort/',
    'SlimManager': 'https://slimbitapps.github.io/SlimManager/',
    'SlimKit': 'https://slimbitapps.github.io/SlimKit/',
    'SlimClick': 'https://slimbitapps.github.io/SlimClick/',
}
MUSIC = ['pop', 'house', 'happy', 'lofi', 'epic']


def video(slug, cover, scenes, yt, tiktok, insta, product=None):
    n = len(V)
    num = 25 + n
    V.append({
        'id': f's{num}', 'file': f'SlimBit-Short{num}-{slug}', 'date': str(START + datetime.timedelta(days=n)),
        'music': MUSIC[n % len(MUSIC)], 'seed': num, 'cover': cover, 'scenes': scenes,
        'upload': {
            'youtube': {**yt, 'category': yt.get('category', 'SCIENCE_TECHNOLOGY')},
            'tiktok': {**tiktok, 'ownBrand': bool(product)},
            'instagram': insta,
        },
    })


def desc(text, product=None, tags='#pctips #tech #windows'):
    link = f"Free for Windows & Mac: {SITES[product]}" if product else 'More free tools: https://slimbitapps.github.io/'
    return f"{text}\n{link}\n\n{tags}"


# 1 ---------------------------------------------------------------- SlimSort 2.1 Aufräumen (Werbung)
video('SlimSort-Cleanup', {'t': 2.0, 'title': 'Delete the <span class="g">bad photos</span> first', 'sub': 'SlimSort 2.1 · free'}, [
    {'type': 'title', 'emoji': '🧹', 'text': 'Your camera roll is full of junk', 'sub': 'blurry · duplicates · screenshots', 'say': 'Your photo library is full of photos you will never keep.'},
    {'type': 'photos', 'head': 'Blurry, dark, <span class="grad">screenshots</span>', 'imgs': ['beach-1', 'blur-city-1', 'forest-2', 'screenshot-1', 'mountains-1', 'dark-lake-1', 'sunset-2', 'blur-flowers-2', 'snow-1'],
     'marks': {1: 'Blurry', 3: 'Screenshot', 5: 'Too dark', 7: 'Blurry'}, 'remove': True,
     'say': 'Blurry shots, photos taken in your pocket, screenshots and five copies of the same moment.'},
    {'type': 'image', 'head': 'New in SlimSort <span class="grad">2.1</span>', 'src': 'ss-clean-dialog', 'frame': 'shot', 'w': 900, 'h': 936, 'top': 380, 'say': 'SlimSort 2.1 finds them for you in one place: blurry, too dark, duplicates, nearly identical photos and screenshots.'},
    {'type': 'list', 'head': 'You stay in <span class="grad">control</span>', 'items': [['👀', 'Look first'], ['⚖️', 'Compare similar ones'], ['↩️', 'Undo anything']],
     'say': 'Nothing is deleted automatically. You look first, compare similar ones, and everything can be undone.'},
    {'type': 'cta', 'product': 'SlimSort', 'app': 'ss-clean', 'say': 'SlimSort is free for Windows and Mac. Link in profile.'},
], {'title': 'Clean up your photos in one click 🧹 SlimSort 2.1 #shorts', 'pinned': 'How many screenshots are on your phone right now? 👀',
    'description': desc('SlimSort 2.1 finds blurry, too dark and too bright photos, exact duplicates, nearly identical shots and screenshots. Look first, compare, then move them to the delete folder – everything can be undone. Runs 100% on your computer.', 'SlimSort', '#photography #organization #declutter'),
    'tags': ['SlimSort', 'photo cleaner', 'delete blurry photos', 'duplicate photos', 'remove duplicates', 'screenshots', 'photo organizer', 'declutter', 'free software', 'windows app', 'mac app', 'shorts']},
   {'caption': 'Clean up your camera roll in one click 🧹 SlimSort 2.1 – free (link in bio) #photography #declutter #techtok', 'title': 'Clean up your photos 🧹'},
   {'caption': 'Blurry, duplicates, screenshots – gone 🧹\nSlimSort 2.1 finds them, you decide. Free – link in bio.\n#photography #declutter #organization #photooftheday'}, 'SlimSort')

# 2 ---------------------------------------------------------------- Win + V
video('Win-V-Clipboard', {'t': 2.0, 'title': 'Your PC remembers <span class="g">everything</span> you copy', 'sub': 'Win + V'}, [
    {'type': 'title', 'emoji': '📋', 'text': 'You copied something… and lost it', 'say': 'You copied something important, then copied something else, and it is gone.'},
    {'type': 'keys', 'head': 'Press', 'keys': ['Win', 'V'], 'emoji': '🗂️', 'result': 'Clipboard history', 'say': 'Press Windows and V. That opens your clipboard history.'},
    {'type': 'list', 'head': 'Everything you <span class="grad">copied</span>', 'items': [['📝', 'Text'], ['🖼️', 'Images'], ['📌', 'Pin favourites']],
     'say': 'You see the last things you copied, text and images, and you can pin the ones you use all the time.'},
    {'type': 'settings', 'head': 'First time? <span class="grad">Turn it on</span>', 'title': 'Clipboard', 'rows': [['Clipboard history', ''], ['Sync across devices', 'Off'], ['Clear clipboard data', '']], 'hi': 0, 'toggle': True,
     'say': 'The first time, Windows asks you to turn it on. One click, and it remembers from then on.'},
    {'type': 'follow', 'say': 'Follow for more PC tips.'},
], {'title': 'Lost something you copied? Press Win + V 📋 #shorts', 'pinned': 'Did you know this one? 👇',
    'description': desc('Windows + V opens your clipboard history: the last things you copied, text and images. Pin favourites. The first time you have to turn it on (one click).'),
    'tags': ['windows tips', 'clipboard history', 'win v', 'windows 11', 'windows 10', 'keyboard shortcuts', 'pc tips', 'productivity', 'computer tips', 'shorts']},
   {'caption': 'Your PC remembers what you copied 📋 Press Win + V #pctips #windows #techtok', 'title': 'Win + V 📋'},
   {'caption': 'Copied something and lost it? Press Win + V 📋\nClipboard history – text and images.\n#pctips #windows #productivity #techtips'})

# 3 ---------------------------------------------------------------- Speicher voll
video('Storage-Full', {'t': 2.0, 'title': 'Why your storage is <span class="r">always full</span>', 'sub': 'and how to fix it'}, [
    {'type': 'title', 'emoji': '📦', 'text': 'Storage full. Again.', 'say': 'Storage full. Again. But you did not even take that many photos.'},
    {'type': 'list', 'head': 'What really fills it', 'items': [['📸', 'Burst shots', '× 10'], ['📱', 'Screenshots', '× 500'], ['🌫️', 'Blurry photos', '× 200'], ['🎞️', 'Long videos', '4 GB']],
     'say': 'Burst shots, hundreds of screenshots, blurry photos you never deleted, and long videos.'},
    {'type': 'number', 'head': 'A minute of 4K video', 'value': 400, 'suffix': ' MB', 'sub': 'can take up to', 'say': 'One minute of 4K video can take up to four hundred megabytes.'},
    {'type': 'image', 'head': 'Find the junk <span class="grad">first</span>', 'src': 'ss-clean-dialog', 'frame': 'shot', 'w': 900, 'h': 936, 'top': 380, 'say': 'SlimSort shows you blurry photos, duplicates, screenshots and big videos, so you delete the junk first.'},
    {'type': 'cta', 'product': 'SlimSort', 'app': 'ss-clean', 'say': 'Free for Windows and Mac. Link in profile.'},
], {'title': 'Why your storage is always full 📦 #shorts', 'pinned': 'How full is your storage right now? 👇',
    'description': desc('Burst shots, screenshots, blurry photos and long videos fill your storage. A minute of 4K video can take up to ~400 MB. SlimSort finds the junk so you delete it first.', 'SlimSort', '#storage #photography #declutter'),
    'tags': ['storage full', 'free up space', 'phone storage', 'delete photos', 'duplicate photos', 'screenshots', 'photo organizer', 'SlimSort', 'declutter', 'shorts']},
   {'caption': 'Why your storage is always full 📦 SlimSort finds the junk – free (link in bio) #storage #techtok #declutter', 'title': 'Storage full again? 📦'},
   {'caption': 'Storage full. Again. 📦\nBurst shots, screenshots, blurry photos… SlimSort finds them. Free – link in bio.\n#storage #declutter #photography #techtips'}, 'SlimSort')

# 4 ---------------------------------------------------------------- Game Mode
video('Game-Mode', {'t': 2.0, 'title': 'Check this <span class="g">before</span> you game', 'sub': 'Windows Game Mode'}, [
    {'type': 'title', 'emoji': '🎮', 'text': 'One Windows setting every gamer should check', 'size': 100, 'say': 'One Windows setting every gamer should check.'},
    {'type': 'settings', 'head': 'Settings → Gaming', 'title': 'Gaming', 'rows': [['Game Mode', ''], ['Captures', ''], ['Game Bar', '']], 'hi': 0, 'toggle': True,
     'say': 'Open Settings, then Gaming, then Game Mode, and make sure it is on.'},
    {'type': 'list', 'head': 'What it does', 'items': [['⏸️', 'Fewer background updates'], ['🎯', 'Focus on your game'], ['🔔', 'Fewer interruptions']],
     'say': 'It tells Windows to focus on your game and hold back things like background updates while you play.'},
    {'type': 'title', 'emoji': '✅', 'text': 'Usually on – but check it', 'say': 'On most PCs it is already on. But after updates or tweaks, it is worth a quick check.'},
    {'type': 'follow', 'topic': 'more gaming tips', 'say': 'Follow for more gaming tips.'},
], {'title': 'Check this Windows setting before you game 🎮 #shorts', 'pinned': 'Was Game Mode on for you? 👇',
    'description': desc('Settings → Gaming → Game Mode. It tells Windows to focus on your game and hold back things like background updates while you play. Usually on – worth a quick check.', None, '#pcgaming #gamingsetup #windows'),
    'tags': ['game mode', 'windows game mode', 'pc gaming', 'gaming settings', 'windows 11', 'fps boost', 'gaming tips', 'pc tips', 'gaming setup', 'shorts']},
   {'caption': 'Check this before you game 🎮 Windows Game Mode #pcgaming #gamingsetup #techtok', 'title': 'Game Mode on? 🎮'},
   {'caption': 'One Windows setting every gamer should check 🎮\nSettings → Gaming → Game Mode.\n#pcgaming #gamingsetup #gamingpc #pctips'})

# 5 ---------------------------------------------------------------- EXIF / Standort
video('Photo-Location', {'t': 2.0, 'title': 'Your photo knows <span class="r">where</span> you were', 'sub': 'hidden photo data'}, [
    {'type': 'title', 'emoji': '📍', 'text': 'Your photos know where you were', 'say': 'Your photos know more than you think.'},
    {'type': 'list', 'head': 'Hidden in every photo', 'items': [['📷', 'Camera model'], ['🕒', 'Date and time'], ['⚙️', 'Camera settings'], ['📍', 'Often: GPS location']],
     'say': 'Every photo can store the camera, the exact time, the settings, and often the GPS location.'},
    {'type': 'title', 'emoji': '🏠', 'text': 'Even your home address', 'say': 'If location is on, a photo taken at home can show where you live.'},
    {'type': 'steps', 'head': 'Before you share', 'steps': ['Many apps remove it', 'Original files keep it', 'Remove location first'],
     'say': 'Many social apps remove this data, but sending the original file usually keeps it. Remove the location first.'},
    {'type': 'follow', 'topic': 'more tech facts', 'say': 'Follow for more tech facts.'},
], {'title': 'Your photos know where you were 📍 #shorts', 'pinned': 'Did you know photos store this? 👇',
    'description': desc('Photos store hidden data (EXIF): camera, date and time, settings and often the GPS location. Many social apps remove it, but sending the original file usually keeps it. Remove the location before sharing.', None, '#privacy #tech #photography'),
    'tags': ['exif', 'photo metadata', 'gps location', 'privacy', 'photo privacy', 'tech facts', 'smartphone tips', 'photography', 'online safety', 'shorts']},
   {'caption': 'Your photos know where you were 📍 #privacy #techtok #techfacts', 'title': 'Photos store your location 📍'},
   {'caption': 'Your photos know more than you think 📍\nCamera, time, settings – and often GPS.\n#privacy #tech #photography #techfacts'})

# 6 ---------------------------------------------------------------- Screenshot-Tasten
video('Screenshot-Shortcut', {'t': 2.0, 'title': 'Stop using <span class="r">Print</span>', 'sub': 'the better screenshot'}, [
    {'type': 'title', 'emoji': '✂️', 'text': 'The better way to take screenshots', 'say': 'Still pressing Print and cropping in Paint? There is a better way.'},
    {'type': 'keys', 'head': 'On Windows', 'keys': ['Win', 'Shift', 'S'], 'result': 'Pick any area', 'say': 'On Windows, press Windows, Shift and S, and drag over exactly the part you want.'},
    {'type': 'title', 'emoji': '📋', 'text': 'Copied. Just paste it.', 'say': 'It is copied right away. Just paste it into a chat or a document.'},
    {'type': 'keys', 'head': 'On a Mac', 'keys': ['⌘', 'Shift', '4'], 'result': 'Saved on the desktop', 'say': 'On a Mac, press Command, Shift and four. The screenshot lands on your desktop.'},
    {'type': 'follow', 'say': 'Follow for more PC tips.'},
], {'title': 'Stop pressing Print – take screenshots like this ✂️ #shorts', 'pinned': 'Windows or Mac? 👇',
    'description': desc('Windows: Win + Shift + S → drag over any area, it is copied right away. Mac: Cmd + Shift + 4 → saved on the desktop.'),
    'tags': ['screenshot', 'win shift s', 'snipping tool', 'mac screenshot', 'keyboard shortcuts', 'windows tips', 'mac tips', 'pc tips', 'productivity', 'shorts']},
   {'caption': 'The better way to take screenshots ✂️ Win + Shift + S #pctips #techtok #windows', 'title': 'Better screenshots ✂️'},
   {'caption': 'Stop pressing Print ✂️\nWindows: Win + Shift + S · Mac: Cmd + Shift + 4\n#pctips #windows #mac #techtips'})

# 7 ---------------------------------------------------------------- SlimManager Dashboard (Werbung)
video('SlimManager-Dashboard', {'t': 2.0, 'title': 'Your PC stats <span class="g">on your phone</span>', 'sub': 'SlimManager · free'}, [
    {'type': 'title', 'emoji': '📊', 'text': 'What is your PC really doing?', 'say': 'Ever wondered what your PC is really doing while you game?'},
    {'type': 'image', 'head': 'Everything in <span class="grad">one view</span>', 'src': 'sm-hero-app', 'say': 'SlimManager shows CPU, GPU, RAM and temperatures in one clean dashboard.'},
    {'type': 'image', 'head': 'Live on your <span class="grad">phone</span>', 'src': 'sm-boost-phone', 'frame': 'phone', 'say': 'And you can see it live on your phone, so nothing covers your game.'},
    {'type': 'image', 'head': 'Make it <span class="grad">yours</span>', 'src': 'sm-skins-app', 'say': 'Change the look, choose what you see, and start a Game Boost with one click.'},
    {'type': 'cta', 'product': 'SlimManager', 'app': 'sm-hero-app', 'say': 'SlimManager is free for Windows and Mac. Link in profile.'},
], {'title': 'Your PC stats live on your phone 📊 #shorts', 'pinned': 'What temperature does your CPU hit while gaming? 🌡️',
    'description': desc('SlimManager: CPU, GPU, RAM and temperatures in one dashboard – live on your phone while you game. Custom looks and one-click Game Boost.', 'SlimManager', '#pcgaming #gamingsetup #pcperformance'),
    'tags': ['SlimManager', 'pc monitor', 'cpu temperature', 'gpu temperature', 'task manager', 'pc stats on phone', 'gaming setup', 'pc gaming', 'free software', 'shorts']},
   {'caption': 'Your PC stats live on your phone 📊 SlimManager – free (link in bio) #pcgaming #gamingsetup #techtok', 'title': 'PC stats on your phone 📊'},
   {'caption': 'What is your PC really doing? 📊\nCPU, GPU, RAM, temps – live on your phone. Free – link in bio.\n#pcgaming #gamingsetup #gamingpc #pcbuild'}, 'SlimManager')

# 8 ---------------------------------------------------------------- 5 Tastenkürzel
video('5-Shortcuts', {'t': 2.0, 'title': '5 shortcuts <span class="g">everyone</span> needs', 'sub': 'Windows'}, [
    {'type': 'title', 'emoji': '⌨️', 'text': '5 shortcuts everyone should know', 'say': 'Five shortcuts everyone should know.'},
    {'type': 'keys', 'head': 'Closed a tab by accident?', 'keys': ['Ctrl', 'Shift', 'T'], 'result': 'It comes back', 'say': 'Closed a browser tab by accident? Control, Shift, T brings it back.'},
    {'type': 'keys', 'head': 'Show the desktop', 'keys': ['Win', 'D'], 'say': 'Windows and D shows your desktop instantly.'},
    {'type': 'keys', 'head': 'Program frozen?', 'keys': ['Ctrl', 'Shift', 'Esc'], 'result': 'Task Manager', 'say': 'A program froze? Control, Shift, Escape opens the Task Manager directly.'},
    {'type': 'keys', 'head': 'Leaving your desk?', 'keys': ['Win', 'L'], 'result': 'Locked 🔒', 'say': 'And before you leave your desk, Windows and L locks your PC.'},
    {'type': 'follow', 'say': 'Follow for more PC tips.'},
], {'title': '5 shortcuts everyone should know ⌨️ #shorts', 'pinned': 'Which one did you not know? 👇',
    'description': desc('Ctrl + Shift + T: reopen closed tab · Win + D: desktop · Ctrl + Shift + Esc: Task Manager · Win + L: lock your PC.'),
    'tags': ['keyboard shortcuts', 'windows shortcuts', 'pc tips', 'computer tips', 'productivity', 'windows 11', 'task manager', 'browser tips', 'tech tips', 'shorts']},
   {'caption': '5 shortcuts everyone should know ⌨️ #pctips #windows #techtok', 'title': '5 shortcuts ⌨️'},
   {'caption': '5 shortcuts everyone should know ⌨️\nCtrl+Shift+T · Win+D · Ctrl+Shift+Esc · Win+L\n#pctips #windows #productivity #techtips'})

# 9 ---------------------------------------------------------------- Ping vs FPS vs Hz
video('Ping-FPS-Hz', {'t': 2.0, 'title': 'Ping, FPS, Hz – <span class="g">explained</span>', 'sub': 'in 30 seconds'}, [
    {'type': 'title', 'emoji': '🤔', 'text': 'Ping, FPS, Hz. What is the difference?', 'size': 100, 'say': 'Ping, F P S, Hertz. Three numbers, three different things.'},
    {'type': 'number', 'head': '🌐 Ping', 'value': 25, 'suffix': ' ms', 'sub': 'to the server and back', 'say': 'Ping is how long your connection needs to the game server and back. Lower is better.'},
    {'type': 'number', 'head': '🖥️ FPS', 'value': 144, 'sub': 'pictures your PC makes per second', 'say': 'F P S is how many pictures your PC creates every second.'},
    {'type': 'number', 'head': '📺 Hz', 'value': 144, 'suffix': ' Hz', 'sub': 'how often your monitor refreshes', 'say': 'Hertz is how often your monitor can show a new picture every second.'},
    {'type': 'title', 'emoji': '🎯', 'text': 'Low ping. FPS that match your Hz.', 'say': 'So aim for low ping, and F P S that reach your monitor\'s Hertz.'},
    {'type': 'follow', 'topic': 'more gaming tips', 'say': 'Follow for more gaming tips.'},
], {'title': 'Ping vs FPS vs Hz – explained in 30 seconds 🎯 #shorts', 'pinned': 'What is your average ping? 👇',
    'description': desc('Ping: time to the server and back (ms). FPS: pictures your PC renders per second. Hz: how often your monitor refreshes per second. Aim for low ping and FPS that reach your Hz.', None, '#pcgaming #fps #gamingsetup'),
    'tags': ['ping', 'fps', 'hz', 'refresh rate', 'ping vs fps', 'gaming explained', 'pc gaming', 'gaming monitor', 'gaming tips', 'shorts']},
   {'caption': 'Ping vs FPS vs Hz explained 🎯 #pcgaming #techtok #gamingsetup', 'title': 'Ping vs FPS vs Hz 🎯'},
   {'caption': 'Ping, FPS, Hz – what is the difference? 🎯\n#pcgaming #fps #gamingsetup #esports'})

# 10 --------------------------------------------------------------- Viele Dateien umbenennen
video('Rename-Files', {'t': 2.0, 'title': 'Rename 100 files <span class="g">in 1 second</span>', 'sub': 'no app needed'}, [
    {'type': 'title', 'emoji': '🗂️', 'text': 'Rename 100 files at once', 'say': 'You can rename a hundred files at once, without any app.'},
    {'type': 'steps', 'head': 'In File Explorer', 'steps': ['Select all files', 'Press F2', 'Type one name', 'Press Enter'],
     'say': 'In File Explorer, select all the files, press F 2, type one name and press Enter.'},
    {'type': 'list', 'head': 'Windows numbers them', 'items': [['🖼️', 'Holiday (1).jpg'], ['🖼️', 'Holiday (2).jpg'], ['🖼️', 'Holiday (3).jpg']],
     'say': 'Windows numbers them for you. Holiday one, Holiday two, Holiday three.'},
    {'type': 'keys', 'head': 'Wrong name?', 'keys': ['Ctrl', 'Z'], 'result': 'Undone', 'say': 'Wrong name? Control and Z undoes it.'},
    {'type': 'follow', 'say': 'Follow for more PC tips.'},
], {'title': 'Rename 100 files at once – no app needed 🗂️ #shorts', 'pinned': 'Did you know F2 does this? 👇',
    'description': desc('File Explorer: select all files → F2 → type one name → Enter. Windows numbers them: Holiday (1), Holiday (2) … Ctrl + Z undoes it.'),
    'tags': ['rename files', 'batch rename', 'file explorer', 'windows tips', 'f2', 'pc tips', 'productivity', 'computer tips', 'windows 11', 'shorts']},
   {'caption': 'Rename 100 files at once 🗂️ select → F2 → Enter #pctips #windows #techtok', 'title': 'Rename 100 files 🗂️'},
   {'caption': 'Rename 100 files at once – no app 🗂️\nSelect → F2 → name → Enter.\n#pctips #windows #productivity #techtips'})

# 11 --------------------------------------------------------------- SlimSort Diashow (Werbung)
video('SlimSort-Slideshow', {'t': 2.0, 'title': 'Sort photos <span class="g">while you relax</span>', 'sub': 'SlimSort 2.1'}, [
    {'type': 'title', 'emoji': '🛋️', 'text': 'Sorting photos, but relaxed', 'say': 'Sorting photos does not have to feel like work.'},
    {'type': 'keys', 'head': 'Press', 'keys': ['P'], 'result': 'Slideshow starts', 'say': 'In SlimSort, press P and your photos play as a slideshow.'},
    {'type': 'image', 'head': 'Lean back and <span class="grad">watch</span>', 'src': 'ss-slideshow', 'say': 'Lean back and watch. Choose how many seconds each photo stays.'},
    {'type': 'keys', 'head': 'See a keeper?', 'combos': [['1'], ['2'], ['3']], 'result': 'Sorted into a folder', 'say': 'See a photo you love? Press its number, and it moves into the right folder. The show keeps going.'},
    {'type': 'cta', 'product': 'SlimSort', 'app': 'ss-slideshow', 'say': 'SlimSort is free for Windows and Mac. Link in profile.'},
], {'title': 'Sort your photos while you relax 🛋️ #shorts', 'pinned': 'How many unsorted photos do you have? 👇',
    'description': desc('New in SlimSort 2.1: press P for a slideshow. Choose the speed, press a number to sort the photo into a folder – the show keeps going.', 'SlimSort', '#photography #organization #slideshow'),
    'tags': ['SlimSort', 'slideshow', 'photo organizer', 'sort photos', 'photo sorting', 'free software', 'windows app', 'mac app', 'productivity', 'shorts']},
   {'caption': 'Sort your photos while you relax 🛋️ SlimSort – free (link in bio) #photography #organization #techtok', 'title': 'Relaxed photo sorting 🛋️'},
   {'caption': 'Sorting photos, but relaxed 🛋️\nPress P for a slideshow, a number to sort. Free – link in bio.\n#photography #organization #photooftheday #techtips'}, 'SlimSort')

# 12 --------------------------------------------------------------- SSD voll = langsam
video('SSD-Full-Slow', {'t': 2.0, 'title': 'A full SSD gets <span class="r">slower</span>', 'sub': 'keep this much free'}, [
    {'type': 'title', 'emoji': '💾', 'text': 'Your SSD gets slower when it is full', 'say': 'Your SSD can get slower when it is almost full.'},
    {'type': 'title', 'emoji': '🧩', 'text': 'It needs free space to work', 'say': 'SSDs need free space to move data around and to write quickly.'},
    {'type': 'bars', 'head': 'Keep space free', 'bars': [['Almost full', 97, 'linear-gradient(90deg,#ff6b6b,#ff9b6b)', ' %'], ['Healthy', 80, 'linear-gradient(90deg,#2fbf71,#3ee089)', ' %']], 'max': 100,
     'say': 'A good rule: keep about ten to twenty percent of your SSD free.'},
    {'type': 'list', 'head': 'Quick wins', 'items': [['🗑️', 'Empty the recycle bin'], ['🎞️', 'Move big videos'], ['📸', 'Delete blurry photos']],
     'say': 'Quick wins: empty the recycle bin, move big videos, and delete blurry photos and duplicates.'},
    {'type': 'follow', 'say': 'Follow for more PC tips.'},
], {'title': 'Why a full SSD gets slower 💾 #shorts', 'pinned': 'How full is your SSD? 👇',
    'description': desc('SSDs need free space to move data around and write quickly – many get slower when almost full. Rule of thumb: keep about 10–20 % free.'),
    'tags': ['ssd', 'ssd slow', 'ssd full', 'free up space', 'pc performance', 'pc tips', 'storage', 'nvme', 'computer tips', 'shorts']},
   {'caption': 'Your SSD gets slower when it is full 💾 keep 10–20% free #pctips #techtok #pcbuild', 'title': 'Full SSD = slow? 💾'},
   {'caption': 'A full SSD can get slower 💾\nKeep about 10–20 % free.\n#pctips #pcbuild #tech #techtips'})

# 13 --------------------------------------------------------------- Autostart
video('Startup-Apps', {'t': 2.0, 'title': 'PC slow at <span class="r">startup?</span>', 'sub': 'do this'}, [
    {'type': 'title', 'emoji': '🐢', 'text': 'Your PC takes forever to start?', 'say': 'Your PC takes forever to start? It might not be your PC.'},
    {'type': 'title', 'emoji': '🚀', 'text': 'Lots of apps start with Windows', 'say': 'Lots of apps quietly start with Windows, even ones you rarely use.'},
    {'type': 'keys', 'head': 'Open Task Manager', 'keys': ['Ctrl', 'Shift', 'Esc'], 'say': 'Open the Task Manager with Control, Shift, Escape.'},
    {'type': 'settings', 'head': 'Startup apps', 'title': 'Startup apps', 'rows': [['Chat app', 'Enabled'], ['Game launcher', 'Enabled'], ['Cloud sync', 'Enabled'], ['Updater', 'Enabled']], 'hi': 1, 'set': 'Disabled',
     'say': 'Go to Startup apps, right click what you do not need right away, and choose Disable.'},
    {'type': 'title', 'emoji': '✅', 'text': 'The apps still work', 'say': 'The apps still work. They just do not start on their own anymore.'},
    {'type': 'follow', 'say': 'Follow for more PC tips.'},
], {'title': 'PC slow at startup? Do this 🐢 #shorts', 'pinned': 'How many startup apps did you find? 👇',
    'description': desc('Ctrl + Shift + Esc → Startup apps → right-click what you don’t need right away → Disable. The apps still work, they just don’t start by themselves.'),
    'tags': ['slow startup', 'startup apps', 'task manager', 'windows tips', 'speed up pc', 'pc tips', 'boot time', 'windows 11', 'computer tips', 'shorts']},
   {'caption': 'PC slow at startup? Do this 🐢 #pctips #windows #techtok', 'title': 'Slow startup fix 🐢'},
   {'caption': 'PC takes forever to start? 🐢\nTask Manager → Startup apps → Disable.\n#pctips #windows #techtips #pcperformance'})

# 14 --------------------------------------------------------------- SlimKit Ordnerstruktur (Werbung)
video('SlimKit-New-Year', {'t': 2.0, 'title': '2026 folders → <span class="g">2027</span>', 'sub': 'in one click'}, [
    {'type': 'title', 'emoji': '📁', 'text': 'New year, same folders?', 'say': 'New year, same folders? Do not build them again by hand.'},
    {'type': 'list', 'head': 'Your 2026 folders', 'items': [['📁', 'School'], ['📁', 'Holidays'], ['📁', 'Projects'], ['📁', 'Invoices']],
     'say': 'You spent a year building the perfect folder structure.'},
    {'type': 'image', 'head': 'Copy the <span class="grad">structure</span>', 'src': 'sk-structure-app', 'say': 'SlimKit copies the whole structure, only the folders, without any files.'},
    {'type': 'title', 'emoji': '✨', 'text': 'It even updates the year', 'say': 'It even changes the year in the name for you. Twenty twenty six becomes twenty twenty seven.'},
    {'type': 'cta', 'product': 'SlimKit', 'app': 'sk-structure-app', 'say': 'SlimKit is free for Windows and Mac. Link in profile.'},
], {'title': 'Copy your folder structure for the new year 📁 #shorts', 'pinned': 'How many folders do you have? 😅',
    'description': desc('SlimKit copies a folder structure without the files – and updates the year in the name: “Photos 2026” becomes “Photos 2027”.', 'SlimKit', '#productivity #organization #newyear'),
    'tags': ['SlimKit', 'folder structure', 'copy folders', 'new year', 'organization', 'productivity', 'file management', 'free software', 'windows app', 'shorts']},
   {'caption': 'New year, same folders 📁 SlimKit copies the structure – free (link in bio) #productivity #organization #techtok', 'title': 'Folders for 2027 📁'},
   {'caption': 'New year, same folders? 📁\nSlimKit copies the structure – without files. Free – link in bio.\n#productivity #organization #newyear #techtips'}, 'SlimKit')

# 15 --------------------------------------------------------------- RAM erklärt
video('RAM-Explained', {'t': 2.0, 'title': 'What does RAM <span class="g">actually</span> do?', 'sub': 'explained simply'}, [
    {'type': 'title', 'emoji': '🧠', 'text': 'What does RAM actually do?', 'say': 'What does RAM actually do? Imagine a desk.'},
    {'type': 'vs', 'head': 'Desk vs shelf', 'left': {'big': '📚', 't': 'SSD = the shelf<br>lots of space, slower'}, 'right': {'big': '🗒️', 't': 'RAM = the desk<br>small, super fast'},
     'say': 'Your SSD is the shelf. It holds everything, but it is slower. RAM is your desk. Small, but super fast.'},
    {'type': 'title', 'emoji': '🗂️', 'text': 'Open apps lie on the desk', 'say': 'Every app you open lies on the desk, so the PC can reach it instantly.'},
    {'type': 'title', 'emoji': '🐌', 'text': 'Desk full? It uses the shelf', 'say': 'When the desk is full, the PC has to use the shelf, and everything feels slow.'},
    {'type': 'follow', 'topic': 'more tech explained', 'say': 'Follow for more tech, explained simply.'},
], {'title': 'What does RAM actually do? 🧠 Explained simply #shorts', 'pinned': 'How much RAM do you have? 👇',
    'description': desc('RAM is your desk, the SSD is the shelf. Open apps lie on the desk so the PC can reach them instantly. When the desk is full, the PC has to use the shelf – and everything feels slow.', None, '#tech #pcbuild #techexplained'),
    'tags': ['ram', 'what is ram', 'ram explained', 'memory', 'ssd', 'pc explained', 'tech explained', 'pc build', 'computer basics', 'shorts']},
   {'caption': 'What does RAM actually do? 🧠 #techtok #techexplained #pcbuild', 'title': 'RAM explained 🧠'},
   {'caption': 'What does RAM actually do? 🧠\nRAM = desk, SSD = shelf.\n#tech #pcbuild #techexplained #techfacts'})

# 16 --------------------------------------------------------------- Mac Spotlight
video('Mac-Spotlight', {'t': 2.0, 'title': 'The <span class="g">hidden calculator</span> on your Mac', 'sub': 'Spotlight'}, [
    {'type': 'title', 'emoji': '🍎', 'text': 'Your Mac has a hidden calculator', 'say': 'Your Mac has a calculator you never open.'},
    {'type': 'keys', 'head': 'Press', 'keys': ['⌘', 'Space'], 'result': 'Spotlight', 'say': 'Press Command and Space to open Spotlight.'},
    {'type': 'list', 'head': 'Just type it', 'items': [['🧮', '128 × 7', '= 896'], ['📏', '5 km in miles', '≈ 3.1'], ['🌡️', '30 °C in °F', '= 86']],
     'say': 'Type a calculation or a conversion, like five kilometers in miles, and the answer appears right away.'},
    {'type': 'title', 'emoji': '🚀', 'text': 'Also opens apps and files', 'say': 'It also opens apps and finds files faster than clicking around.'},
    {'type': 'follow', 'topic': 'more Mac tips', 'say': 'Follow for more tips.'},
], {'title': 'The hidden calculator on your Mac 🍎 #shorts', 'pinned': 'Mac or Windows? 👇',
    'description': desc('Cmd + Space opens Spotlight. Type calculations or conversions (5 km in miles, 30 °C in °F) and the answer appears instantly. It also opens apps and finds files.', None, '#mac #macos #techtips'),
    'tags': ['mac tips', 'spotlight', 'macos', 'mac shortcuts', 'cmd space', 'calculator', 'unit conversion', 'apple', 'productivity', 'shorts']},
   {'caption': 'The hidden calculator on your Mac 🍎 Cmd + Space #mactips #techtok #apple', 'title': 'Mac hidden calculator 🍎'},
   {'caption': 'Your Mac has a hidden calculator 🍎\nCmd + Space → type it.\n#mac #macos #apple #techtips'})

# 17 --------------------------------------------------------------- Warum Fotos unscharf werden
video('Why-Blurry', {'t': 2.0, 'title': 'Why your photos get <span class="r">blurry</span>', 'sub': 'and how to fix it'}, [
    {'type': 'title', 'emoji': '🌫️', 'text': 'Why are so many photos blurry?', 'say': 'Why do so many photos come out blurry?'},
    {'type': 'title', 'emoji': '🌙', 'text': 'Less light = longer exposure', 'say': 'In low light, the camera keeps the shutter open longer to catch enough light.'},
    {'type': 'vs', 'head': 'Shaky hands', 'left': {'big': '🌫️', 't': 'Moving while<br>the shutter is open'}, 'right': {'big': '📸', 't': 'Hold still<br>and brace your arms'},
     'say': 'If your hands move during that time, the photo blurs. Hold still and brace your arms.'},
    {'type': 'steps', 'head': 'Sharper photos', 'steps': ['Tap to focus', 'Use more light', 'Take two shots'], 'say': 'Tap to focus, find more light, and take two shots instead of one.'},
    {'type': 'image', 'head': 'Find the blurry ones', 'src': 'ss-clean-dialog', 'frame': 'shot', 'w': 900, 'h': 936, 'top': 380, 'say': 'And to find the blurry ones you already have, SlimSort shows them in one list. Link in profile.'},
], {'title': 'Why your photos get blurry 🌫️ #shorts', 'pinned': 'Do you take two shots too? 📸',
    'description': desc('In low light the shutter stays open longer – if your hands move, the photo blurs. Tap to focus, use more light, brace your arms, take two shots. SlimSort finds the blurry ones you already have.', 'SlimSort', '#photography #phonephotography #phototips'),
    'tags': ['blurry photos', 'photo tips', 'phone photography', 'shutter speed', 'low light', 'sharp photos', 'photography basics', 'SlimSort', 'camera tips', 'shorts']},
   {'caption': 'Why your photos get blurry 🌫️ #phototips #photography #techtok', 'title': 'Why photos get blurry 🌫️'},
   {'caption': 'Why do so many photos come out blurry? 🌫️\nLow light + shaky hands. Here is the fix.\n#photography #phototips #phonephotography #mobilephotography'}, 'SlimSort')

# 18 --------------------------------------------------------------- FPS-Limit
video('FPS-Cap', {'t': 2.0, 'title': 'Cap your FPS – <span class="g">here is why</span>', 'sub': 'G-Sync / FreeSync'}, [
    {'type': 'title', 'emoji': '🎯', 'text': 'More FPS is not always better', 'say': 'More F P S is not always better.'},
    {'type': 'title', 'emoji': '📺', 'text': 'Above your Hz? Tearing or lag', 'say': 'When your F P S go above what your monitor can show, you get tearing, or extra lag with V Sync.'},
    {'type': 'number', 'head': '144 Hz monitor?', 'value': 141, 'suffix': ' FPS', 'sub': 'cap it a little below', 'say': 'With G Sync or FreeSync, many players cap their F P S a few frames below the refresh rate. For example one hundred forty one on a one hundred forty four Hertz screen.'},
    {'type': 'list', 'head': 'The result', 'items': [['✅', 'No tearing'], ['⚡', 'Low input lag'], ['❄️', 'Cooler, quieter PC']],
     'say': 'The result: no tearing, low input lag, and a cooler, quieter PC.'},
    {'type': 'follow', 'topic': 'more gaming tips', 'say': 'Follow for more gaming tips.'},
], {'title': 'Why you should cap your FPS 🎯 #shorts', 'pinned': 'Do you cap your FPS? 👇',
    'description': desc('Above your monitor’s refresh rate you get tearing (or extra lag with V-Sync). With G-Sync/FreeSync many players cap FPS a few frames below the refresh rate, e.g. 141 on 144 Hz: no tearing, low input lag, cooler PC.', None, '#pcgaming #fps #gamingsetup'),
    'tags': ['fps cap', 'fps limit', 'g-sync', 'freesync', 'input lag', 'screen tearing', 'pc gaming', 'gaming settings', 'gaming tips', 'shorts']},
   {'caption': 'Why you should cap your FPS 🎯 #pcgaming #gamingsetup #techtok', 'title': 'Cap your FPS? 🎯'},
   {'caption': 'More FPS is not always better 🎯\nCap a few frames below your Hz with G-Sync/FreeSync.\n#pcgaming #fps #gamingsetup #esports'})

# 19 --------------------------------------------------------------- 3-2-1-Backup
video('Backup-3-2-1', {'t': 2.0, 'title': 'The <span class="g">3-2-1</span> backup rule', 'sub': 'never lose photos'}, [
    {'type': 'title', 'emoji': '💥', 'text': 'One broken drive. All photos gone.', 'say': 'One broken drive, and years of photos are gone.'},
    {'type': 'number', 'head': '3 copies', 'value': 3, 'size': 300, 'sub': 'of everything important', 'say': 'Remember three, two, one. Keep three copies of everything important.'},
    {'type': 'number', 'head': '2 different places', 'value': 2, 'size': 300, 'sub': 'e.g. PC + external drive', 'say': 'On two different kinds of storage, for example your PC and an external drive.'},
    {'type': 'number', 'head': '1 somewhere else', 'value': 1, 'size': 300, 'sub': 'cloud or at a friend\'s home', 'say': 'And one copy somewhere else, like the cloud, or at a friend\'s home.'},
    {'type': 'follow', 'topic': 'more tech tips', 'say': 'Follow for more tech tips.'},
], {'title': 'The 3-2-1 backup rule – never lose your photos 💾 #shorts', 'pinned': 'Where are your backups? 👇',
    'description': desc('3 copies of everything important, on 2 different kinds of storage (e.g. PC + external drive), 1 copy somewhere else (cloud or a friend’s home).', None, '#backup #photography #tech'),
    'tags': ['3-2-1 backup', 'backup', 'data backup', 'photo backup', 'external drive', 'cloud backup', 'data loss', 'tech tips', 'pc tips', 'shorts']},
   {'caption': 'The 3-2-1 backup rule 💾 never lose your photos #techtok #backup #pctips', 'title': '3-2-1 backup 💾'},
   {'caption': 'One broken drive. All photos gone. 💥\nRemember 3-2-1.\n#backup #photography #tech #techtips'})

# 20 --------------------------------------------------------------- SlimClick (Werbung)
video('SlimClick-Presenter', {'t': 2.0, 'title': 'Present like a <span class="g">pro</span>', 'sub': 'with your phone'}, [
    {'type': 'title', 'emoji': '🎤', 'text': 'Presenting soon?', 'say': 'Presenting soon? Leave the laptop on the table.'},
    {'type': 'image', 'head': 'Your phone is the <span class="grad">remote</span>', 'src': 'sc-20-phone-remote', 'frame': 'phone', 'say': 'With SlimClick, your phone becomes the remote. Next slide, back, right from your hand.'},
    {'type': 'image', 'head': 'Laser & <span class="grad">spotlight</span>', 'src': 'sc-22-phone-laser', 'frame': 'phone', 'say': 'Point with a laser, highlight with a spotlight, or turn the screen black when you talk.'},
    {'type': 'image', 'head': 'A timer only <span class="grad">you</span> see', 'src': 'sc-24-phone-timer', 'frame': 'phone', 'say': 'And a timer only you can see. Just scan the QR code, no app needed.'},
    {'type': 'cta', 'product': 'SlimClick', 'app': 'sc-10-home-qr', 'say': 'SlimClick is free for Windows and Mac. Link in profile.'},
], {'title': 'Present like a pro – with your phone 🎤 #shorts', 'pinned': 'What do you present next? 👇',
    'description': desc('SlimClick turns your phone into a presentation remote: next/back, laser, spotlight, black screen and a timer only you see. Scan the QR code – no app needed.', 'SlimClick', '#presentation #school #studytips'),
    'tags': ['SlimClick', 'presentation remote', 'phone as clicker', 'powerpoint', 'presentation tips', 'laser pointer', 'school', 'students', 'free software', 'shorts'], 'category': 'EDUCATION'},
   {'caption': 'Present like a pro – with your phone 🎤 SlimClick – free (link in bio) #presentation #studytok #school', 'title': 'Phone = presenter 🎤'},
   {'caption': 'Presenting soon? 🎤\nYour phone is the remote: laser, spotlight, timer. Free – link in bio.\n#presentation #school #studytips #student'}, 'SlimClick')

# 21 --------------------------------------------------------------- Speicheroptimierung
video('Storage-Sense', {'t': 2.0, 'title': 'Let Windows <span class="g">clean itself</span>', 'sub': 'Storage Sense'}, [
    {'type': 'title', 'emoji': '🧽', 'text': 'Let Windows clean up by itself', 'say': 'Let Windows clean up by itself.'},
    {'type': 'settings', 'head': 'Settings → System → Storage', 'title': 'Storage', 'rows': [['Storage Sense', ''], ['Cleanup recommendations', ''], ['Temporary files', '']], 'hi': 0, 'toggle': True,
     'say': 'Open Settings, System, Storage, and turn on Storage Sense.'},
    {'type': 'list', 'head': 'It removes', 'items': [['🗃️', 'Temporary files'], ['🗑️', 'Old recycle bin items'], ['⬇️', 'Optional: old downloads']],
     'say': 'It removes temporary files and old items in the recycle bin. Old downloads only if you choose.'},
    {'type': 'title', 'emoji': '⚙️', 'text': 'You choose how often', 'say': 'You choose how often it runs, and what it is allowed to delete.'},
    {'type': 'follow', 'say': 'Follow for more PC tips.'},
], {'title': 'Let Windows clean up by itself 🧽 #shorts', 'pinned': 'How much space did it free? 👇',
    'description': desc('Settings → System → Storage → Storage Sense. Removes temporary files and old recycle bin items automatically – old downloads only if you choose. You decide how often.'),
    'tags': ['storage sense', 'free up space', 'windows tips', 'disk cleanup', 'temporary files', 'windows 11', 'pc tips', 'speed up pc', 'computer tips', 'shorts']},
   {'caption': 'Let Windows clean up by itself 🧽 Storage Sense #pctips #windows #techtok', 'title': 'Auto clean Windows 🧽'},
   {'caption': 'Let Windows clean up by itself 🧽\nSettings → System → Storage → Storage Sense.\n#pctips #windows #techtips #storage'})

# 22 --------------------------------------------------------------- Wie groß sind Fotos
video('Photo-Size', {'t': 2.0, 'title': 'How much space do <span class="g">1,000 photos</span> take?', 'sub': 'the real math'}, [
    {'type': 'title', 'emoji': '📸', 'text': 'How much space do your photos take?', 'say': 'How much space do your photos actually take?'},
    {'type': 'number', 'head': 'One phone photo', 'value': 3, 'suffix': ' MB', 'sub': 'about, as JPEG', 'say': 'A normal phone photo is about three megabytes.'},
    {'type': 'number', 'head': '1,000 photos', 'value': 3, 'suffix': ' GB', 'sub': 'about', 'say': 'So a thousand photos are about three gigabytes.'},
    {'type': 'bars', 'head': 'Per year (example)', 'bars': [['📸 3,000 photos', 9, None, ' GB'], ['🎞️ 30 min 4K video', 12, 'linear-gradient(90deg,#ff6b6b,#ff9b6b)', ' GB']], 'max': 12,
     'say': 'But half an hour of 4K video can take more than all your photos together.'},
    {'type': 'follow', 'topic': 'more tech facts', 'say': 'Follow for more tech facts.'},
], {'title': 'How much space do 1,000 photos take? 📸 #shorts', 'pinned': 'How many photos are on your phone? 👇',
    'description': desc('A phone photo (JPEG) is about 3 MB, so 1,000 photos ≈ 3 GB. Half an hour of 4K video can take more than all your photos together.', None, '#photography #storage #techfacts'),
    'tags': ['photo size', 'storage', 'how many gb', 'phone storage', '4k video size', 'tech facts', 'photography', 'free up space', 'smartphone', 'shorts']},
   {'caption': 'How much space do 1,000 photos take? 📸 #techfacts #techtok #storage', 'title': '1,000 photos = ? GB 📸'},
   {'caption': 'How much space do 1,000 photos take? 📸\nAbout 3 GB. 4K video is the real problem.\n#photography #storage #techfacts #tech'})

# 23 --------------------------------------------------------------- WLAN 2,4 vs 5 GHz
video('WiFi-2-4-vs-5', {'t': 2.0, 'title': '2.4 or 5 GHz <span class="g">Wi-Fi?</span>', 'sub': 'pick the right one'}, [
    {'type': 'title', 'emoji': '📶', 'text': '2.4 or 5 GHz. Which one?', 'say': 'Your Wi-Fi shows two networks. Two point four and five gigahertz. Which one should you use?'},
    {'type': 'vs', 'head': 'The difference', 'left': {'big': '2.4', 't': 'longer range<br>through walls<br>slower'}, 'right': {'big': '5', 't': 'much faster<br>shorter range'},
     'say': 'Two point four reaches further and goes through walls better, but it is slower. Five gigahertz is much faster, but has a shorter range.'},
    {'type': 'list', 'head': 'Simple rule', 'items': [['🎮', 'Near the router', '5 GHz'], ['🛏️', 'Far away, many walls', '2.4 GHz'], ['🔌', 'Gaming PC', 'cable!']],
     'say': 'Near the router, use five. Far away, use two point four. And for a gaming PC, a cable beats both.'},
    {'type': 'follow', 'topic': 'more tech tips', 'say': 'Follow for more tech tips.'},
], {'title': '2.4 GHz or 5 GHz Wi-Fi? 📶 #shorts', 'pinned': '2.4 or 5 – which one do you use? 👇',
    'description': desc('2.4 GHz: longer range, better through walls, slower. 5 GHz: much faster, shorter range. Near the router use 5 GHz, far away 2.4 GHz – and for gaming a cable beats both.', None, '#wifi #tech #gamingsetup'),
    'tags': ['wifi', '2.4 vs 5 ghz', '5ghz', 'router', 'internet speed', 'wifi tips', 'gaming internet', 'tech tips', 'home network', 'shorts']},
   {'caption': '2.4 GHz or 5 GHz? 📶 #wifi #techtok #techtips', 'title': '2.4 vs 5 GHz 📶'},
   {'caption': '2.4 or 5 GHz Wi-Fi? 📶\nNear the router: 5. Far away: 2.4. Gaming: cable.\n#wifi #tech #techtips #gamingsetup'})

# 24 --------------------------------------------------------------- SlimManager Boost-Stärke (Werbung)
video('SlimManager-Boost-Levels', {'t': 2.0, 'title': 'Game Boost – now in <span class="g">3 levels</span>', 'sub': 'SlimManager'}, [
    {'type': 'title', 'emoji': '⚡', 'text': 'How much should your game get?', 'say': 'How much power should your game get?'},
    {'type': 'list', 'head': 'Game Boost <span class="grad">strength</span>', 'items': [['🟢', 'Standard', 'safe'], ['🟠', 'Strong', 'more'], ['🔴', 'Extreme', 'max']],
     'say': 'SlimManager\'s Game Boost now has three levels. Standard, Strong and Extreme.'},
    {'type': 'image', 'head': 'Extreme: only your <span class="grad">game</span>', 'src': 'sm-boost-app', 'say': 'Extreme freezes everything except your game. Your exceptions, like Discord or music, keep running.'},
    {'type': 'image', 'head': 'Unfreeze <span class="grad">any app</span>', 'src': 'sm-keep-app', 'say': 'Need an app back? Unfreeze it with one click. After the game, everything returns to normal.'},
    {'type': 'cta', 'product': 'SlimManager', 'app': 'sm-boost-app', 'say': 'SlimManager is free for Windows and Mac. Link in profile.'},
], {'title': 'Game Boost now has 3 levels ⚡ SlimManager #shorts', 'pinned': 'Standard, Strong or Extreme? 👇',
    'description': desc('SlimManager Game Boost: Standard (only known background clutter), Strong and Extreme (everything except your game is frozen – your “Never touch” apps keep running). Unfreeze any app with one click; everything returns to normal afterwards.', 'SlimManager', '#pcgaming #gamingsetup #pcperformance'),
    'tags': ['SlimManager', 'game boost', 'game booster', 'pc performance', 'gaming pc', 'background apps', 'fps boost', 'gaming setup', 'free software', 'shorts']},
   {'caption': 'Game Boost now has 3 levels ⚡ SlimManager – free (link in bio) #pcgaming #gamingsetup #techtok', 'title': 'Game Boost: 3 levels ⚡'},
   {'caption': 'How much power should your game get? ⚡\nStandard, Strong or Extreme. Free – link in bio.\n#pcgaming #gamingsetup #gamingpc #pcperformance'}, 'SlimManager')

# 25 --------------------------------------------------------------- Ctrl+Shift+V
video('Paste-Plain-Text', {'t': 2.0, 'title': 'Paste <span class="g">without</span> the weird formatting', 'sub': 'Ctrl + Shift + V'}, [
    {'type': 'title', 'emoji': '😤', 'text': 'You paste text and it looks weird', 'say': 'You copy text from a website, paste it, and it brings the wrong font, size and color.'},
    {'type': 'keys', 'head': 'Paste like this', 'keys': ['Ctrl', 'Shift', 'V'], 'result': 'Just the text', 'say': 'Paste with Control, Shift and V instead. You get just the text.'},
    {'type': 'list', 'head': 'Works in', 'items': [['🌐', 'Most browsers'], ['📄', 'Google Docs'], ['💬', 'Many chat apps']],
     'say': 'It works in most browsers, in Google Docs and in many other apps.'},
    {'type': 'keys', 'head': 'On a Mac', 'keys': ['⌘', 'Shift', '⌥', 'V'], 'say': 'On a Mac, it is often Command, Shift, Option and V.'},
    {'type': 'follow', 'say': 'Follow for more PC tips.'},
], {'title': 'Paste without the weird formatting 📋 #shorts', 'pinned': 'Did you know this one? 👇',
    'description': desc('Ctrl + Shift + V pastes plain text – no wrong font, size or color. Works in most browsers, Google Docs and many apps. On a Mac often Cmd + Shift + Option + V.'),
    'tags': ['paste plain text', 'ctrl shift v', 'keyboard shortcuts', 'copy paste', 'productivity', 'pc tips', 'google docs', 'computer tips', 'mac tips', 'shorts']},
   {'caption': 'Paste without the weird formatting 📋 Ctrl + Shift + V #pctips #techtok #productivity', 'title': 'Paste plain text 📋'},
   {'caption': 'Paste without the weird formatting 📋\nCtrl + Shift + V.\n#pctips #productivity #techtips #windows'})

# 26 --------------------------------------------------------------- Neustart vs Herunterfahren
video('Restart-vs-Shutdown', {'t': 2.0, 'title': 'Shut down ≠ <span class="g">restart</span>', 'sub': 'on Windows'}, [
    {'type': 'title', 'emoji': '🔁', 'text': 'Shut down is not a fresh start', 'say': 'On Windows, shutting down is often not a fresh start.'},
    {'type': 'title', 'emoji': '⚡', 'text': 'Fast Startup saves part of the system', 'say': 'With Fast Startup, Windows saves part of the system when you shut down, so it boots faster.'},
    {'type': 'vs', 'head': 'The difference', 'left': {'big': '⏻', 't': 'Shut down<br>part is saved', 'size': 120}, 'right': {'big': '🔁', 't': 'Restart<br>completely fresh', 'size': 120},
     'say': 'Restart, on the other hand, starts everything completely fresh.'},
    {'type': 'title', 'emoji': '🛠️', 'text': 'Problems? Restart, not shut down.', 'say': 'So if your PC acts weird, or an update asks for it, choose Restart, not Shut down.'},
    {'type': 'follow', 'say': 'Follow for more PC tips.'},
], {'title': 'Shut down is not the same as restart 🔁 #shorts', 'pinned': 'Restart or shut down – what do you usually do? 👇',
    'description': desc('With Fast Startup, Windows saves part of the system when you shut down so it boots faster. Restart starts everything completely fresh – choose Restart when your PC acts weird or an update asks for it.'),
    'tags': ['restart vs shutdown', 'fast startup', 'windows tips', 'pc problems', 'windows 11', 'pc tips', 'computer tips', 'tech facts', 'troubleshooting', 'shorts']},
   {'caption': 'Shut down is not the same as restart 🔁 #pctips #windows #techtok', 'title': 'Shut down ≠ restart 🔁'},
   {'caption': 'On Windows, shut down is not a fresh start 🔁\nPC acts weird? Restart.\n#pctips #windows #techtips #techfacts'})

# 27 --------------------------------------------------------------- SlimSort Prinzip (Werbung)
video('SlimSort-1000-Photos', {'t': 2.0, 'title': '1,000 photos sorted in <span class="g">10 minutes</span>', 'sub': 'SlimSort · free'}, [
    {'type': 'title', 'emoji': '😩', 'text': 'Thousands of photos. No folders.', 'say': 'Thousands of photos, and not a single folder.'},
    {'type': 'keys', 'head': 'One key per folder', 'combos': [['1'], ['2'], ['3']], 'result': 'Family · Holiday · Nature', 'say': 'In SlimSort, every folder gets a key. One for family, two for holiday, three for nature.'},
    {'type': 'image', 'head': 'Press, and the <span class="grad">next</span> one appears', 'src': 'ss-sort', 'say': 'Press a key, the photo moves, and the next one appears. About a thousand photos in ten minutes.'},
    {'type': 'image', 'head': 'Burst shots? <span class="grad">Compare</span>', 'src': 'ss-compare', 'say': 'For burst shots, it compares them side by side and suggests the sharpest one.'},
    {'type': 'cta', 'product': 'SlimSort', 'app': 'ss-sort', 'say': 'SlimSort is free for Windows and Mac. Link in profile.'},
], {'title': 'Sort 1,000 photos in 10 minutes 📸 #shorts', 'pinned': 'How many unsorted photos do you have? 😅',
    'description': desc('SlimSort: every folder gets a key. Press it, the photo moves, the next one appears – about 1,000 photos in 10 minutes. Burst shots are compared side by side.', 'SlimSort', '#photography #organization #productivity'),
    'tags': ['SlimSort', 'sort photos', 'photo organizer', 'organize photos', 'photo sorting', 'burst photos', 'free software', 'windows app', 'mac app', 'shorts']},
   {'caption': 'Sort 1,000 photos in 10 minutes 📸 SlimSort – free (link in bio) #photography #organization #techtok', 'title': '1,000 photos, 10 min 📸'},
   {'caption': 'Thousands of photos, no folders? 😩\nOne key per folder – 1,000 photos in 10 min. Free – link in bio.\n#photography #organization #productivity #techtips'}, 'SlimSort')

# 28 --------------------------------------------------------------- Dark Mode Akku
video('Dark-Mode-Battery', {'t': 2.0, 'title': 'Does dark mode <span class="g">save battery?</span>', 'sub': 'it depends'}, [
    {'type': 'title', 'emoji': '🌙', 'text': 'Does dark mode save battery?', 'say': 'Does dark mode really save battery? It depends on your screen.'},
    {'type': 'vs', 'head': 'Two kinds of screens', 'left': {'big': 'LCD', 't': 'backlight is always on<br>little difference'}, 'right': {'big': 'OLED', 't': 'black pixels are off<br>saves power'},
     'say': 'On an L C D screen, the backlight is always on, so dark mode saves very little. On OLED, black pixels are simply off, and that saves power.'},
    {'type': 'title', 'emoji': '🔆', 'text': 'Biggest effect: high brightness', 'say': 'The effect is biggest when your screen brightness is high.'},
    {'type': 'title', 'emoji': '😌', 'text': 'Either way: easier on the eyes at night', 'size': 96, 'say': 'Either way, it is easier on your eyes at night.'},
    {'type': 'follow', 'topic': 'more tech facts', 'say': 'Follow for more tech facts.'},
], {'title': 'Does dark mode save battery? 🌙 #shorts', 'pinned': 'Dark mode or light mode? 👇',
    'description': desc('LCD: the backlight is always on, so dark mode saves very little. OLED: black pixels are off – that saves power, most at high brightness.', None, '#tech #smartphone #techfacts'),
    'tags': ['dark mode', 'battery life', 'oled', 'lcd', 'save battery', 'smartphone tips', 'tech facts', 'tech explained', 'phone tips', 'shorts']},
   {'caption': 'Does dark mode save battery? 🌙 #techfacts #techtok #smartphone', 'title': 'Dark mode = battery? 🌙'},
   {'caption': 'Does dark mode save battery? 🌙\nOn OLED yes, on LCD barely.\n#tech #smartphone #techfacts #techtips'})

# 29 --------------------------------------------------------------- Browser-Tricks
video('Browser-Tricks', {'t': 2.0, 'title': '4 browser tricks <span class="g">you need</span>', 'sub': 'Chrome · Edge · Firefox'}, [
    {'type': 'title', 'emoji': '🌐', 'text': '4 browser tricks you need', 'say': 'Four browser tricks that save you time every day.'},
    {'type': 'keys', 'head': 'Jump to the address bar', 'keys': ['Ctrl', 'L'], 'say': 'Control and L jumps straight to the address bar.'},
    {'type': 'keys', 'head': 'Close the tab', 'keys': ['Ctrl', 'W'], 'say': 'Control and W closes the current tab.'},
    {'type': 'keys', 'head': 'Next tab', 'keys': ['Ctrl', 'Tab'], 'say': 'Control and Tab switches to the next tab.'},
    {'type': 'title', 'emoji': '🖱️', 'text': 'Middle-click a link = new tab', 'say': 'And click a link with the mouse wheel to open it in a new tab.'},
    {'type': 'follow', 'say': 'Follow for more PC tips.'},
], {'title': '4 browser tricks you need 🌐 #shorts', 'pinned': 'Which one is new for you? 👇',
    'description': desc('Ctrl + L: address bar · Ctrl + W: close tab · Ctrl + Tab: next tab · middle-click a link: open in new tab. Works in Chrome, Edge and Firefox.'),
    'tags': ['browser tips', 'chrome shortcuts', 'keyboard shortcuts', 'edge', 'firefox', 'productivity', 'pc tips', 'computer tips', 'tech tips', 'shorts']},
   {'caption': '4 browser tricks you need 🌐 #pctips #techtok #productivity', 'title': '4 browser tricks 🌐'},
   {'caption': '4 browser tricks you need 🌐\nCtrl+L · Ctrl+W · Ctrl+Tab · middle-click.\n#pctips #productivity #techtips #chrome'})

# 30 --------------------------------------------------------------- Alle Apps (Werbung)
video('SlimBit-4-Apps', {'t': 2.0, 'title': '4 free apps for <span class="g">your PC</span>', 'sub': 'SlimBit Apps'}, [
    {'type': 'title', 'emoji': '🎁', 'text': '4 free apps that make your PC better', 'say': 'Four free apps that make your PC better. No ads, no account.'},
    {'type': 'image', 'head': 'Slim<span class="grad">Sort</span> – photos', 'src': 'ss-clean-dialog', 'frame': 'shot', 'w': 900, 'h': 936, 'top': 380, 'say': 'SlimSort sorts your photos with one key and cleans up blurry ones and duplicates.'},
    {'type': 'image', 'head': 'Slim<span class="grad">Manager</span> – gaming', 'src': 'sm-hero-app', 'say': 'SlimManager shows your PC stats, even on your phone, and boosts your games.'},
    {'type': 'image', 'head': 'Slim<span class="grad">Kit</span> – folders', 'src': 'sk-structure-app', 'say': 'SlimKit copies folder structures, renames and organizes files.'},
    {'type': 'image', 'head': 'Slim<span class="grad">Click</span> – presenting', 'src': 'sc-20-phone-remote', 'frame': 'phone', 'say': 'And SlimClick turns your phone into a presentation remote.'},
    {'type': 'follow', 'topic': 'SlimBit Apps', 'say': 'All free for Windows and Mac. Link in profile.'},
], {'title': '4 free apps for your PC 🎁 no ads, no account #shorts', 'pinned': 'Which one would you try first? 👇',
    'description': desc('SlimSort (photos), SlimManager (PC stats & Game Boost), SlimKit (folders & files), SlimClick (phone as presentation remote). All free for Windows & Mac – no ads, no account.', None, '#freesoftware #pctips #productivity'),
    'tags': ['free software', 'free apps', 'windows apps', 'mac apps', 'SlimSort', 'SlimManager', 'SlimKit', 'SlimClick', 'productivity', 'shorts']},
   {'caption': '4 free apps for your PC 🎁 no ads, no account (link in bio) #freesoftware #techtok #pctips', 'title': '4 free PC apps 🎁'},
   {'caption': '4 free apps that make your PC better 🎁\nNo ads, no account. Link in bio.\n#freesoftware #pctips #productivity #techtips'}, 'SlimSort')

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'month2.json')
json.dump(V, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(V), 'Videos →', out, '·', V[0]['date'], '–', V[-1]['date'])
