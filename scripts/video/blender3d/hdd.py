"""3D-Erklärvideo „Wie funktioniert eine Festplatte?“ – Szene komplett per Python in Blender gebaut und gerendert.

  blender -b --python scripts/video/blender3d/hdd.py -- KENNEY_DIR OUT_DIR DURATIONS [--still SEK] [--pct 60] [--samples 10] [--flat]

  --text TEXT.txt  Sprechtext (Absätze); Beschriftungen erscheinen, wenn die Stimme das Wort sagt. Standard: OUT_DIR/../text.txt

Szenen (eine je Absatz, die Kamera fliegt dazwischen):
  1 Büro: Foto wird gespeichert  2 Teile benennen (Scheibe, Arm, Kopf)  3 Drehzahl  4 Foto → Pixel → Bits
  5 Magnetkopf klappt Bits (1/0)  6 Spalt + Staubkorn  7 HDD vs. SSD  8 Schluss
"""
import bpy, math, os, sys

argv = sys.argv[sys.argv.index('--') + 1:]
KENNEY, OUT, DURS = argv[0], argv[1], [float(x) for x in argv[2].split(',')]
STILL = float(argv[argv.index('--still') + 1]) if '--still' in argv else None
PCT = int(argv[argv.index('--pct') + 1]) if '--pct' in argv else 60
SAMPLES = int(argv[argv.index('--samples') + 1]) if '--samples' in argv else 10
RANGE = [int(x) for x in argv[argv.index('--frames') + 1].split('-')] if '--frames' in argv else None
FPS = int(argv[argv.index('--fps') + 1]) if '--fps' in argv else 24
STARTS = [sum(DURS[:i]) for i in range(len(DURS))]
TXT = argv[argv.index('--text') + 1] if '--text' in argv else os.path.join(os.path.dirname(os.path.abspath(OUT)), 'text.txt')
TEXT = [p.strip().replace('\n', ' ') for p in open(TXT, encoding='utf-8').read().split('\n\n') if p.strip()]
F = lambda sec: 1 + round(sec * FPS)  # Sekunden → Bildnummer

bpy.ops.wm.read_factory_settings(use_empty=True)
S = bpy.context.scene
S.render.fps = FPS
S.frame_start, S.frame_end = 1, F(sum(DURS))


# ---------------------------------------------------------------- Materialien
def mat(name, color, metal=0.0, rough=0.5, emit=0.0):
    m = bpy.data.materials.get(name) or bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*color, 1)
    b.inputs['Metallic'].default_value = metal
    b.inputs['Roughness'].default_value = rough
    if emit:
        b.inputs['Emission Color'].default_value = (*color, 1)
        b.inputs['Emission Strength'].default_value = emit
    return m


REAL = '--flat' not in argv  # Texturen, abgerundete Kanten, Tiefenunschärfe, Leuchten


def texture(m, kind, scale=1.0):
    """Prozedurale Oberflächen (kein Bild nötig): gebürstetes Metall, Scheiben-Rillen, Gras, Kunststoff-Narbung"""
    if not REAL:
        return m
    nt, b = m.node_tree, m.node_tree.nodes['Principled BSDF']
    N, L = nt.nodes, nt.links
    tc = N.new('ShaderNodeTexCoord')
    bump = N.new('ShaderNodeBump')
    ramp = N.new('ShaderNodeValToRGB')
    if kind == 'brushed':  # feine Längsstreifen wie gebürstetes Aluminium
        mp = N.new('ShaderNodeMapping')
        mp.inputs['Scale'].default_value = (0.015, 1, 1)
        nz = N.new('ShaderNodeTexNoise')
        nz.inputs['Scale'].default_value = 260 * scale
        nz.inputs['Detail'].default_value = 4
        L.new(tc.outputs['Object'], mp.inputs[0]); L.new(mp.outputs[0], nz.inputs[0])
        src, lo, hi, strength = nz.outputs['Fac'], 0.2, 0.42, 0.12
    elif kind == 'rings':  # konzentrische Rillen, glänzend in Kreisrichtung (anisotrop)
        wv = N.new('ShaderNodeTexWave')
        wv.wave_type, wv.rings_direction = 'RINGS', 'SPHERICAL'
        wv.inputs['Scale'].default_value = 140 * scale
        wv.inputs['Distortion'].default_value = 0.0
        L.new(tc.outputs['Object'], wv.inputs[0])
        tg = N.new('ShaderNodeTangent')
        tg.direction_type, tg.axis = 'RADIAL', 'Z'
        L.new(tg.outputs[0], b.inputs['Tangent'])
        b.inputs['Anisotropic'].default_value = 0.85
        src, lo, hi, strength = wv.outputs['Fac'], 0.05, 0.12, 0.004
    elif kind == 'grass':  # Farbflecken + feine Unebenheit
        nz = N.new('ShaderNodeTexNoise')
        nz.inputs['Scale'].default_value = 0.35
        nz.inputs['Detail'].default_value = 6
        L.new(tc.outputs['Object'], nz.inputs[0])
        cr = N.new('ShaderNodeValToRGB')
        cr.color_ramp.elements[0].color = (0.17, 0.40, 0.09, 1)
        cr.color_ramp.elements[1].color = (0.40, 0.62, 0.18, 1)
        cr.color_ramp.elements[0].position, cr.color_ramp.elements[1].position = 0.35, 0.65
        L.new(nz.outputs['Fac'], cr.inputs[0]); L.new(cr.outputs[0], b.inputs['Base Color'])
        fine = N.new('ShaderNodeTexNoise')
        fine.inputs['Scale'].default_value = 90
        L.new(tc.outputs['Object'], fine.inputs[0])
        src, lo, hi, strength = fine.outputs['Fac'], 0.75, 0.95, 0.35
    else:  # 'grain': Kunststoff/Lack mit feiner Narbung
        nz = N.new('ShaderNodeTexNoise')
        nz.inputs['Scale'].default_value = 400 * scale
        L.new(tc.outputs['Object'], nz.inputs[0])
        src, lo, hi, strength = nz.outputs['Fac'], b.inputs['Roughness'].default_value * 0.8, b.inputs['Roughness'].default_value * 1.2, 0.06
    ramp.color_ramp.elements[0].color = (lo, lo, lo, 1)
    ramp.color_ramp.elements[1].color = (hi, hi, hi, 1)
    L.new(src, ramp.inputs[0]); L.new(ramp.outputs[0], b.inputs['Roughness'])
    bump.inputs['Strength'].default_value = strength
    bump.inputs['Distance'].default_value = 0.01
    L.new(src, bump.inputs['Height']); L.new(bump.outputs[0], b.inputs['Normal'])
    return m


def add(prim, name, loc, scale=(1, 1, 1), m=None, rot=(0, 0, 0), parent=None, bevel=0.012, **kw):
    getattr(bpy.ops.mesh, 'primitive_' + prim + '_add')(location=loc, rotation=rot, **kw)
    o = bpy.context.object
    o.name = name
    o.scale = scale
    if REAL and prim in ('cube', 'cylinder') and bevel:  # abgerundete Kanten fangen Licht → wirkt viel echter
        bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
        bv = o.modifiers.new('Kante', 'BEVEL')
        bv.width = min(bevel, min(o.dimensions) * 0.3)
        bv.segments = 3
        bv.limit_method = 'ANGLE'
    if m:
        o.data.materials.append(m)
    if parent:
        o.parent = parent
    if prim == 'cube':
        bpy.ops.object.shade_flat()
    else:
        bpy.ops.object.shade_smooth()
    if REAL and prim in ('cube', 'cylinder'):
        bpy.ops.object.shade_auto_smooth(angle=math.radians(35))
    return o


def empty(name, loc, parent=None):
    bpy.ops.object.empty_add(location=loc)
    e = bpy.context.object
    e.name = name
    if parent:
        e.parent = parent
    return e


def kenney(name, loc, rot_z=0, scale=1.0, kit='furniture-kit'):
    """Kenney-Modell laden, auf den Boden stellen; gibt (Wurzel, Höhe) zurück"""
    before = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=os.path.join(KENNEY, kit, 'Models', 'GLTF format', name + '.glb'))
    new = [o for o in bpy.data.objects if o not in before]
    root = empty('K_' + name, (0, 0, 0))
    for o in new:
        if o.parent is None:
            o.parent = root
    bpy.context.view_layer.update()
    zs = [(o.matrix_world @ v.co).z for o in new if o.type == 'MESH' for v in o.data.vertices]
    root.scale = (scale,) * 3
    root.rotation_euler.z = rot_z
    root.location = loc
    return root, (max(zs) - min(zs)) * scale


def key(o, frame, **props):
    for k, v in props.items():
        setattr(o, k, v)
        o.keyframe_insert(data_path=k, frame=frame)


# ---------------------------------------------------------------- Welt, Licht, Boden
W = bpy.data.worlds.new('Welt')
S.world = W
W.use_nodes = True
nt = W.node_tree
bg = nt.nodes['Background']
tc = nt.nodes.new('ShaderNodeTexCoord')
sep = nt.nodes.new('ShaderNodeSeparateXYZ')
ramp = nt.nodes.new('ShaderNodeValToRGB')
ramp.color_ramp.elements[0].position, ramp.color_ramp.elements[0].color = 0.0, (0.78, 0.88, 1.0, 1)
ramp.color_ramp.elements[1].position, ramp.color_ramp.elements[1].color = 0.55, (0.22, 0.48, 0.92, 1)
lp = nt.nodes.new('ShaderNodeLightPath')
mix = nt.nodes.new('ShaderNodeMixRGB')
mix.inputs[1].default_value = (0.75, 0.82, 0.95, 1)  # Licht für die Szene: neutral hell
nt.links.new(tc.outputs['Generated'], sep.inputs[0])
nt.links.new(sep.outputs['Z'], ramp.inputs[0])
nt.links.new(lp.outputs['Is Camera Ray'], mix.inputs[0])
nt.links.new(ramp.outputs['Color'], mix.inputs[2])
nt.links.new(mix.outputs[0], bg.inputs[0])
bg.inputs[1].default_value = 0.55
bpy.ops.object.light_add(type='SUN', rotation=(math.radians(45), math.radians(10), math.radians(35)))
sun = bpy.context.object.data
sun.energy = 3.4
sun.angle = math.radians(5)
sun.color = (1, 0.95, 0.86)
add('plane', 'Boden', (10, 0, 0), m=texture(mat('Boden', (0.30, 0.55, 0.18), rough=0.9), 'grass'), size=120)

# Low-Poly-Bäume (Kenney Nature Kit, CC0) als Hintergrund – fest verteilte Zufallspositionen
import random
rnd = random.Random(7)
TREES = ['tree_default', 'tree_oak', 'tree_detailed', 'tree_fat', 'tree_cone', 'tree_pineRoundB', 'tree_blocks']
for i in range(46):
    x = rnd.uniform(-22, 34)
    y = rnd.uniform(5, 16) if i % 4 else rnd.uniform(-14, -8)
    kenney(rnd.choice(TREES), (x, y, 0), rot_z=rnd.uniform(0, 6.28), scale=rnd.uniform(4.5, 7.5), kit='nature-kit')
n = 0
while n < 30:
    x, y = rnd.uniform(-20, 32), rnd.uniform(-6, 4)
    if min(abs(x - sx) for sx in (-12, 0, 12, 24)) < 4.2:
        continue  # nicht in die Stationen wachsen lassen
    kenney(rnd.choice(['grass_large', 'flower_yellowA', 'flower_redA', 'flower_purpleB', 'grass']), (x, y, 0),
           rot_z=rnd.uniform(0, 6.28), scale=rnd.uniform(2.5, 4), kit='nature-kit')
    n += 1

# ---------------------------------------------------------------- Station 1: Büro bei x = -12
OX = -12
desk, dh = kenney('desk', (OX, 0, 0), scale=2.0)
kenney('computerScreen', (OX - 0.1, 0.35, dh), scale=2.0)
kenney('computerKeyboard', (OX - 0.1, -0.35, dh), scale=2.0)
kenney('computerMouse', (OX + 0.5, -0.35, dh), scale=2.0)
kenney('chairDesk', (OX - 0.2, -1.6, 0), rot_z=math.radians(180), scale=2.0)
kenney('pottedPlant', (OX + 2.2, 0.8, 0), scale=2.0)
kenney('bookcaseOpen', (OX - 2.6, 1.4, 0), scale=2.0)
kenney('rugRounded', (OX, -0.6, 0.005), scale=3.0)
# PC-Gehäuse neben dem Tisch, mit leuchtender LED
tower = add('cube', 'PC', (OX + 1.55, 0.1, 0.55), (0.25, 0.5, 0.55), texture(mat('PC', (0.12, 0.13, 0.16), metal=0.3, rough=0.4), 'grain'))
add('cube', 'PC-LED', (OX + 1.55, -0.405, 0.9), (0.12, 0.01, 0.01), mat('LED', (0.1, 0.6, 1.0), emit=6))

# ---------------------------------------------------------------- Station 2/4: riesige offene Festplatte bei x = 0
GRAY = texture(mat('Alu', (0.62, 0.64, 0.67), metal=1.0, rough=0.3), 'brushed')
DARK = texture(mat('Dunkel', (0.08, 0.08, 0.1), metal=0.3, rough=0.45), 'grain')
PLATTER = texture(mat('Scheibe', (0.85, 0.86, 0.9), metal=1.0, rough=0.08), 'rings')
COPPER = texture(mat('Kupfer', (0.85, 0.45, 0.2), metal=1.0, rough=0.3), 'brushed', 0.5)
hdd = empty('HDD', (0, 0, 0))
add('cube', 'Gehaeuse', (0, 0, 0.12), (1.5, 1.05, 0.12), GRAY, parent=hdd)
for nm, loc, sc in [('RandN', (0, 1.0, 0.32), (1.5, 0.05, 0.1)), ('RandS', (0, -1.0, 0.32), (1.5, 0.05, 0.1)),
                    ('RandW', (-1.45, 0, 0.32), (0.05, 1.05, 0.1)), ('RandO', (1.45, 0, 0.32), (0.05, 1.05, 0.1))]:
    add('cube', nm, loc, sc, GRAY, parent=hdd)
spin = empty('Spindel', (-0.35, 0, 0.3), parent=hdd)
add('cylinder', 'Platter', (0, 0, 0), (1, 1, 1), PLATTER, parent=spin, radius=0.92, depth=0.035, vertices=96)
add('cylinder', 'Nabe', (0, 0, 0.04), (1, 1, 1), GRAY, parent=spin, radius=0.22, depth=0.07, vertices=48)
for i in range(6):  # Schrauben + farbige Markierungen, damit man die Drehung sieht
    a = i * math.pi / 3
    add('cylinder', f'Schraube{i}', (math.cos(a) * 0.14, math.sin(a) * 0.14, 0.08), (1, 1, 1), DARK, parent=spin, radius=0.025, depth=0.02)
for i, c in enumerate([(0.95, 0.3, 0.3), (0.3, 0.6, 1.0), (1.0, 0.8, 0.2)]):
    a = i * 2.1
    add('cube', f'Daten{i}', (math.cos(a) * 0.6, math.sin(a) * 0.6, 0.02), (0.09, 0.03, 0.004), mat(f'D{i}', c, rough=0.3), rot=(0, 0, a + math.pi / 2), parent=spin)
PIV, ARM, CEN = (0.95, -0.62), 1.25, (-0.35, 0.0)
pivot = empty('Pivot', (PIV[0], PIV[1], 0.36), parent=hdd)
add('cylinder', 'Lager', (0, 0, -0.02), (1, 1, 1), DARK, parent=pivot, radius=0.12, depth=0.1)
add('cube', 'Arm', (-ARM / 2, 0, 0.02), (ARM / 2, 0.05, 0.012), GRAY, parent=pivot)
add('cube', 'Kopf', (-ARM, 0, 0.0), (0.07, 0.045, 0.022), COPPER, parent=pivot)
add('cube', 'Spule', (0.22, 0, 0.0), (0.16, 0.14, 0.03), COPPER, parent=pivot)
add('cube', 'Magnet', (1.2, -0.62, 0.28), (0.24, 0.3, 0.05), DARK, parent=hdd)


def arm_angle(r):
    """Drehwinkel (Grad), bei dem der Lesekopf auf Radius r der Scheibe liegt"""
    best = None
    for k in range(-900, 901):
        a = math.radians(k / 10)
        hx, hy = PIV[0] - ARM * math.cos(a), PIV[1] - ARM * math.sin(a)
        d = abs(math.hypot(hx - CEN[0], hy - CEN[1]) - r)
        if hy > -0.9 and (best is None or d < best[0]):
            best = (d, k / 10)
    return best[1]


pivot.rotation_euler.z = math.radians(arm_angle(0.6))
_a = math.radians(arm_angle(0.6))
HEAD = (PIV[0] - ARM * math.cos(_a), PIV[1] - ARM * math.sin(_a), 0.36)

# ---------------------------------------------------------------- Zeitpunkte aus dem Sprechtext
# cue(i, 'wort') = Sekunde, in der die Stimme in Absatz i ungefähr bei diesem Wort ist (nach Zeichenanteil)
def cue(i, word):
    t = TEXT[i]
    return STARTS[i] + 0.2 + (DURS[i] - 0.6) * t.lower().index(word.lower()) / len(t)


def pop(o, t, dur=0.35):
    """Objekt ist bis t unsichtbar (Größe ~0) und springt dann auf seine Größe"""
    sc = tuple(o.scale)
    key(o, 1, scale=(0.001,) * 3)
    key(o, F(t), scale=(0.001,) * 3)
    key(o, F(t + dur), scale=sc)


def hide(o, t, dur=0.3):
    sc = tuple(o.scale)
    key(o, F(t), scale=sc)
    key(o, F(t + dur), scale=(0.001,) * 3)


# ---------------------------------------------------------------- Beschriftungen mit Zeigelinie (schauen immer zur Kamera)
WHITE = mat('Weiss', (0.95, 0.95, 0.95), rough=0.4)
LABEL = mat('Schild', (1, 1, 1), emit=1.2)
YEL = mat('Gelb', (1.0, 0.72, 0.05), rough=0.4)
CAMS = []  # Schriften, die später zur Kamera ausgerichtet werden


def text(body, loc, size, m, rot=(math.radians(80), 0, 0), extrude=0.04, face_cam=False):
    bpy.ops.object.text_add(location=loc, rotation=rot)
    t = bpy.context.object
    t.data.body = body
    t.data.size = size
    t.data.extrude = extrude
    t.data.bevel_depth = extrude * 0.25
    t.data.align_x, t.data.align_y = 'CENTER', 'CENTER'
    t.data.materials.append(m)
    if face_cam:
        CAMS.append(t)
    return t


def label(body, at, to, size, t_show, m=LABEL, t_hide=None):
    """Schild 'body' bei at, dünne Linie bis zum Bauteil (to), erscheint bei t_show"""
    from mathutils import Vector
    lbl = text(body, at, size, m, extrude=size * 0.08, face_cam=True)
    a, b = Vector(at) - Vector((0, 0, size * 0.45)), Vector(to)
    d = b - a
    ln = add('cylinder', 'Linie', tuple((a + b) / 2), (1, 1, 1), m, radius=size * 0.035, depth=d.length, vertices=8, bevel=0)
    ln.rotation_mode = 'QUATERNION'
    ln.rotation_quaternion = d.to_track_quat('Z', 'Y')
    dot = add('uv_sphere', 'Punkt', tuple(b), (1, 1, 1), m, radius=size * 0.12, segments=12, ring_count=6)
    for o in (lbl, ln, dot):
        pop(o, t_show)
        if t_hide:
            hide(o, t_hide)
    return lbl, ln, dot


# ---------------------------------------------------------------- Szene 2 + 3: Teile benennen, Drehzahl
hx, hy = HEAD[0], HEAD[1]
label('disk', (-1.2, 0.5, 1.35), (-0.95, 0.35, 0.33), 0.3, cue(1, 'shiny'), t_hide=STARTS[3])
label('arm', (1.0, 0.1, 1.25), (0.45, -0.61, 0.39), 0.3, cue(1, 'an arm'), t_hide=STARTS[3])
label('read/write head', (-0.5, -1.1, 1.05), (hx, hy, 0.38), 0.22, cue(1, 'read and'), t_hide=STARTS[3])
rpm = text('7,200 per minute', (-0.25, 1.3, 1.45), 0.36, YEL, extrude=0.03, face_cam=True)
pop(rpm, cue(2, 'seven'))
hide(rpm, STARTS[3])
rps = text('= 120 per second!', (-0.25, 1.3, 0.95), 0.3, LABEL, extrude=0.024, face_cam=True)
pop(rps, cue(2, 'hundred and twenty'))
hide(rps, STARTS[3])

# ---------------------------------------------------------------- Station Bits bei x = 12: Foto → Pixel → magnetische Bits
RED = texture(mat('Rot', (0.9, 0.08, 0.06), rough=0.35), 'grain')
BLUE = texture(mat('Blau', (0.04, 0.25, 0.95), rough=0.35), 'grain')
N, SP = 9, 0.42
bitpos = lambda gx, gy: (12 + (gx - N / 2 + 0.5) * SP, (gy - N / 2 + 0.5) * SP)
PIC = ['bbbbbbyyb',  # kleines Pixelbild: Himmel, Sonne, Berg mit Schnee, Wiese
       'bbbbbyyyy',
       'bbbbbbyyb',
       'bbbwbbbbb',
       'bbwggbbbb',
       'bggggwbbb',
       'gggggggwb',
       'GGGGGGGGG',
       'GGGGGGGGG']
PCOL = {'b': (0.25, 0.55, 0.95), 'y': (1.0, 0.8, 0.1), 'w': (0.95, 0.95, 0.95), 'g': (0.45, 0.45, 0.5), 'G': (0.2, 0.6, 0.15)}
PMAT = {k: mat('Pixel' + k, c, rough=0.4, emit=0.5) for k, c in PCOL.items()}
t_pic, t_fly = cue(3, 'photo'), cue(3, 'every pixel')
photo_lbl = text('your photo', (12, 2.2, 4.25), 0.4, LABEL, extrude=0.03, face_cam=True)
pop(photo_lbl, t_pic)
hide(photo_lbl, t_fly + 0.3)
bits = []
for gx in range(N):
    for gy in range(N):
        bx, by = bitpos(gx, gy)
        t = empty(f'Bit{gx}_{gy}', (bx, by, 0.25))
        add('cube', 'o', (0, 0, 0.05), (0.18, 0.18, 0.05), RED, parent=t)    # oben rot = 1
        add('cube', 'u', (0, 0, -0.05), (0.18, 0.18, 0.05), BLUE, parent=t)  # unten blau = 0
        t.rotation_euler.x = math.pi if (gx * 7 + gy * 3) % 3 == 0 else 0
        bits.append((gx, gy, t))
        # Pixel im Bild (Bild steht senkrecht hinter dem Raster), fliegt dann auf seinen Platz und wird zum Bit
        r = N - 1 - gy  # oberste Bildzeile → hinterste Rasterzeile
        px = add('cube', 'Pixel', (12 + (gx - 4) * 0.34, 2.2, 0.9 + (N - 1 - r) * 0.34), (0.16, 0.03, 0.16), PMAT[PIC[r][gx]])
        land = t_fly + 0.15 + (gx + (N - 1 - gy) * N) / (N * N) * 2.2
        pop(px, t_pic - 0.1 + r * 0.04)
        key(px, F(land - 0.55), location=tuple(px.location), rotation_euler=(0, 0, 0))
        key(px, F(land), location=(bx, by, 0.45), rotation_euler=(math.radians(90), 0, 0))
        key(px, F(land), scale=(0.16, 0.03, 0.16))
        key(px, F(land) + 3, scale=(0.001,) * 3)
        key(t, 1, scale=(0.001,) * 3)
        key(t, F(land), scale=(0.001,) * 3)
        key(t, F(land) + 4, scale=(1, 1, 1))
bin_lbl = text('1 0 1 1 0 0 1 0 …', (12, 1.9, 1.9), 0.45, YEL, extrude=0.03, face_cam=True)
pop(bin_lbl, cue(3, 'ones'))
hide(bin_lbl, STARTS[4] + 0.2)
head3 = empty('Kopf3', (12 - 2.1, 0, 0.75))
add('cube', 'K3', (0, 0, 0), (0.22, 0.14, 0.06), COPPER, parent=head3)
add('cube', 'K3arm', (0.9, 0, 0.04), (0.8, 0.06, 0.02), GRAY, parent=head3)
mag = label('magnet head', (12 - 1.1, -0.9, 1.7), (12 - 2.1, 0, 0.82), 0.28, cue(4, 'tiny magnet'), t_hide=STARTS[5])
for o in mag:  # Schild fährt mit dem Kopf mit
    o.parent = head3
    o.matrix_parent_inverse = head3.matrix_world.inverted()
one = text('1', (12 - 0.8, 1.2, 1.4), 0.75, RED, extrude=0.08, face_cam=True)
zero = text('0', (12 + 0.8, 1.2, 1.4), 0.75, BLUE, extrude=0.08, face_cam=True)
pop(one, cue(4, 'one way'))
pop(zero, cue(4, 'zero'))
hide(one, STARTS[5])
hide(zero, STARTS[5])

# ---------------------------------------------------------------- Station HDD vs. SSD bei x = 24
small = empty('HDDklein', (24, 1.1, 0))
add('cube', 'h', (0, 0, 0.12), (0.75, 0.52, 0.12), GRAY, parent=small)
add('cylinder', 'hp', (-0.15, 0, 0.26), (1, 1, 1), PLATTER, parent=small, radius=0.45, depth=0.02, vertices=64)
ssd = empty('SSD', (24, -0.9, 0))
add('cube', 'Platine', (0, 0, 0.06), (0.8, 0.3, 0.03), texture(mat('PCB', (0.1, 0.45, 0.25), rough=0.5), 'grain'), parent=ssd)
for i in range(4):
    add('cube', f'Chip{i}', (-0.5 + i * 0.33, 0, 0.11), (0.13, 0.2, 0.025), DARK, parent=ssd)
add('cube', 'Stecker', (0.82, 0, 0.06), (0.04, 0.24, 0.02), mat('Gold', (0.95, 0.75, 0.3), metal=1, rough=0.25), parent=ssd)
warn = add('uv_sphere', 'Warnung', (24.95, 1.1, 0.75), (0.16, 0.16, 0.16), mat('Warn', (1.0, 0.25, 0.2), emit=4), segments=24, ring_count=12)
text('HDD', (24, 0.25, 0.12), 0.34, WHITE, rot=(math.radians(50), 0, 0))
text('SSD', (24, -1.55, 0.12), 0.34, WHITE, rot=(math.radians(50), 0, 0))
label('chips', (25.05, -0.45, 1.1), (24.16, -0.9, 0.14), 0.24, cue(6, 'chips'), t_hide=STARTS[7])
mp_lbl = text('no moving parts', (24.2, -1.9, 0.85), 0.3, LABEL, extrude=0.02, face_cam=True)
pop(mp_lbl, cue(6, 'no moving'))
bump_lbl = text('BUMP!', (25.0, 1.5, 1.3), 0.3, mat('WarnText', (1.0, 0.25, 0.2), emit=2), extrude=0.03, face_cam=True)
pop(bump_lbl, cue(6, 'bump'))
hide(bump_lbl, cue(6, 'SSDs'))

# ---------------------------------------------------------------- Station Lesekopf nah: Spalt + Staubkorn
FACE = (math.radians(90), 0, math.radians(180))
PLT = 0.3 + 0.0175
GLOW = mat('Leucht', (1.0, 0.75, 0.1), emit=5)
marks = [add('cylinder', 'Spalt', (hx, hy + 0.06, PLT + 0.0103), (1, 1, 1), GLOW, radius=0.0035, depth=0.0195, bevel=0)]
for z in (PLT + 0.001, PLT + 0.0195):
    marks += [add('cube', 'SpaltStrich', (hx, hy + 0.06, z), (0.018, 0.003, 0.0012), GLOW, bevel=0)]
gap = text('only ~3 nm!', (hx, hy + 0.06, 0.5), 0.05, YEL, rot=FACE, extrude=0.006)
bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=0.045, location=(hx + 0.6, hy + 0.13, PLT + 0.04))
dust = bpy.context.object
dust.name = 'Staub'
dust.scale = (1.1, 0.95, 0.9)
dust.data.materials.append(texture(mat('Staub', (0.42, 0.36, 0.3), rough=0.9), 'grain', 0.2))
dust_lbl = text('dust', (hx + 0.15, hy + 0.13, PLT + 0.095), 0.035, WHITE, rot=FACE, extrude=0.005)
t6 = STARTS[5]
for o, ta in [(gap, cue(5, 'three')), (dust_lbl, cue(5, 'boulder')), (dust, cue(5, 'speck') - 0.6)] + [(m_, cue(5, 'three')) for m_ in marks]:
    pop(o, ta)
key(dust, F(cue(5, 'speck') - 0.3), location=(hx + 0.6, hy + 0.13, PLT + 0.04), rotation_euler=(0, 0, 0))
key(dust, F(cue(5, 'boulder')), location=(hx + 0.15, hy + 0.13, PLT + 0.04), rotation_euler=(0, -2.5, 0))

# ---------------------------------------------------------------- Animation
end = S.frame_end
# Scheibe dreht sich die ganze Zeit; in der Drehzahl-Szene schneller (im Video langsamer als echt, damit man es sieht)
ang = 0.0
seg = [(0, 140), (STARTS[2] + 0.8, 520), (STARTS[3], 140)]
times = [0.0] + [s[0] for s in seg[1:]] + [end / FPS]
for i in range(len(seg)):
    key(spin, F(times[i]), rotation_euler=(0, 0, -ang))
    ang += math.radians(seg[i][1]) * (times[i + 1] - times[i])
key(spin, F(times[-1]), rotation_euler=(0, 0, -ang))
for fc in spin.animation_data.action.fcurves:
    for kp in fc.keyframe_points:
        kp.interpolation = 'LINEAR'
# Arm: steht still beim Benennen, springt in der Drehzahl-Szene, steht in der Nahaufnahme
r06 = math.radians(arm_angle(0.6))
key(pivot, 1, rotation_euler=(0, 0, r06))
t3 = STARTS[2]
for dt, r in [(0.9, 0.6), (1.6, 0.35), (2.3, 0.85), (3.1, 0.45), (3.9, 0.8), (4.7, 0.5), (5.5, 0.6)]:
    key(pivot, F(t3 + dt), rotation_euler=(0, 0, math.radians(arm_angle(r))))
# Bits: Kopf fährt Zeile für Zeile, jedes Bit klappt beim Darüberfahren um
t5, d5 = cue(4, 'flips'), STARTS[5] - cue(4, 'flips')
key(head3, F(t5 - 0.3), location=(12 - 2.1, 0, 0.75))
rows = [2, 4, 6]
for r_i, gy in enumerate(rows):
    y = (gy - N / 2 + 0.5) * SP
    a, b = t5 + r_i * (d5 - 0.3) / 3, t5 + (r_i + 1) * (d5 - 0.3) / 3 - 0.15
    key(head3, F(a), location=(12 - 2.0, y, 0.75))
    key(head3, F(b), location=(12 + 2.0, y, 0.75))
    for gx in range(N):
        tb = a + (b - a) * gx / (N - 1)
        t = [x for x in bits if x[0] == gx and x[1] == gy][0][2]
        r0 = t.rotation_euler.x
        key(t, F(tb) - 1, rotation_euler=(r0, 0, 0))
        key(t, F(tb) + 6, rotation_euler=(r0 + math.pi, 0, 0))
# HDD vs. SSD: Stoß → kleine HDD wackelt, Warnlicht pulsiert; SSD bleibt ruhig
tb7 = cue(6, 'bump')
for k in range(10):
    key(small, F(tb7 + k * 0.08), location=(24 + (0.06 if k % 2 else -0.06), 1.1, 0))
key(small, F(tb7 + 0.9), location=(24, 1.1, 0))
pop(warn, tb7)
for k in range(8):
    key(warn, F(tb7 + 0.4 + k * 0.4), scale=((0.2 if k % 2 else 0.12),) * 3)

# ---------------------------------------------------------------- Kamera: je Szene Start → Ende, dazwischen Flug
bpy.ops.object.camera_add()
cam = bpy.context.object
S.camera = cam
cam.data.lens = 28
target = empty('Ziel', (0, 0, 0))
c = cam.constraints.new('TRACK_TO')
c.target = target
c.track_axis, c.up_axis = 'TRACK_NEGATIVE_Z', 'UP_Y'
for o in CAMS:  # Schriften drehen sich zur Kamera
    tc_ = o.constraints.new('TRACK_TO')
    tc_.target = cam
    tc_.track_axis, tc_.up_axis = 'TRACK_Z', 'UP_Y'
SHOTS = [  # (Kamera Anfang, Kamera Ende, Ziel Anfang, Ziel Ende) – eine Zeile je Absatz
    ((OX + 3.6, -5.6, 2.9), (OX + 2.9, -2.6, 1.5), (OX + 0.4, 0, 1.0), (OX + 1.5, 0, 0.7)),          # Foto speichern
    ((2.0, -4.1, 3.7), (1.5, -3.4, 3.1), (-0.1, -0.2, 0.6), (-0.1, -0.2, 0.6)),                     # Teile benennen
    ((-2.2, -3.9, 3.2), (-1.6, -3.1, 2.6), (-0.3, 0.2, 0.7), (-0.3, 0.2, 0.8)),                      # Drehzahl
    ((12.2, -2.6, 2.6), (12.6, -3.9, 4.3), (12, 2.2, 2.4), (12, 0.4, 0.6)),                  # Foto → Pixel → Bits
    ((13.6, -3.7, 3.7), (13.0, -3.0, 3.1), (12, 0, 0.5), (12, 0.2, 0.6)),                    # Magnet klappt Bits
    ((hx + 0.42, hy + 0.74, 0.43), (hx + 0.32, hy + 0.62, 0.39), (hx + 0.02, hy + 0.06, 0.35), (hx + 0.07, hy + 0.08, 0.35)),  # Spalt
    ((24.2, -3.9, 4.0), (24.1, -3.3, 3.4), (24.2, -0.1, 0.4), (24.2, -0.1, 0.45)),                           # HDD vs SSD
    ((1.5, -3.8, 3.6), (0.4, -4.6, 6.2), (-0.2, 0, 0.2), (-0.2, 0, 0.2)),                            # Schluss
]
CLOSE = 5
for i, (c0, c1, z0, z1) in enumerate(SHOTS):
    a, b = STARTS[i], STARTS[i] + DURS[i]
    fly = 0.0 if i == 0 else 0.7  # erste 0,7 s: Flug von der vorigen Station
    key(cam, F(a + fly), location=c0)
    key(target, F(a + fly), location=z0)
    key(cam, F(b) - 1, location=c1)
    key(target, F(b) - 1, location=z1)
for i in range(len(SHOTS)):
    key(cam.data, F(STARTS[i] + (0 if i == 0 else 0.7)), lens=32 if i == CLOSE else 28)
    key(cam.data.dof, F(STARTS[i] + (0 if i == 0 else 0.7)), aperture_fstop=5.6 if i == CLOSE else 2.8)
cam.data.dof.use_dof = REAL
cam.data.dof.focus_object = target
for o in (cam, target):
    for fc in o.animation_data.action.fcurves:
        for kp in fc.keyframe_points:
            kp.interpolation = 'BEZIER'
            kp.easing = 'EASE_IN_OUT'

# ---------------------------------------------------------------- Rendern
S.render.engine = os.environ.get('ENGINE', 'CYCLES')
S.eevee.taa_render_samples = 24
S.eevee.use_shadows = True
S.cycles.device = 'CPU'
S.cycles.samples = SAMPLES
S.cycles.use_denoising = True
S.cycles.max_bounces = 3
S.render.use_persistent_data = True
S.cycles.use_adaptive_sampling = True
S.render.resolution_x, S.render.resolution_y = 1080, 1920
S.render.resolution_percentage = PCT
S.view_settings.view_transform = 'AgX'
S.view_settings.look = 'AgX - Punchy'
if REAL:  # leichtes Leuchten um helle Stellen (LED, Warnlicht, Spiegelungen)
    S.use_nodes = True
    ct = S.node_tree
    rl, comp = ct.nodes['Render Layers'], ct.nodes['Composite']
    gl = ct.nodes.new('CompositorNodeGlare')
    gl.glare_type = 'BLOOM'
    gl.inputs['Threshold'].default_value = 1.0
    gl.inputs['Strength'].default_value = 0.35
    ct.links.new(rl.outputs['Image'], gl.inputs['Image'])
    ct.links.new(gl.outputs['Image'], comp.inputs['Image'])
S.render.image_settings.file_format = 'JPEG'
S.render.image_settings.quality = 92
os.makedirs(OUT, exist_ok=True)
if STILL is not None:
    for t in [STILL] if STILL >= 0 else [s + d * 0.6 for s, d in zip(STARTS, DURS)]:
        S.frame_set(F(t))
        S.render.filepath = os.path.join(OUT, f'still-{F(t):05d}.jpg')
        bpy.ops.render.render(write_still=True)
else:
    if RANGE:
        S.frame_start, S.frame_end = RANGE
    S.render.filepath = os.path.join(OUT, '')
    bpy.ops.render.render(animation=True)
