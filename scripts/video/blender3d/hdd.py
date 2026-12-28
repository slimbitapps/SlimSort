"""3D-Erklärvideo „Wie funktioniert eine Festplatte?“ – Szene komplett per Python in Blender gebaut und gerendert.

  blender -b --python scripts/video/blender3d/hdd.py -- KENNEY_DIR OUT_DIR DURATIONS [--still SEK] [--pct 60] [--samples 10]

Stationen (die Kamera fliegt von einer zur nächsten, eine Station = ein Absatz der Stimme):
  1 Büro (Kenney-Möbel, CC0)  2 riesige offene Festplatte  3 magnetische Bits  4 Lesekopf nah  5 HDD vs. SSD  6 Rückflug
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


def add(prim, name, loc, scale=(1, 1, 1), m=None, rot=(0, 0, 0), parent=None, **kw):
    getattr(bpy.ops.mesh, 'primitive_' + prim + '_add')(location=loc, rotation=rot, **kw)
    o = bpy.context.object
    o.name = name
    o.scale = scale
    if m:
        o.data.materials.append(m)
    if parent:
        o.parent = parent
    bpy.ops.object.shade_flat() if prim == 'cube' else bpy.ops.object.shade_smooth()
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
add('plane', 'Boden', (10, 0, 0), m=mat('Boden', (0.30, 0.55, 0.18), rough=0.9), size=120)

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
tower = add('cube', 'PC', (OX + 1.55, 0.1, 0.55), (0.25, 0.5, 0.55), mat('PC', (0.12, 0.13, 0.16), metal=0.3, rough=0.4))
add('cube', 'PC-LED', (OX + 1.55, -0.405, 0.9), (0.12, 0.01, 0.01), mat('LED', (0.1, 0.6, 1.0), emit=6))

# ---------------------------------------------------------------- Station 2/4: riesige offene Festplatte bei x = 0
GRAY = mat('Alu', (0.55, 0.57, 0.6), metal=0.8, rough=0.35)
DARK = mat('Dunkel', (0.08, 0.08, 0.1), metal=0.3, rough=0.4)
PLATTER = mat('Scheibe', (0.85, 0.86, 0.9), metal=1.0, rough=0.08)
COPPER = mat('Kupfer', (0.85, 0.45, 0.2), metal=0.9, rough=0.3)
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

# ---------------------------------------------------------------- Station 3: magnetische Bits bei x = 12
RED, BLUE = mat('Rot', (0.9, 0.08, 0.06), rough=0.4), mat('Blau', (0.04, 0.25, 0.95), rough=0.4)
bits = []
N = 9
for gx in range(N):
    for gy in range(N):
        t = empty(f'Bit{gx}_{gy}', (12 + (gx - N / 2 + 0.5) * 0.42, (gy - N / 2 + 0.5) * 0.42, 0.25))
        add('cube', 'o', (0, 0, 0.05), (0.18, 0.18, 0.05), RED, parent=t)    # oben rot = 1
        add('cube', 'u', (0, 0, -0.05), (0.18, 0.18, 0.05), BLUE, parent=t)  # unten blau = 0
        t.rotation_euler.x = math.pi if (gx * 7 + gy * 3) % 3 == 0 else 0
        bits.append((gx, gy, t))
head3 = empty('Kopf3', (12, 0, 0.75))
add('cube', 'K3', (0, 0, 0), (0.22, 0.14, 0.06), COPPER, parent=head3)
add('cube', 'K3arm', (0.9, 0, 0.04), (0.8, 0.06, 0.02), GRAY, parent=head3)

# ---------------------------------------------------------------- Station 5: HDD vs. SSD bei x = 24
small = empty('HDDklein', (24, 1.1, 0))
add('cube', 'h', (0, 0, 0.12), (0.75, 0.52, 0.12), GRAY, parent=small)
add('cylinder', 'hp', (-0.15, 0, 0.26), (1, 1, 1), PLATTER, parent=small, radius=0.45, depth=0.02, vertices=64)
ssd = empty('SSD', (24, -0.9, 0))
add('cube', 'Platine', (0, 0, 0.06), (0.8, 0.3, 0.03), mat('PCB', (0.1, 0.45, 0.25), rough=0.6), parent=ssd)
for i in range(4):
    add('cube', f'Chip{i}', (-0.5 + i * 0.33, 0, 0.11), (0.13, 0.2, 0.025), DARK, parent=ssd)
add('cube', 'Stecker', (0.82, 0, 0.06), (0.04, 0.24, 0.02), mat('Gold', (0.95, 0.75, 0.3), metal=1, rough=0.25), parent=ssd)
warn = add('uv_sphere', 'Warnung', (24.95, 1.1, 0.75), (0.16, 0.16, 0.16), mat('Warn', (1.0, 0.25, 0.2), emit=4), segments=24, ring_count=12)

# ---------------------------------------------------------------- 3D-Schriften
def text(body, loc, size, m, rot=(math.radians(80), 0, 0), extrude=0.04):
    bpy.ops.object.text_add(location=loc, rotation=rot)
    t = bpy.context.object
    t.data.body = body
    t.data.size = size
    t.data.extrude = extrude
    t.data.bevel_depth = extrude * 0.25
    t.data.align_x, t.data.align_y = 'CENTER', 'CENTER'
    t.data.materials.append(m)
    return t


WHITE = mat('Weiss', (0.95, 0.95, 0.95), rough=0.4)
YEL = mat('Gelb', (1.0, 0.72, 0.05), rough=0.4)
rpm = text('7,200 RPM', (-0.2, 1.6, 0.9), 0.42, YEL)
text('1', (12 - 0.8, 1.2, 1.3), 0.75, RED, rot=(math.radians(80), 0, math.radians(25)), extrude=0.08)
text('0', (12 + 0.8, 1.2, 1.3), 0.75, BLUE, rot=(math.radians(80), 0, math.radians(25)), extrude=0.08)
text('HDD', (24, 0.25, 0.12), 0.34, WHITE, rot=(math.radians(50), 0, 0))
text('SSD', (24, -1.55, 0.12), 0.34, WHITE, rot=(math.radians(50), 0, 0))
gap = text('only ~3 nm!', (HEAD[0] + 0.12, HEAD[1] + 0.1, 0.47), 0.075, YEL, rot=(math.radians(75), 0, math.radians(137)), extrude=0.008)

# ---------------------------------------------------------------- Animation
end = S.frame_end
# Platter dreht sich die ganze Zeit (im Video langsamer als echt, damit man es sieht)
spin.rotation_euler.z = 0
spin.keyframe_insert('rotation_euler', index=2, frame=1)
spin.rotation_euler.z = -math.radians(140) * (end / FPS)
spin.keyframe_insert('rotation_euler', index=2, frame=end)
for fc in spin.animation_data.action.fcurves:
    for kp in fc.keyframe_points:
        kp.interpolation = 'LINEAR'
# Arm springt in Szene 2 und 4 hin und her
t2, t4 = STARTS[1], STARTS[3]
for dt, r in [(0, 0.6), (1.2, 0.35), (2.0, 0.85), (3.1, 0.45), (4.2, 0.8), (5.0, 0.5)]:
    key(pivot, F(t2 + dt), rotation_euler=(0, 0, math.radians(arm_angle(r))))
for dt, r in [(0.3, 0.6), (2.2, 0.6), (2.6, 0.4), (3.3, 0.8), (3.9, 0.55), (4.6, 0.7), (5.6, 0.6)]:
    key(pivot, F(t4 + dt), rotation_euler=(0, 0, math.radians(arm_angle(r))))
key(rpm, F(t2), scale=(0.01, 0.01, 0.01))
key(rpm, F(t2 + 0.6), scale=(1, 1, 1))
# Szene 3: Kopf fährt Zeile für Zeile über die Bits, jedes Bit klappt beim Darüberfahren um
t3, d3 = STARTS[2], DURS[2]
rows = [2, 4, 6]
for r_i, gy in enumerate(rows):
    y = (gy - N / 2 + 0.5) * 0.42
    a, b = t3 + 0.3 + r_i * (d3 - 0.6) / 3, t3 + 0.3 + (r_i + 1) * (d3 - 0.6) / 3 - 0.15
    key(head3, F(a), location=(12 - 2.0, y, 0.75))
    key(head3, F(b), location=(12 + 2.0, y, 0.75))
    for gx in range(N):
        tb = a + (b - a) * gx / (N - 1)
        t = [x for x in bits if x[0] == gx and x[1] == gy][0][2]
        r0 = t.rotation_euler.x
        key(t, F(tb) - 1, rotation_euler=(r0, 0, 0))
        key(t, F(tb) + 6, rotation_euler=(r0 + math.pi, 0, 0))
# Szene 5: kleine HDD wackelt (Stoß), Warnlicht pulsiert; SSD bleibt ruhig
t5 = STARTS[4]
for k in range(10):
    key(small, F(t5 + 1.0 + k * 0.08), location=(24 + (0.06 if k % 2 else -0.06), 1.1, 0))
key(small, F(t5 + 1.9), location=(24, 1.1, 0))
for k in range(8):
    key(warn, F(t5 + 0.8 + k * 0.4), scale=((0.2 if k % 2 else 0.12),) * 3)

# ---------------------------------------------------------------- Kamera: je Station Start → Ende, dazwischen Flug
bpy.ops.object.camera_add()
cam = bpy.context.object
S.camera = cam
cam.data.lens = 28
target = empty('Ziel', (0, 0, 0))
c = cam.constraints.new('TRACK_TO')
c.target = target
c.track_axis, c.up_axis = 'TRACK_NEGATIVE_Z', 'UP_Y'
hx, hy = HEAD[0], HEAD[1]
SHOTS = [  # (Kamera Anfang, Kamera Ende, Ziel Anfang, Ziel Ende)
    ((OX + 3.6, -5.6, 2.9), (OX + 2.6, -3.2, 1.7), (OX + 0.4, 0, 1.0), (OX + 1.3, 0, 0.8)),
    ((3.2, -5.4, 4.6), (2.0, -3.6, 3.0), (-0.1, 0, 0.2), (-0.2, 0, 0.3)),
    ((12 + 3.0, -4.6, 3.4), (12 + 2.0, -3.2, 2.6), (12, 0, 0.2), (12, 0.2, 0.3)),
    ((hx + 0.85, hy + 0.85, 0.72), (hx + 0.55, hy + 0.6, 0.52), (hx, hy, 0.34), (hx, hy, 0.36)),
    ((24, -3.4, 3.9), (24, -2.8, 3.3), (24, 0.15, 0.2), (24, 0.15, 0.25)),
    ((1.5, -3.8, 3.6), (0.4, -4.6, 6.2), (-0.2, 0, 0.2), (-0.2, 0, 0.2)),
]
for i, (c0, c1, z0, z1) in enumerate(SHOTS):
    a, b = STARTS[i], STARTS[i] + DURS[i]
    fly = 0.0 if i == 0 else 0.7  # erste 0,7 s: Flug von der vorigen Station
    key(cam, F(a + fly), location=c0)
    key(target, F(a + fly), location=z0)
    key(cam, F(b) - 1, location=c1)
    key(target, F(b) - 1, location=z1)
# Brennweite: Nahaufnahme in Szene 4 etwas länger
for i in range(len(SHOTS)):
    key(cam.data, F(STARTS[i] + (0 if i == 0 else 0.7)), lens=36 if i == 3 else 28)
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
