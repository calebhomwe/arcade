"""Renders the 3D set with Blender (bpy 5.x): python3 pieces.py OUTDIR [names...] ; SAMPLES env."""
import bpy, bmesh, math, os, sys
import numpy as np
from mathutils import Vector, Matrix
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shapes import *

OUT = sys.argv[1]; WANT = sys.argv[2:] or ['king', 'queen', 'rook', 'bishop', 'knight', 'pawn']
SAMPLES = int(os.environ.get('SAMPLES', '48')); RES = 256
ELEV = math.radians(27)
# one scale for all pieces so their relative sizes are true
SPAN = 1.29          # board squares across the 256 px frame
FOOT = 14            # px under the front of the foot

def new_obj(name, verts, faces):
    me = bpy.data.meshes.new(name); me.from_pydata(verts, [], faces); me.update()
    bm = bmesh.new(); bm.from_mesh(me)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(o); return o

def shade(o, ang=42):
    for p in o.data.polygons: p.use_smooth = True
    o.data.set_sharp_from_angle(angle=math.radians(ang))

def lathe(profile, seg=96):
    pts = smooth(profile, 7)
    V = []; F = []; rings = []
    for r, z in pts:
        if r < 1e-4:
            rings.append([len(V)]); V.append((0, 0, z))
        else:
            rings.append(list(range(len(V), len(V) + seg)))
            V += [(r * math.cos(2 * math.pi * i / seg), r * math.sin(2 * math.pi * i / seg), z) for i in range(seg)]
    for a, b in zip(rings, rings[1:]):
        for i in range(seg):
            j = (i + 1) % seg
            if len(a) > 1 and len(b) > 1: F.append((a[i], a[j], b[j], b[i]))
            elif len(a) > 1: F.append((a[i], a[j], b[0]))
            elif len(b) > 1: F.append((a[0], b[j], b[i]))
    o = new_obj('lathe', V, F); shade(o); return o

def box(size, loc, rot=(0, 0, 0), bevel=0.012):
    sx, sy, sz = (s / 2 for s in size)
    V = [(x, y, z) for x in (-sx, sx) for y in (-sy, sy) for z in (-sz, sz)]
    F = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
    o = new_obj('box', V, F); o.location = loc; o.rotation_euler = rot
    if bevel:
        m = o.modifiers.new('b', 'BEVEL'); m.width = bevel; m.segments = 3
    shade(o); return o

def ball(r, loc, scale=(1, 1, 1)):
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=32, v_segments=20, radius=r)
    me = bpy.data.meshes.new('ball'); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new('ball', me); bpy.context.collection.objects.link(o)
    o.location = loc; o.scale = scale; shade(o); return o

def cut(target, tool):
    m = target.modifiers.new('cut', 'BOOLEAN'); m.operation = 'DIFFERENCE'; m.object = tool; m.solver = 'EXACT'
    tool.hide_render = True; tool.hide_viewport = True

# ---------- the knight: a heightfield carved on the horse outline ----------
def seg_dist(P, line):
    d = np.full(len(P), 9.0)
    for a, b in zip(line, line[1:]):
        a = np.array(a); ab = np.array(b) - a
        t = np.clip(((P - a) @ ab) / max(ab @ ab, 1e-9), 0, 1)
        d = np.minimum(d, np.linalg.norm(P - a - t[:, None] * ab, axis=1))
    return d

def inside(P, poly):
    x, y = P[:, 0], P[:, 1]; c = np.zeros(len(P), bool)
    for (x1, y1), (x2, y2) in zip(poly, poly[1:] + poly[:1]):
        if y1 == y2: continue
        c ^= ((y1 > y) != (y2 > y)) & (x < (x2 - x1) * (y - y1) / (y2 - y1) + x1)
    return c

def horse():
    poly = smooth(HORSE, 6); h = .0042
    xs = np.arange(-.37, .29, h); zs = np.arange(.17, 1.0, h)
    X, Z = np.meshgrid(xs, zs); P = np.c_[X.ravel(), Z.ravel()]
    IN = inside(P, poly)
    d = seg_dist(P, poly + poly[:1])
    # half thickness: blend of control points (muzzle slim, jaw and neck full, ears thin)
    ctl = [(-.30, .55, .078), (-.22, .60, .082), (-.12, .72, .108), (-.03, .64, .132), (-.08, .80, .10),
           (-.05, .92, .050), (.06, .80, .095), (.18, .68, .085), (.22, .50, .09), (.04, .50, .125),
           (-.13, .35, .135), (.08, .30, .14), (0, .19, .16), (-.06, .50, .11)]
    w = np.array([np.exp(-(((P[:, 0] - x) ** 2 + (P[:, 1] - z) ** 2) / .0085)) + 1e-9 for x, z, _ in ctl])
    T = (w * np.array([c[2] for c in ctl])[:, None]).sum(0) / w.sum(0)
    R = .085
    u = np.clip(d / R, 0, 1)
    t = T * (.30 + .70 * np.sqrt(1 - (1 - u) ** 2))
    t = np.where(d < h, t * .9, t)
    g = lambda dd, s: np.exp(-(dd / s) ** 2)
    # jaw disc: a raised cheek with a crisp edge under it
    cx, cz, cr = CHEEK
    rr = np.hypot(P[:, 0] - cx, P[:, 1] - cz)
    t += .020 / (1 + np.exp((rr - cr) / .007))
    arc = [(cx + cr * 1.08 * math.cos(a), cz + cr * 1.08 * math.sin(a)) for a in np.linspace(math.radians(95), math.radians(365), 30)]
    t -= .013 * g(seg_dist(P, arc), .009)
    # mane: its own thinner slab, deeply grooved into locks
    mane = smooth(MANE, 6)
    back = inside(P, mane + [(.40, .39), (.40, .93), (0, .93)])
    t = np.where(back, t * .80 + .004, t)
    t -= .022 * g(seg_dist(P, mane), .010)
    for L in LOCKS: t -= .020 * g(seg_dist(P, smooth(L, 6)), .0085)
    # face
    ed = np.hypot(P[:, 0] - EYE[0], (P[:, 1] - EYE[1]) * 1.25)
    t -= .030 * g(ed, .030)
    brow = smooth([(EYE[0] - .048, EYE[1] + .012), (EYE[0], EYE[1] + .038), (EYE[0] + .050, EYE[1] + .014)], 6)
    t += .018 * g(seg_dist(P, brow), .012)
    t -= .030 * g(np.hypot(P[:, 0] - NOSTRIL[0], P[:, 1] - NOSTRIL[1]), .017)
    ring = [(NOSTRIL[0] + .033 * math.cos(a), NOSTRIL[1] + .033 * math.sin(a)) for a in np.linspace(-.3, 3.6, 16)]
    t += .008 * g(seg_dist(P, ring), .010)
    t -= .024 * g(seg_dist(P, smooth(MOUTH, 6)), .0065)
    t -= .016 * g(seg_dist(P, smooth([(-.072, .945), (-.050, .895), (-.052, .862)], 6)), .011)   # ear hollow
    t -= .010 * g(seg_dist(P, smooth([(-.24, .64), (-.17, .655), (-.10, .70)], 6)), .016)          # face bone
    t -= .010 * g(seg_dist(P, smooth([(-.04, .49), (.03, .42), (.05, .33), (.00, .24)], 6)), .020)  # neck muscle
    t = np.maximum(t, .006)
    # snap boundary grid points onto the outline
    ny, nx = X.shape; INg = IN.reshape(ny, nx)
    keep = INg[:-1, :-1] | INg[1:, :-1] | INg[:-1, 1:] | INg[1:, 1:]
    used = np.zeros((ny, nx), bool)
    for a, b in ((0, 0), (1, 0), (0, 1), (1, 1)): used[a:ny - 1 + a, b:nx - 1 + b] |= keep
    used = used.ravel()
    Q = np.array(poly)
    Pm = P.copy()
    for i in np.where(used & ~IN)[0]:
        Pm[i] = Q[np.argmin(((Q - P[i]) ** 2).sum(1))]; t[i] = .012
    front = -np.ones(len(P), int); rear = front.copy(); V = []
    for i in np.where(used)[0]:
        front[i] = len(V); V.append((Pm[i, 0], -t[i], Pm[i, 1]))
        rear[i] = len(V); V.append((Pm[i, 0], t[i], Pm[i, 1]))
    F = []; K = {}
    for j in range(ny - 1):
        for i in range(nx - 1):
            if not keep[j, i]: continue
            q = (j * nx + i, j * nx + i + 1, (j + 1) * nx + i + 1, (j + 1) * nx + i)
            F.append(tuple(int(front[k]) for k in q)); F.append(tuple(int(rear[k]) for k in q[::-1]))
            for a, b in zip(q, q[1:] + q[:1]):
                k = (min(a, b), max(a, b)); K[k] = K.get(k, []) + [(a, b)]
    for k, e in K.items():
        if len(e) == 1:
            a, b = e[0]; F.append((int(front[b]), int(front[a]), int(rear[a]), int(rear[b])))
    o = new_obj('horse', V, F)
    m = o.modifiers.new('r', 'REMESH'); m.mode = 'VOXEL'; m.voxel_size = .0055; m.use_smooth_shade = True
    s = o.modifiers.new('s', 'SMOOTH'); s.iterations = 3; s.factor = .6
    parts = [o]
    parts.append(ball(.023, (EYE[0], -.085, EYE[1] - .002), (1.15, .8, .85)))
    # the far ear, peeking past the near one
    e = lathe([(0, 0, 1), (.032, .012), (.030, .050), (.017, .092), (0, .125, 1)], 32)
    e.location = (-.012, .045, .855); e.rotation_euler = (0, math.radians(8), 0); parts.append(e)
    turn = Matrix.Rotation(math.radians(14), 4, 'Z')
    for q in parts:
        q.location = turn @ Vector(q.location)
        q.rotation_euler.z += math.radians(14)
    return parts

def build(name):
    if name == 'knight':
        return [lathe(KNIGHT_BASE)] + horse()
    body = lathe(LATHE[name]); parts = [body]
    if name == 'king':
        parts += [box((.082, .075, .235), (0, 0, 1.05), bevel=.016), box((.225, .070, .080), (0, 0, 1.072), bevel=.016),
                  ball(.047, (0, 0, .945), (1, 1, .7))]
    if name == 'queen':
        for i in range(7):
            a = math.radians(-90 + i * 360 / 7); c, s = math.cos(a), math.sin(a)
            sp = lathe([(0, 0, 1), (.058, .004), (.040, .055), (.016, .125, 1), (0, .13, 1)], 24)
            sp.location = (.175 * c, .175 * s, .848); sp.rotation_euler = (math.radians(-15) * s, math.radians(15) * c, 0)
            parts += [sp, ball(.035, (.210 * c, .210 * s, .985))]
        parts.append(ball(.06, (0, 0, 1.0)))
        parts.append(lathe([(0, .9, 1), (.06, .92), (.03, .97), (0, .98, 1)], 24))
    if name == 'bishop':
        cut(body, box((.052, .6, .30), (.085, -.06, .752), (0, math.radians(40), 0), bevel=.006))
    if name == 'rook':
        for i in range(5):
            cut(body, box((.092, .24, .13), (0, 0, 0), bevel=.008))
            t = body.modifiers[-1].object
            a = math.radians(-90 + 36 + i * 72)
            t.location = (.21 * math.cos(a), .21 * math.sin(a), .718); t.rotation_euler = (0, 0, a - math.pi / 2)
    for p in parts:   # a touch chunkier so they read on a small phone square
        p.location.x *= 1.08; p.location.y *= 1.08
        p.scale = (p.scale[0] * 1.08, p.scale[1] * 1.08, p.scale[2])
    for p in parts:
        t = [m.object for m in p.modifiers if m.type == 'BOOLEAN']
        for q in t:
            q.location.x *= 1.08; q.location.y *= 1.08; q.scale = (1.08, 1.08, 1)
    return parts

# ---------- woods, lights, camera ----------
def srgb(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4 for v in c) + (1,)

def wood(name, cols, rough, coat):
    m = bpy.data.materials.new(name); m.use_nodes = True
    N = m.node_tree.nodes; L = m.node_tree.links; N.clear()
    out = N.new('ShaderNodeOutputMaterial'); bs = N.new('ShaderNodeBsdfPrincipled')
    geo = N.new('ShaderNodeNewGeometry')
    mp = N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (13, 13, 1.6)
    mp.inputs['Rotation'].default_value = (math.radians(7), math.radians(-5), 0)
    no = N.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = 1.6; no.inputs['Detail'].default_value = 5; no.inputs['Roughness'].default_value = .62; no.inputs['Distortion'].default_value = .6
    cr = N.new('ShaderNodeValToRGB'); el = cr.color_ramp.elements
    el[0].position = .34; el[0].color = srgb(cols[0]); el[1].position = .68; el[1].color = srgb(cols[2])
    mid = el.new(.50); mid.color = srgb(cols[1])
    L.new(geo.outputs['Position'], mp.inputs['Vector']); L.new(mp.outputs['Vector'], no.inputs['Vector'])
    L.new(no.outputs['Fac'], cr.inputs['Fac']); L.new(cr.outputs['Color'], bs.inputs['Base Color'])
    bs.inputs['Roughness'].default_value = rough
    bs.inputs['Coat Weight'].default_value = coat; bs.inputs['Coat Roughness'].default_value = .12
    L.new(bs.outputs['BSDF'], out.inputs['Surface']); return m

def setup():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.render.engine = 'CYCLES'; sc.cycles.samples = SAMPLES; sc.cycles.use_denoising = True
    sc.render.resolution_x = sc.render.resolution_y = RES; sc.render.film_transparent = True
    sc.render.threads_mode = 'FIXED'; sc.render.threads = 2
    sc.view_settings.view_transform = 'Standard'
    sc.render.image_settings.color_mode = 'RGBA'
    w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True
    bg = w.node_tree.nodes['Background']; bg.inputs['Color'].default_value = (.55, .50, .46, 1); bg.inputs['Strength'].default_value = .55
    def area(name, pos, energy, size, col):
        l = bpy.data.lights.new(name, 'AREA'); l.energy = energy; l.size = size; l.color = col
        o = bpy.data.objects.new(name, l); sc.collection.objects.link(o); o.location = pos
        o.rotation_euler = (Vector((0, 0, .5)) - Vector(pos)).to_track_quat('-Z', 'Y').to_euler(); return o
    area('key', (-2.2, -1.9, 2.6), 76, 1.3, (1, .95, .87))
    area('fill', (2.4, -2.0, .7), 14, 2.0, (.86, .90, 1))
    area('rim', (1.7, 1.6, 1.7), 75, .7, (1, .97, .92))
    area('rim2', (-1.9, 1.5, 1.0), 30, .7, (.9, .94, 1))
    cam = bpy.data.cameras.new('c'); cam.type = 'ORTHO'; cam.ortho_scale = SPAN
    o = bpy.data.objects.new('c', cam); sc.collection.objects.link(o); sc.camera = o
    ppu = RES / SPAN
    # image centre relative to the foot's ground point, in camera-up units
    up = (RES / 2 - FOOT) / ppu - .31 * math.sin(ELEV)
    look = Vector((0, 0, up / math.cos(ELEV)))
    o.location = look + Vector((0, -math.cos(ELEV), math.sin(ELEV))) * 5
    o.rotation_euler = (math.radians(90) - ELEV, 0, 0)

for name in WANT:
    for colour in ('w', 'b'):
        setup()
        mat = wood('maple', ('e2bd84', 'f0d5a6', 'f8e6c2'), .28, .35) if colour == 'w' else wood('walnut', ('24130b', '3b2113', '55321c'), .22, .55)
        parts = build(name)
        for p in parts:
            p.data.materials.clear(); p.data.materials.append(mat)
        bpy.context.scene.render.filepath = f'{OUT}/{colour}_{name}.png'
        bpy.ops.render.render(write_still=True)
        print('done', colour, name, flush=True)
