"""Chloe's Kitchen: the picture workshop. Everything you see in the game is modelled and lit by these scripts in Blender (Cycles).
Works with the free Blender Python module:  pip install bpy==5.2.6 pillow numpy scikit-image
usage: python make.py NAME [NAME...]   (see make.py)"""
import bpy, bmesh, math, random, os, sys, json, contextlib
import numpy as np
from mathutils import Vector, Matrix, Euler, noise
pi = math.pi; TAU = 2 * pi
OUT = os.environ.get('ART_OUT', '/home/claude/work/chloe_art/r')
Q = float(os.environ.get('ART_Q', '1'))          # 0.4 = quick look
SPP = int(os.environ.get('ART_SPP', '0'))

# ------------------------------------------------------------------ colour
def lin(h):
    h = h.lstrip('#'); h = h if len(h) == 6 else ''.join(x * 2 for x in h); c = [int(h[i:i+2], 16) / 255 for i in (0, 2, 4)]
    return tuple(x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in c) + (1.,)
def mixh(a, b, t):
    A = [int(a.lstrip('#')[i:i+2], 16) for i in (0, 2, 4)]; B = [int(b.lstrip('#')[i:i+2], 16) for i in (0, 2, 4)]
    return '#%02x%02x%02x' % tuple(round(x + (y - x) * t) for x, y in zip(A, B))

# ------------------------------------------------------------------ scene
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.preferences.addon_enable(module='cycles')
    s = bpy.context.scene; s.render.engine = 'CYCLES'; c = s.cycles
    c.device = 'CPU'; c.samples = SPP or 12; c.use_adaptive_sampling = False
    c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.denoising_input_passes = 'RGB_ALBEDO_NORMAL'; c.denoising_prefilter = 'ACCURATE'
    c.max_bounces = 4; c.diffuse_bounces = 2; c.glossy_bounces = 2; c.transmission_bounces = 4; c.transparent_max_bounces = 10
    c.caustics_reflective = False; c.caustics_refractive = False; c.sample_clamp_indirect = 4; c.blur_glossy = .6
    s.render.film_transparent = True; s.render.threads_mode = 'AUTO'; s.render.use_persistent_data = False
    s.view_settings.view_transform = 'Khronos PBR Neutral'; s.view_settings.look = 'None'; s.view_settings.exposure = .16; s.view_settings.gamma = 1
    s.render.image_settings.file_format = 'PNG'; s.render.image_settings.color_mode = 'RGBA'; s.render.image_settings.color_depth = '8'
    s.render.filter_size = 1.2
    _mats.clear(); return s

def world(top='#fff6ec', bottom='#ffd9c2', horizon='#fff0ea', k=.62):
    """soft room light: warm bounce from below, clean light from above, two softboxes that only the shine sees"""
    w = bpy.data.worlds.new('w'); bpy.context.scene.world = w; w.use_nodes = True; n = w.node_tree; n.nodes.clear(); L = n.links.new
    o = n.nodes.new('ShaderNodeOutputWorld'); b = n.nodes.new('ShaderNodeBackground'); r = n.nodes.new('ShaderNodeValToRGB'); g = n.nodes.new('ShaderNodeTexCoord'); sx = n.nodes.new('ShaderNodeSeparateXYZ'); mp = n.nodes.new('ShaderNodeMapRange')
    L(g.outputs['Generated'], sx.inputs[0]); L(sx.outputs[2], mp.inputs[0]); mp.inputs[1].default_value = -1; mp.inputs[2].default_value = 1
    L(mp.outputs[0], r.inputs[0]); e = r.color_ramp.elements; e[0].color = lin(bottom); e[0].position = .3; e[1].color = lin(top); e[1].position = .85; m = r.color_ramp.elements.new(.52); m.color = lin(horizon)
    L(r.outputs[0], b.inputs[0]); lp = n.nodes.new('ShaderNodeLightPath'); mr = n.nodes.new('ShaderNodeMapRange'); L(lp.outputs['Is Glossy Ray'], mr.inputs[0]); mr.inputs[3].default_value = k; mr.inputs[4].default_value = k * .42
    L(mr.outputs[0], b.inputs[1]); L(b.outputs[0], o.inputs[0])

def area(loc, target, size, power, col='#ffffff', sy=None, shape=None):
    d = bpy.data.lights.new('a', 'AREA'); d.energy = power; d.color = lin(col)[:3]; d.size = size
    if sy: d.shape = 'RECTANGLE'; d.size_y = sy
    if shape: d.shape = shape
    o = bpy.data.objects.new('a', d); bpy.context.collection.objects.link(o); o.location = loc
    o.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); return o

def studio(size=1., center=(0, 0, 0), key=1., fill=1., rim=1., world_k=.5, warm='#fff0dc', gloss=1.):
    """size = rough radius of the thing being photographed"""
    s = size; c = Vector(center); world(k=world_k)
    p = lambda x, y, z: tuple(c + Vector((x, y, z)) * s)
    area(p(-3.0, -2.7, 4.4), c, 2.3 * s, 250 * s * s * key, warm, shape='DISK')                              # key: upper left, front
    a = area(p(4.4, -2.2, 2.2), c, 3.6 * s, 34 * s * s * fill, '#ffdfe8'); a.visible_glossy = False          # fill: right, a little pink, not seen in the shine
    area(p(2.6, 4.0, 3.0), c, 1.5 * s, 95 * s * s * rim, '#fff4e4', shape='DISK')                            # rim: behind right
    a = area(p(-.4, .8, 5.4), c, 3 * s, 34 * s * s * fill, '#ffffff'); a.visible_glossy = False              # from above

VIEWS = {'work': 62, 'front': 24, 'pick': 34, 'flat': 5, 'top': 86, 'hero': 18}
def camera(center, W, H, px, view='front', yaw=0, lens_deg=16):
    """W x H units seen at the centre distance, px wide"""
    s = bpy.context.scene; e = math.radians(VIEWS[view] if isinstance(view, str) else view)
    d = bpy.data.cameras.new('c'); o = bpy.data.objects.new('c', d); bpy.context.collection.objects.link(o)
    big = max(W, H); d.sensor_fit = 'AUTO'; d.angle = math.radians(lens_deg); dist = big / 2 / math.tan(math.radians(lens_deg) / 2)
    v = Vector((math.sin(yaw) * math.cos(e), -math.cos(yaw) * math.cos(e), math.sin(e))); o.location = Vector(center) + v * dist
    o.rotation_euler = (-v).to_track_quat('-Z', 'Y').to_euler(); d.clip_end = 1000; d.clip_start = .01
    s.camera = o; s.render.resolution_x = max(8, round(px * Q)); s.render.resolution_y = max(8, round(px * Q * H / W)); s.render.resolution_percentage = 100
    bpy.context.view_layer.update(); return o

def pts_of(objs):
    dg = bpy.context.evaluated_depsgraph_get(); out = []
    for o in objs:
        if o.type not in ('MESH', 'CURVE', 'SURFACE', 'META', 'FONT'): continue
        e = o.evaluated_get(dg)
        try: m = e.to_mesh()
        except RuntimeError: continue
        if m is None or not len(m.vertices): continue
        a = np.empty(len(m.vertices) * 3, dtype=np.float32); m.vertices.foreach_get('co', a); a = a.reshape(-1, 3)
        if len(a) > 6000: a = a[::len(a) // 6000 + 1]
        M = np.array(o.matrix_world); out.append(a @ M[:3, :3].T + M[:3, 3]); e.to_mesh_clear()
    return np.concatenate(out) if out else np.zeros((1, 3))

def frame_for(objs, view='front', yaw=0, pad=.035, lens_deg=16):
    """centre and size of the frame that just holds the objects from that view (solved with the real perspective)"""
    P = pts_of(objs); e = math.radians(VIEWS[view] if isinstance(view, str) else view)
    v = np.array((math.sin(yaw) * math.cos(e), -math.cos(yaw) * math.cos(e), math.sin(e))); r = np.array((math.cos(yaw), math.sin(yaw), 0)); u = np.cross(v, r)
    c = (P.min(0) + P.max(0)) / 2; W = H = 1
    for _ in range(12):
        big = max(W, H); dist = big / 2 / math.tan(math.radians(lens_deg) / 2); q = P - c; z = dist - q @ v; X = (q @ r) / z * dist; Y = (q @ u) / z * dist
        W = X.max() - X.min(); H = Y.max() - Y.min(); c = c + r * (X.max() + X.min()) / 2 + u * (Y.max() + Y.min()) / 2
    k = 1 + 2 * pad; return tuple(c), W * k, H * k

# ------------------------------------------------------------------ materials
_mats = {}
def mat(key, col='#ffffff', rough=.45, sss=0., sss_col=None, sss_r=.1, coat=0., coat_r=.08, metal=0., trans=0., ior=1.45, sheen=0., sheen_col=None, emit=0.,
        mottle=None, bump=None, ramp=None, spec=.5, alpha=1., thin=False, coat_col=None):
    """mottle: [(colour, scale, amount, detail)], bump: [(scale, strength, detail)], sss_r in units"""
    if key in _mats: return _mats[key]
    m = bpy.data.materials.new(key); m.use_nodes = True; nt = m.node_tree; b = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'); I = b.inputs; L = nt.links.new; N = nt.nodes.new
    I['Base Color'].default_value = lin(col); I['Roughness'].default_value = rough; I['Metallic'].default_value = metal; I['IOR'].default_value = ior; I['Specular IOR Level'].default_value = spec
    I['Coat Weight'].default_value = coat; I['Coat Roughness'].default_value = coat_r
    if coat_col: I['Coat Tint'].default_value = lin(coat_col)
    I['Transmission Weight'].default_value = trans; I['Alpha'].default_value = alpha
    if thin: I['Thin Wall'].default_value = True
    if sss:
        c = lin(sss_col or col); I['Subsurface Weight'].default_value = sss; I['Subsurface Radius'].default_value = (max(.05, c[0]), max(.03, c[1]), max(.03, c[2])); I['Subsurface Scale'].default_value = sss_r; b.subsurface_method = 'BURLEY'
    if sheen: I['Sheen Weight'].default_value = sheen; I['Sheen Tint'].default_value = lin(sheen_col or '#ffffff'); I['Sheen Roughness'].default_value = .4
    if emit: I['Emission Color'].default_value = lin(col); I['Emission Strength'].default_value = emit
    tc = N('ShaderNodeTexCoord'); cur = None
    for t in (mottle or []):
        c2, sc, am = t[:3]; det = t[3] if len(t) > 3 else 3
        nz = N('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = sc; nz.inputs['Detail'].default_value = det; L(tc.outputs['Object'], nz.inputs['Vector'])
        r = N('ShaderNodeMapRange'); r.inputs[1].default_value = .42; r.inputs[2].default_value = .68; r.inputs[4].default_value = am; L(nz.outputs[0], r.inputs[0])
        mx = N('ShaderNodeMix'); mx.data_type = 'RGBA'; L(r.outputs[0], mx.inputs[0])
        if cur is None: mx.inputs[6].default_value = lin(col)
        else: L(cur, mx.inputs[6])
        mx.inputs[7].default_value = lin(c2); cur = mx.outputs[2]
    if cur is not None: L(cur, I['Base Color'])
    nrm = None
    for t in (bump or []):
        sc, st = t[:2]; det = t[2] if len(t) > 2 else 2
        nz = N('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = sc; nz.inputs['Detail'].default_value = det; L(tc.outputs['Object'], nz.inputs['Vector'])
        bp = N('ShaderNodeBump'); bp.inputs['Strength'].default_value = st; bp.inputs['Distance'].default_value = .02; L(nz.outputs[0], bp.inputs['Height'])
        if nrm is not None: L(nrm, bp.inputs['Normal'])
        nrm = bp.outputs[0]
    if nrm is not None: L(nrm, I['Normal'])
    _mats[key] = m; m['bsdf'] = b.name; return m
def bsdf(m): return next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED')
def vcol(m, name='Col', mul=None):
    """use the mesh's painted colours (attribute) as base colour; keeps mottling as a multiply if given"""
    nt = m.node_tree; b = bsdf(m); a = nt.nodes.new('ShaderNodeVertexColor'); a.layer_name = name; I = b.inputs['Base Color']
    nt.links.new(a.outputs[0], I); return m

# ------------------------------------------------------------------ meshes
def link(o): bpy.context.collection.objects.link(o); return o
def mesh(name, V, F, m=None, smooth=True):
    me = bpy.data.meshes.new(name); me.from_pydata([tuple(map(float, v)) for v in V], [], [tuple(map(int, f)) for f in F]); me.update()
    o = link(bpy.data.objects.new(name, me))
    if smooth: me.shade_smooth()
    if m: me.materials.append(m)
    return o
def meshnp(name, V, F, m=None, col=None, smooth=True):
    """fast path for big triangle or quad arrays"""
    me = bpy.data.meshes.new(name); V = np.asarray(V, np.float32); F = np.asarray(F, np.int32); k = F.shape[1]
    me.vertices.add(len(V)); me.vertices.foreach_set('co', V.ravel()); me.loops.add(F.size); me.loops.foreach_set('vertex_index', F.ravel())
    me.polygons.add(len(F)); me.polygons.foreach_set('loop_start', np.arange(0, F.size, k, dtype=np.int32)); me.polygons.foreach_set('loop_total', np.full(len(F), k, dtype=np.int32)); me.update(calc_edges=True); me.validate()
    if col is not None:
        a = me.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT'); c = np.ones((len(V), 4), np.float32); c[:, :3] = col[:, :3]; a.data.foreach_set('color', c.ravel())
    o = link(bpy.data.objects.new(name, me))
    if smooth: me.shade_smooth()
    if m: me.materials.append(m)
    return o
def paint(o, fn):
    """fn(co ndarray Nx3) -> Nx3 linear colours, stored on the mesh"""
    me = o.data; n = len(me.vertices); a = np.empty(n * 3, np.float32); me.vertices.foreach_get('co', a); P = a.reshape(-1, 3); c = np.ones((n, 4), np.float32); c[:, :3] = fn(P)
    at = me.color_attributes.get('Col') or me.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT'); at.data.foreach_set('color', c.ravel()); return o
def warp(o, fn):
    """fn(P Nx3) -> Nx3 moves the points"""
    me = o.data; n = len(me.vertices); a = np.empty(n * 3, np.float32); me.vertices.foreach_get('co', a); P = np.asarray(fn(a.reshape(-1, 3).copy()), np.float32); me.vertices.foreach_set('co', P.ravel()); me.update(); return o
def put(o, loc=(0, 0, 0), rot=(0, 0, 0), sc=1):
    o.location = loc; o.rotation_euler = rot; o.scale = (sc,) * 3 if not hasattr(sc, '__len__') else sc; return o
def bake(o):
    """apply place, turn and size to the points"""
    bpy.context.view_layer.update(); o.data.transform(o.matrix_world); o.matrix_world = Matrix.Identity(4); return o
def sub(o, n=2): x = o.modifiers.new('s', 'SUBSURF'); x.levels = x.render_levels = n; return o
def bev(o, r, n=4, ang=.6): x = o.modifiers.new('b', 'BEVEL'); x.width = r; x.segments = n; x.limit_method = 'ANGLE'; x.angle_limit = ang; x.harden_normals = False; return o
def solid(o, t, off=-1): x = o.modifiers.new('t', 'SOLIDIFY'); x.thickness = t; x.offset = off; return o
def lathe(name, prof, m=None, seg=64, close=True, ang=TAU, wob=None):
    """prof: [(r,z)...] from bottom to top, smoothed as given"""
    V = []; F = []; n = len(prof)
    for i in range(seg):
        a = ang * i / seg
        for r, z in prof:
            k = wob(a, r, z) if wob else 1; V.append((r * k * math.cos(a), r * k * math.sin(a), z))
    for i in range(seg if ang >= TAU - 1e-6 else seg - 1):
        j = (i + 1) % seg
        for k in range(n - 1):
            F.append((i * n + k, j * n + k, j * n + k + 1, i * n + k + 1))
    o = mesh(name, V, F, m)
    bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(o.data); bm.free(); o.data.shade_smooth(); return o
def spline(P, n=12, closed=False):
    """Catmull-Rom through the points -> dense list"""
    P = [np.array(p, float) for p in P]; m = len(P); out = []
    for i in range(m if closed else m - 1):
        p0 = P[(i - 1) % m] if closed or i > 0 else P[0] * 2 - P[1]; p1 = P[i]; p2 = P[(i + 1) % m]; p3 = P[(i + 2) % m] if closed or i + 2 < m else P[-1] * 2 - P[-2]
        for k in range(n):
            t = k / n; out.append(.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (-p0 + 3 * p1 - 3 * p2 + p3) * t ** 3))
    if not closed: out.append(P[-1])
    return out
def tube(name, P, R, m=None, seg=20, n=10, closed=False, caps=True, flat=1.):
    """round bar through points P, radius R (number or one per point). flat squashes it across"""
    if not hasattr(R, '__len__'): R = [R] * len(P)
    S = spline([tuple(p) + (r,) for p, r in zip(P, R)], n, closed); C = [Vector(s[:3]) for s in S]; Rr = [max(1e-4, s[3]) for s in S]; k = len(C); V = []; F = []
    T = [((C[(i + 1) % k] if closed or i < k - 1 else C[i]) - (C[i - 1] if closed or i > 0 else C[i])).normalized() for i in range(k)]
    up = Vector((0, 0, 1)) if abs(T[0].z) < .9 else Vector((1, 0, 0)); u = T[0].cross(up).normalized()
    for i in range(k):
        u = (u - T[i] * u.dot(T[i])).normalized(); w = T[i].cross(u)
        for j in range(seg):
            a = TAU * j / seg; V.append(C[i] + (u * math.cos(a) + w * math.sin(a) * flat) * Rr[i])
    for i in range(k if closed else k - 1):
        for j in range(seg): a, b = i * seg + j, i * seg + (j + 1) % seg; c, d = ((i + 1) % k) * seg + (j + 1) % seg, ((i + 1) % k) * seg + j; F.append((a, b, c, d))
    if caps and not closed:
        for e, s in ((0, -1), (k - 1, 1)):              # rounded ends
            base = e * seg; prev = [base + j for j in range(seg)]; r = Rr[e]; t = T[e] * s
            for q in range(1, 5):
                f = q / 5 * pi / 2; row = []
                for j in range(seg): v = Vector(V[base + j]) - C[e]; V.append(C[e] + v * math.cos(f) + t * r * math.sin(f)); row.append(len(V) - 1)
                for j in range(seg): F.append((prev[j], prev[(j + 1) % seg], row[(j + 1) % seg], row[j]) if s > 0 else (prev[(j + 1) % seg], prev[j], row[j], row[(j + 1) % seg]))
                prev = row
            V.append(C[e] + t * r); tip = len(V) - 1
            for j in range(seg): F.append((prev[j], prev[(j + 1) % seg], tip) if s > 0 else (prev[(j + 1) % seg], prev[j], tip))
    return mesh(name, V, F, m)
def ball(name, r=1, m=None, seg=48, rings=32, sc=(1, 1, 1)):
    V = [(0, 0, -r)]; F = []
    for i in range(1, rings):
        p = pi * i / rings - pi / 2
        for j in range(seg): a = TAU * j / seg; V.append((r * math.cos(p) * math.cos(a), r * math.cos(p) * math.sin(a), r * math.sin(p)))
    V.append((0, 0, r)); T = len(V) - 1
    for j in range(seg): F.append((0, 1 + (j + 1) % seg, 1 + j)); F.append((T, 1 + (rings - 2) * seg + j, 1 + (rings - 2) * seg + (j + 1) % seg))
    for i in range(rings - 2):
        for j in range(seg): a = 1 + i * seg + j; b = 1 + i * seg + (j + 1) % seg; F.append((a, b, b + seg, a + seg))
    o = mesh(name, [(x * sc[0], y * sc[1], z * sc[2]) for x, y, z in V], F, m); return o
def rbox(name, w, d, h, r=.08, m=None, seg=5, z0=None):
    """rounded box; z0 = height of its underside (default centred)"""
    V = [(x * w / 2, y * d / 2, z * h / 2) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)]; F = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
    o = mesh(name, V, F, m)
    if z0 is not None: warp(o, lambda P: P + np.array((0, 0, z0 + h / 2)))
    if r: bev(o, min(r, w / 2.01, d / 2.01, h / 2.01), seg)
    return o
def prism(name, outline, h, r=.05, m=None, seg=4, z0=0):
    """a flat shape (list of x,y) given thickness and rounded edges: biscuits, cutters, icons"""
    n = len(outline); V = [(x, y, z0) for x, y in outline] + [(x, y, z0 + h) for x, y in outline]; F = [tuple(range(n))[::-1], tuple(range(n, 2 * n))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)]
    o = mesh(name, V, F, m); bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(o.data); bm.free()
    if r: bev(o, r, seg, .5)
    return o
def curve2(P, n=10): return [tuple(p) for p in spline(P, n, True)]

# ------------------------------------------------------------------ soft solids (distance fields -> mesh): faces, hands, dough, anything that melts together
class Field:
    """min over soft unions on a grid. Colours can be painted per part."""
    def __init__(s, lo, hi, res):
        s.lo = np.array(lo, float); s.hi = np.array(hi, float); n = np.maximum(2, np.round((s.hi - s.lo) / res).astype(int) + 1); s.res = res
        s.x, s.y, s.z = np.meshgrid(*[np.arange(n[i]) * res + s.lo[i] for i in range(3)], indexing='ij', sparse=False); s.x = s.x.astype(np.float32); s.y = s.y.astype(np.float32); s.z = s.z.astype(np.float32); s.d = np.full(s.x.shape, 1e3, np.float32)
    def add(s, d, k=.05): s.d = smin(s.d, d.astype(np.float32), k); return s
    def cut(s, d, k=.05): s.d = -smin(-s.d, d.astype(np.float32), k); return s
    def ell(s, c, r, R=None):
        x, y, z = s.x - c[0], s.y - c[1], s.z - c[2]
        if R is not None:
            M = np.array(R.to_matrix() if hasattr(R, 'to_matrix') else Euler(R).to_matrix()); x, y, z = (M[0, 0] * x + M[1, 0] * y + M[2, 0] * z, M[0, 1] * x + M[1, 1] * y + M[2, 1] * z, M[0, 2] * x + M[1, 2] * y + M[2, 2] * z)
        a = np.sqrt((x / r[0]) ** 2 + (y / r[1]) ** 2 + (z / r[2]) ** 2); b = np.sqrt((x / r[0] ** 2) ** 2 + (y / r[1] ** 2) ** 2 + (z / r[2] ** 2) ** 2) + 1e-9; return a * (a - 1) / b
    def cap(s, a, b, ra, rb=None):
        rb = ra if rb is None else rb; a = np.array(a, float); b = np.array(b, float); v = b - a; L2 = float(v @ v) + 1e-9; h = np.clip(((s.x - a[0]) * v[0] + (s.y - a[1]) * v[1] + (s.z - a[2]) * v[2]) / L2, 0, 1)
        return np.sqrt((s.x - a[0] - h * v[0]) ** 2 + (s.y - a[1] - h * v[1]) ** 2 + (s.z - a[2] - h * v[2]) ** 2) - (ra + (rb - ra) * h)
    def path(s, P, R, k=None):
        R = R if hasattr(R, '__len__') else [R] * len(P); d = s.cap(P[0], P[1], R[0], R[1])
        for i in range(1, len(P) - 1): d = np.minimum(d, s.cap(P[i], P[i + 1], R[i], R[i + 1])) if not k else smin(d, s.cap(P[i], P[i + 1], R[i], R[i + 1]), k)
        return d
    def box(s, c, h, r=0):
        x, y, z = np.abs(s.x - c[0]) - h[0] + r, np.abs(s.y - c[1]) - h[1] + r, np.abs(s.z - c[2]) - h[2] + r
        return np.sqrt(np.maximum(x, 0) ** 2 + np.maximum(y, 0) ** 2 + np.maximum(z, 0) ** 2) + np.minimum(np.maximum(x, np.maximum(y, z)), 0) - r
    def mesh(s, name, m=None, iso=0, col=None, smooth=0):
        from skimage.measure import marching_cubes
        V, F, _, _ = marching_cubes(s.d, iso, spacing=(s.res,) * 3); V = V + s.lo; o = meshnp(name, V, F[:, ::-1], m)
        if smooth: x = o.modifiers.new('sm', 'SMOOTH'); x.factor = .5; x.iterations = smooth
        if col is not None: paint(o, col)
        return o
def smin(a, b, k):
    if k <= 0: return np.minimum(a, b)
    h = np.maximum(k - np.abs(a - b), 0) / k; return np.minimum(a, b) - h * h * h * k / 6
def fbm(P, sc=1., seed=0., oct=3):
    """smooth noise, about -1..1, for many points at once"""
    out = np.zeros(len(P)); a = 1.; f = sc
    for o in range(oct):
        q = P * f + seed * 17.13 + o * 5.7
        out += a * (np.sin(q[:, 0] * 1.7 + 1.3 * np.sin(q[:, 1] * 1.1 + o)) * np.sin(q[:, 1] * 1.9 + 1.2 * np.sin(q[:, 2] * 1.3)) + np.sin(q[:, 2] * 1.6 + 1.1 * np.sin(q[:, 0] * 1.2 + 2 * o))) * .5; a *= .5; f *= 2.1
    return out

# ------------------------------------------------------------------ painted shapes
def hexl(h): return np.array(lin(h)[:3])
def cmix(a, b, t):
    a = hexl(a) if isinstance(a, str) else np.asarray(a); b = hexl(b) if isinstance(b, str) else np.asarray(b); t = np.clip(np.asarray(t, float), 0, 1)[..., None]; return a * (1 - t) + b * t
def sstep(a, b, x): t = np.clip((np.asarray(x, float) - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
def vm(key, rough=.45, sss=.3, sss_r=.08, coat=.3, coat_r=.12, bump=None, **k):
    """material that takes its colour from the painted mesh"""
    if key in _mats: return _mats[key]
    return vcol(mat(key, '#ffffff', rough, sss, '#ffb080', sss_r, coat, coat_r, bump=bump, **k))
def grid_mesh(name, P, wrap_u=False, wrap_v=True, m=None, col=None, cap0=False, cap1=False):
    """P: array rows x cols x 3"""
    a, b = P.shape[:2]; V = P.reshape(-1, 3); i, j = np.meshgrid(np.arange(a if wrap_u else a - 1), np.arange(b if wrap_v else b - 1), indexing='ij'); i = i.ravel(); j = j.ravel(); i2 = (i + 1) % a; j2 = (j + 1) % b
    F = np.stack([i * b + j, i * b + j2, i2 * b + j2, i2 * b + j], 1); return meshnp(name, V, F, m, None if col is None else col.reshape(-1, 3))
def slab(name, rho, h, edge=.06, top=None, col=None, m=None, nr=70, na=220, ne=7, z0=0., low=None):
    """a slice or a flat cake. rho(th) -> outline radius. top(x,y,s,th) -> height added to the upper face. col(x,y,s,th,zone) -> colours, zone 0 top, 1 side, 2 underneath"""
    th = np.linspace(0, TAU, na, endpoint=False); R = np.asarray(rho(th), float) * np.ones(na); e = min(edge, h / 2 - 1e-4); rows = []; Z = []; S = []; zone = []
    for s in np.linspace(1e-4, 1, nr): rows.append((R - e) * s); Z.append(np.full(na, h)); S.append(s * (R - e) / R); zone.append(0)
    for f in np.linspace(0, pi / 2, ne)[1:]: rows.append(R - e + e * math.sin(f)); Z.append(np.full(na, h - e + e * math.cos(f))); S.append(rows[-1] / R); zone.append(0 if f < .7 else 1)
    for f in np.linspace(pi / 2, pi, ne): rows.append(R - e + e * math.sin(f)); Z.append(np.full(na, e + e * math.cos(f))); S.append(rows[-1] / R); zone.append(1 if f < 2.4 else 2)
    for s in np.linspace(1, 1e-4, 6)[1:]: rows.append((R - e) * s); Z.append(np.zeros(na)); S.append(s * (R - e) / R); zone.append(2)
    r = np.array(rows); z = np.array(Z); S = np.array(S); T = np.tile(th, (len(rows), 1)); x = r * np.cos(T); y = r * np.sin(T); zone = np.array(zone)[:, None] * np.ones(na, int)
    if top is not None: z = z + top(x, y, S, T) * (zone < 1) * (1 - sstep(.94, 1.0, S) * .8)
    if low is not None: z = z + low(x, y, S, T) * (zone > 1)
    P = np.stack([x, y, z + z0], -1); C = col(x, y, S, T, zone) if col is not None else None
    if C is not None: C = np.asarray(C) * np.ones(P.shape)
    return grid_mesh(name, P[::-1], m=m, col=None if C is None else C[::-1])
def outline_rho(P, n=24):
    """any outline (list of x,y around the origin) as rho(th) for slab"""
    Q = []; m = len(P)
    for i in range(m): a = np.array(P[i], float); b = np.array(P[(i + 1) % m], float); Q += [a + (b - a) * k / n for k in range(n)]
    Q = np.array(Q); ang = np.arctan2(Q[:, 1], Q[:, 0]); r = np.hypot(Q[:, 0], Q[:, 1]); o = np.argsort(ang); return lambda t: np.interp((np.asarray(t) + pi) % TAU - pi, ang[o], r[o], period=TAU)
def gourd(name, L, rad, bend=None, disp=None, col=None, m=None, n=170, na=110, sq=1.):
    """a long thing lying along x: rad(t) radius for t 0..1, bend(t)->(y,z) of its middle line, disp(t,th) added radius, col(t,th,P)"""
    t = (1 - np.cos(np.linspace(0, pi, n))) / 2; th = np.linspace(0, TAU, na, endpoint=False); T, H = np.meshgrid(t, th, indexing='ij'); r = np.maximum(rad(T), 1e-4)
    if disp is not None: r = np.maximum(r + disp(T, H), 1e-4)
    by, bz = bend(T) if bend else (0 * T, 0 * T); P = np.stack([(T - .5) * L, by + r * np.cos(H), bz + r * np.sin(H) * sq], -1)
    return grid_mesh(name, P, m=m, col=None if col is None else np.asarray(col(T, H, P)) * np.ones(P.shape))
def orb(name, r=1., disp=None, col=None, m=None, n=90, na=140, sc=(1, 1, 1)):
    """a round thing: disp(N unit normals) -> extra radius, col(N) -> colour"""
    p = np.linspace(1e-4, pi - 1e-4, n); a = np.linspace(0, TAU, na, endpoint=False); p, a = np.meshgrid(p, a, indexing='ij'); N = np.stack([np.sin(p) * np.cos(a), np.sin(p) * np.sin(a), np.cos(p)], -1); k = np.full(p.shape, float(r)) + (disp(N.reshape(-1, 3)).reshape(p.shape) if disp else 0)
    return grid_mesh(name, (N * k[..., None] * np.array(sc))[::-1], m=m, col=None if col is None else (np.asarray(col(N.reshape(-1, 3))) * np.ones((p.size, 3))).reshape(p.shape + (3,))[::-1])
def copy(o, loc=(0, 0, 0), rot=(0, 0, 0), sc=1): c = link(o.copy()); return put(c, loc, rot, sc)
def drop(o, z=0.):
    """set it down on the table"""
    bpy.context.view_layer.update(); P = pts_of([o]); o.location.z += z - P[:, 2].min(); return o
def heap(protos, n, R, H, seed=1, sc=(.8, 1.2), flat=.7, z0=0.):
    """a small heap of copies on a mound of radius R, height H"""
    rn = random.Random(seed); out = []
    for i in range(n):
        d = R * rn.random() ** .8; a = i * 2.39996 + rn.uniform(-.6, .6); z = z0 + H * (1 - (d / R) ** 1.7) * (rn.uniform(.7, 1) if i % 4 else rn.uniform(.1, .7))
        out.append(copy(rn.choice(protos), (d * math.cos(a), d * math.sin(a), z), (rn.uniform(-1, 1) * (1 - flat) * pi, rn.uniform(-1, 1) * (1 - flat) * pi, rn.random() * TAU), rn.uniform(*sc)))
    for p in protos: p.hide_render = True; p.location = (0, 0, -50)
    return out

# ------------------------------------------------------------------ taking the picture
META = {}
def _render(path):
    bpy.context.scene.render.filepath = path; bpy.context.view_layer.update()
    with open(os.devnull, 'w') as dn:
        fd = os.dup(1); os.dup2(dn.fileno(), 1)
        try: bpy.ops.render.render(write_still=True)
        finally: os.dup2(fd, 1); os.close(fd)
def meshes(): return [o for o in bpy.context.scene.objects if o.type in ('MESH', 'CURVE', 'SURFACE', 'META', 'FONT') and not o.hide_render]
def shoot(name, objs=None, view='front', px=600, yaw=0, pad=.03, frame=None, shadow=True, quality=84, anchor=None, table=0., lens=16, hide=(), keep_frame=None, spp=None, crop=False, sh_spp=12):
    """photograph objs -> r/<name>.png + r/<name>.json. frame = (centre, W, H) to share a frame between states.
    anchor = a 3D point whose place in the frame is stored (working end of a tool)."""
    objs = objs or meshes(); s = bpy.context.scene
    f = frame or frame_for(objs, view, yaw, pad, lens); c, W, H = f; cam = camera(c, W, H, px, view, yaw, lens)
    if spp: s.cycles.samples = spp
    for o in hide: o.visible_camera = False
    ex = {}
    if crop:
        from bpy_extras.object_utils import world_to_camera_view as w2c
        P = pts_of([o for o in objs if o.visible_camera]); fw, fh = s.render.resolution_x, s.render.resolution_y; M = np.array(cam.matrix_world.inverted()); q = P @ M[:3, :3].T + M[:3, 3]; t = 2 * math.tan(cam.data.angle / 2); big = max(fw, fh); X = q[:, 0] / -q[:, 2] / t * big + fw / 2; Y = fh / 2 - q[:, 1] / -q[:, 2] / t * big
        x0, x1 = max(0, int(X.min()) - 3), min(fw, int(X.max()) + 4); y0, y1 = max(0, int(Y.min()) - 3), min(fh, int(Y.max()) + 4); r = s.render; r.use_border = True; r.use_crop_to_border = True; r.border_min_x = x0 / fw; r.border_max_x = x1 / fw; r.border_min_y = 1 - y1 / fh; r.border_max_y = 1 - y0 / fh; ex = dict(full=[fw, fh], off=[x0, y0])
    _render(f'{OUT}/{name}.png'); s.render.use_border = False
    info = dict(w=s.render.resolution_x, h=s.render.resolution_y, q=quality, Q=Q, **ex)
    if anchor is not None:
        from bpy_extras.object_utils import world_to_camera_view as w2c
        v = w2c(s, cam, Vector(anchor)); info['a'] = [round(v.x, 4), round(1 - v.y, 4)]
    if shadow:
        g = 2.6 * max(W, H); p = mesh('catch', [(-g + c[0], -g + c[1], table), (g + c[0], -g + c[1], table), (g + c[0], g + c[1], table), (-g + c[0], g + c[1], table)], [(0, 1, 2, 3)], mat('catch', '#ffffff', .9)); p.is_shadow_catcher = True
        for o in objs: o.visible_camera = False
        k = 1.5; old = s.cycles.samples; s.cycles.samples = sh_spp; camera(c, W * k, H * k, min(max(px * k * .3, 60 / Q), 320 / Q), view, yaw, lens)
        # keep the same distance as the picture itself, only a wider field
        big = max(W, H); dist = big / 2 / math.tan(math.radians(lens) / 2); cc = s.camera; v = (cc.location - Vector(c)).normalized(); cc.location = Vector(c) + v * dist; cc.data.angle = 2 * math.atan(big * k / 2 / dist)
        _render(f'{OUT}/{name}.sh.png'); s.cycles.samples = old; info['sh'] = k
        for o in objs: o.visible_camera = True
        bpy.data.objects.remove(p)
    for o in hide: o.visible_camera = True
    json.dump(info, open(f'{OUT}/{name}.json', 'w')); print('  shot', name, info['w'], 'x', info['h'], flush=True); return f
def clear():
    """empty the table, keep lights and materials"""
    for o in meshes(): bpy.data.objects.remove(o)
