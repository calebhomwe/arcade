"""Backdrops (scene.*, square) and the big thing you work on (stage.*), in units where the action is 1 wide each way."""
from kit import *
import kit
from food import *
from larder import *
from dishes import *
from tools import *
pic = kit.pic
NEAR = 5.4; FAR = 4.2; BG = 1150

def sun(center=(0, 0, 0), s=2.6, key=1., fill=1.): studio(s, center, key=.8 * key, fill=1.5 * fill, rim=.9, world_k=.7)
def back(name, view, D=NEAR, center=(0, 0, 0), px=BG, q=74):
    """whole square picture, no transparency"""
    s = bpy.context.scene; s.render.film_transparent = False; cam = camera(center, D, D, px, view, 0, 16); s.cycles.samples = max(8, s.cycles.samples - 2); kit._render(f'{kit.OUT}/{name}.png'); json.dump(dict(w=s.render.resolution_x, h=s.render.resolution_y, q=q, Q=kit.Q, opaque=1), open(f'{kit.OUT}/{name}.json', 'w')); s.render.film_transparent = True; print('  shot', name, flush=True)
def stage(name, view, D=NEAR, center=(0, 0, 0), px=1750, objs=None):
    """only the thing itself, in the same frame as the backdrop (trimmed), with its shadow"""
    objs = objs or meshes(); shoot(name, objs, view=view, px=px, frame=(center, D, D), quality=82, crop=True)
def planks(c1, c2, w=.62, n=14, y=0., rot=0., gap=.012, key='pl', z=0., L=9.):
    """a table top of painted boards"""
    m = mat(key, c1, .42, .1, c1, .05, .35, .2, mottle=[(c2, .9, .55), (c2, 5, .25)], bump=[(2.2, .15)]); o = []
    for i in range(n): b = rbox('pk', L, w - gap, .12, .022, m, 3); b.location = (0, (i - n / 2 + .5) * w, z - .06); o.append(b)
    dk = mat(key + 'g', mixh(c2, '#4a2410', .45), .8); g = rbox('gp', L, w * n, .05, 0, dk, 1); g.location = (0, 0, z - .1); return o
def cloth(P0, w, h, c1, c2, rot=0., k=3.6, z=.012, seed=1, stripes=False, m=None):
    n = 90; u = np.linspace(-.5, .5, n); U, V = np.meshgrid(u, u, indexing='ij'); X = U * w; Y = V * h; Z = z + .02 + .05 * np.sin(X * 2.1 + seed) * np.sin(Y * 2.6 + seed * 2) ** 2 + .035 * np.exp(-((X * .8 + Y * .6 - .2) / .07) ** 2) + .03 * np.exp(-((X * .5 - Y + .3) / .06) ** 2); e = np.maximum(np.abs(U), np.abs(V)) * 2; Z = Z + .02 * sstep(.95, 1, e)
    q = ((np.sin(X * k * pi) > 0) * .5 + (0 if stripes else (np.sin(Y * k * pi) > 0) * .5)); q = q * (2 if stripes else 1); o = grid_mesh('cl', np.stack([X, Y, Z], -1), False, False, vm('cloth', .85, .1, .05, 0, bump=[(60, .25)]), cmix(c1, c2, q)); solid(o, .025, 1); put(o, P0, (0, 0, rot)); return o
def at(objs, loc, rot=(0, 0, 0), sc=1.): return mini(objs, loc, rot, sc)
def new(fn, *a, **k):
    """run a builder that drops loose meshes on the table and return just those"""
    b = set(o.name for o in bpy.context.scene.objects); fn(*a, **k); return [o for o in bpy.context.scene.objects if o.name not in b and o.type == 'MESH' and not o.hide_render]
def herbs(R=.34, c='#ff9dbb'):
    b = set(o.name for o in bpy.context.scene.objects); lathe('p', spline([(0, 0), (R * .7, 0), (R * .95, R * 1.4), (R * 1.08, R * 1.42), (R * 1.08, R * 1.6), (R * .98, R * 1.62), (R * .9, R * 1.4), (0, R * 1.35)], 4), cer(c), 60); g = mat('basil', '#3f9a2e', .36, .35, '#7fcf50', .06, .5, mottle=[('#66bb42', 3, .6)]); rn = random.Random(3)
    for i in range(26): a = i * 2.4; e = rn.uniform(.2, 1.1); put(leaf('l', R * rn.uniform(.8, 1.2), R * .32, g, .2, .2), (R * .3 * math.cos(a), R * .3 * math.sin(a), R * (1.4 + .7 * rn.random())), (0, -e, a))
    return [o for o in bpy.context.scene.objects if o.name not in b]

# ------------------------------------------------------------------ work view backdrops
@pic('scene.board')
def _():
    sun(); planks('#c3ead9', '#9bd3bd', key='mint'); cloth((-1.75, 1.75, 0), 2.2, 1.9, '#ffffff', '#ff8fb1', .35); cloth((1.95, -2.25, 0), 1.7, 1.3, '#fff6e2', '#ffd27a', -.3, stripes=True, k=3)
    at(new(bowlful, .62, .42, cer('#ffffff')), (1.65, 1.6, 0)); [at(tomato(.24), p, (.1 * i, .2, i)) for i, p in enumerate(((1.45, 1.55, .42), (1.85, 1.45, .42), (1.65, 1.85, .44), (1.68, 1.55, .72)))]; at(herbs(), (-1.75, 1.7, .05)); at(shaker_only(), (-2.15, -.9, 0), (0, 0, .4), .26); at(new(pot_shaker, mat('walnut', '#9a5a30', .4, .1, '#c07a48', .05, .5, .15), steel(), None), (-1.95, -1.35, 0), (0, 0, 0), .26); at(citrus(), (1.95, -1.75, .2), (0, 0, .5), .22); at(citrus(), (1.55, -2.05, .2), (0, 0, -.6), .21); [put(leaf('l', .3, .1, M_leaf(), .2, .2), p, (0, 0, a)) for p, a in (((-1.6, -1.9, .02), .4), ((-1.35, -2.1, .02), 2), ((2.2, .3, .02), 1.2))]; back('scene.board', 'work')
def shaker_only(): return new(shaker_)
@pic('stage.board')
def _():
    sun(); w = mat('bwd', '#e2ad6e', .4, .15, '#f0c890', .05, .4, .2, mottle=[('#c98d4c', 1.6, .5), ('#d29a58', 7, .3)], bump=[(3, .1)]); f = Field((-1.25, -1.05, -.05), (1.25, 1.35, .3), .022); f.d = f.box((0, 0, .1), (1.02, .82, .1), .07).astype(np.float32); f.add(f.box((0, .86, .1), (.3, .24, .1), .07), .12); f.cut(f.cap((0, .92, -1), (0, .92, 1), .085), .03); gr = np.abs(f.box((0, 0, .2), (.94, .74, .5), .08)); f.cut(np.sqrt(gr ** 2 + (f.z - .215) ** 2) - .028, .02); o = f.mesh('bd', w, smooth=2)
    # wood grain painted as long wavy lines
    m = vm('bwdv', .4, .15, .05, .4, .2, bump=[(3, .1)]); o.data.materials.clear(); o.data.materials.append(m); paint(o, lambda P: cmix('#eabb80', '#c88a48', np.clip(.35 + .28 * np.sin(P[:, 1] * 34 + 2.4 * np.sin(P[:, 0] * 1.7 + 1) + 1.6 * np.sin(P[:, 1] * 5)) + .22 * fbm(P * np.array((.5, 4, 1)), 2.2, 2) + .25 * (np.floor((P[:, 1] + 2) / .42) % 2), 0, 1))); stage('stage.board', 'work', center=(0, 0, 0))
@pic('scene.bowl')
def _():
    sun(); planks('#ffe2a0', '#f6c768', key='butter'); cloth((1.7, 1.75, 0), 2.1, 1.8, '#ffffff', '#8fd6b4', -.35); at(new(lambda: kit_egg()), (-1.85, 1.6, 0), (0, 0, .25), .3); at(new(bag, '#f3dfbd'), (1.95, 1.55, 0), (0, 0, -.3), .36); at(whisk(), (-2.0, -1.9, .1), (0, 0, .9), .42); at(new(jar, .86, 1.5, mat('sug', '#ffffff', .8, .4, '#ffffff', .1), '#8fd6b4', .8), (2.05, -1.7, 0), (0, 0, 0), .32); powder(M_flour(), .3, .08, 2, (1.55, .95, 0)); [at([egg1()], p, r, .17) for p, r in (((-1.5, -2.25, .13), (1.5, .3, 0)), ((-1.05, -2.4, .13), (1.5, -.7, 0)))]; back('scene.bowl', 'work')
def kit_egg():
    f = Field((-2.4, -1.5, -.1), (2.4, 1.5, 1.0), .06); f.d = f.box((0, 0, .32), (2.2, 1.28, .34), .16).astype(np.float32); [f.cut(f.ell(((i - 1) * 1.38, (j - .5) * 1.18, .92), (.66, .56, .72)), .08) for i in range(3) for j in range(2)]; f.mesh('c', mat('carton', '#a9cbb8', .85, .1, '#c4e0d0', .05), smooth=6); [put(egg1(), ((i - 1) * 1.38, (j - .5) * 1.18, .95), (.1, .1, i), .66) for i in range(3) for j in range(2)]
@pic('stage.bowl')
def _():
    sun(); R = 1.0; out = cer('#ff8fb1'); inn = cer('#fff7ee', 'bowlin', .3); H = .62; p = spline([(0, -.3), (.42, -.3), (.46, -.26), (.8, .0), (.96, .22), (1.0, .34)], 6); lathe('o', [(max(0, a), b) for a, b in p], out, 110); lathe('i', spline([(.99, .34), (.95, .2), (.82, .02), (.55, -.16), (0, -.2)], 6), inn, 110); tube('r', [(1.0 * math.cos(a), 1.0 * math.sin(a), .34) for a in np.linspace(0, TAU, 44, endpoint=False)], .045, cer('#ffffff'), 16, 6, closed=True); g = group(meshes()); g.location = (0, -.13, .3); stage('stage.bowl', 'work')
def hobtop():
    m = mat('enamel', '#fdfaf6', .22, .1, '#fff', .05, .9, .05); rbox('h', 9, 6.4, .2, .08, m, 4, -.2).location = (0, .2, 0); t = mat('tilew', '#ffd3df', .2, .15, '#ffd3df', .05, .9, .05); gr = mat('grout', '#ffffff', .9); rbox('gw', 9, .1, 3, 0, gr, 1).location = (0, 3.3, 1.4)
    for i in range(-6, 7):
        for j in range(3): rbox('t', .68, .1, .68, .04, t, 3).location = (i * .72 + (.36 if j % 2 else 0), 3.24, .32 + j * .72)
    ir = mat('iron', '#3b3d46', .5, coat=.3); br = mat('brass2', '#c9a25a', .35, metal=.6, coat=.4)
    for cx, cy, R in ((0, 0, 1.0), (2.9, .9, .8), (-2.9, .9, .8), (2.9, -1.6, .6), (-2.9, -1.6, .6)):
        lathe('dp', [(0, -.004), (R * .98, -.004), (R * 1.04, .012), (R * 1.1, .0)], mat('drip', '#d5dae1', .3, metal=.4, coat=.6), 80).location = (cx, cy, .01); lathe('bn', spline([(0, 0), (R * .42, 0), (R * .42, .07), (R * .34, .1), (0, .1)], 3), ir, 60).location = (cx, cy, .02); lathe('bc', [(R * .44, .02), (R * .5, .03), (R * .5, .06), (R * .44, .07)], br, 60).location = (cx, cy, .02)
        for a in range(4): q = a * pi / 2 + pi / 4; tube('gt', [(cx + .3 * R * math.cos(q), cy + .3 * R * math.sin(q), .17), (cx + 1.0 * R * math.cos(q), cy + 1.0 * R * math.sin(q), .17), (cx + 1.12 * R * math.cos(q), cy + 1.12 * R * math.sin(q), .02)], .042, ir, 12, 5)
        tube('gr', [(cx + .98 * R * math.cos(q), cy + .98 * R * math.sin(q), .15) for q in np.linspace(0, TAU, 40, endpoint=False)], .035, ir, 12, 4, closed=True)
@pic('scene.pan')
def _():
    sun(); hobtop(); f = rbox('fr', 9, .5, .7, .1, cer('#ff9dbb'), 4); f.location = (0, -2.55, -.2); at(new(cpot, 1.3, 1.25, '#5fbf9a'), (2.9, .9, .19), (0, 0, .3), .62); at(new(lambda: wspoon()), (-2.6, -.9, .06), (0, 0, 1.2), .5); at(new(pot_shaker, cer('#ffffff'), steel(), None), (-2.0, 2.45, 0), (0, 0, 0), .34); at(new(bottle, [(0, 0), (.52, 0), (.64, .1), (.64, 1.4), (.5, 1.8), (.24, 2.15), (.2, 2.55)], M_liq('oil', '#f2bb2e', '#ffe07a'), mat('cork', '#c89058', .8), None, .66), (1.55, 2.5, 0), (0, 0, 0), .4); at(herbs(.34, '#ffcf5a'), (-1.35, 2.5, 0)); back('scene.pan', 'work')
def handle(R, z, a=-.62, L=1.35, c='#fff1dc'):
    h = [tube('hd', [(R * .98, 0, z - .06), (R + .25, 0, z + .02), (R + .6, 0, z + .08), (R + L, 0, z + .08)], [.08, .09, .115, .125], sil(c), flat=.62), tube('hr', [(R * .95, 0, z - .07), (R + .22, 0, z)], .1, steel(), flat=.6)]; g = group(h); g.rotation_euler = (0, 0, a); return h
@pic('stage.pan')
def _():
    sun(); R = 1.0; ins = mat('nonst', '#474a56', .36, coat=.5, coat_r=.22, bump=[(60, .03)]); lathe('po', spline([(0, 0), (R * .8, 0), (R * .9, .04), (R, .2), (R + .03, .24)], 5), cer('#ff7fa6'), 110); lathe('pi', spline([(R + .03, .24), (R - .01, .255), (R * .93, .18), (R * .86, .07), (R * .8, .05), (0, .05)], 6), ins, 110); handle(R, .2); g = group(meshes()); g.location = (0, 0, .16); stage('stage.pan', 'work')
@pic('stage.griddle')
def _():
    sun(); ins = mat('iron2', '#41434d', .42, coat=.45, coat_r=.25, bump=[(40, .05)]); f = Field((-1.2, -1.1, -.05), (1.2, 1.1, .4), .022); f.d = f.box((0, 0, .14), (1.0, .86, .14), .12).astype(np.float32); f.cut(f.box((0, 0, .26), (.92, .78, .17), .08), .03); f.d = np.minimum(f.d, np.maximum(f.box((0, 0, .09), (.9, .76, .05), .03), np.abs(((f.x + 5) / .19) % 1 - .5) * .19 - .045)); f.mesh('g', ins, smooth=2); [tube('h', [(s * .98, -.24, .2), (s * 1.17, -.22, .22), (s * 1.17, .22, .22), (s * .98, .24, .2)], .06, sil('#ff7fa6'), 14, 8) for s in (-1, 1)]; g = group(meshes()); g.location = (0, 0, .16); stage('stage.griddle', 'work')
@pic('stage.pot')
def _():
    sun(); R = 1.0; c = cer('#ff6f7f'); lathe('o', spline([(0, -.6), (R * .9, -.6), (R * .98, -.5), (R, .3), (R + .05, .34)], 5), c, 110); lathe('i', [(R + .05, .34), (R + .02, .375), (R - .05, .36), (R - .07, .3), (R - .08, -.4), (0, -.42)], cer('#fff4e4'), 110); [tube('h', [(s * R * .98, -.26, .1), (s * 1.24, -.24, .13), (s * 1.24, .24, .13), (s * R * .98, .26, .1)], .08, c, 16, 8) for s in (-1, 1)]; g = group(meshes()); g.location = (0, 0, -.25); shoot('stage.pot', meshes(), view='work', px=1750, frame=((0, 0, 0), NEAR, NEAR), quality=82, crop=True, table=-.85)
@pic('scene.counter')
def _():
    sun(); w = mat('oak', '#e6b478', .45, .12, '#f0c890', .05, .3, .22, mottle=[('#cf9450', .9, .5), ('#d9a05e', 6, .3)], bump=[(2.6, .12)]); planks('#e9bb82', '#d19a58', .82, 11, key='oak2'); rn = random.Random(4); fl = vm('flr', .95, .3, .06, 0, bump=[(14, .5, 4)])
    n, k = 70, 240; a = np.linspace(0, TAU, k, endpoint=False); G = []; C = []
    for t in np.linspace(0, 1, n): R = 1.12 * (1 + .05 * np.sin(a * 3 + 1) + .035 * np.sin(a * 7) + .02 * np.sin(a * 17)); P = np.stack([t * R * np.cos(a), t * R * np.sin(a) * 1.0, 0 * a], -1); d = .018 * (1 - t ** 6) * (1 + .5 * fbm(P, 5, 2)) - .004; P[:, 2] = d; G.append(P)
    o = grid_mesh('fl', np.array(G), m=mat('flour2', '#fffaf0', .95, .35, '#fff6e2', .06, bump=[(12, .5, 4)])); p0 = ball('fd', .02, mat('flour2', '#ffffff'), 8, 6, (1, 1, .4))
    for i in range(420): q = rn.random() * TAU; d = 1.05 + abs(rn.gauss(0, .32)); s = rn.uniform(.35, 1.5) * max(.3, 1.6 - d * .5); copy(p0, (d * math.cos(q), d * math.sin(q), .004), (0, 0, q), s)
    p0.hide_render = True; at(new(rpin), (0, 2.05, .0), (0, 0, .16), .5); at(new(bag, '#f3dfbd'), (-2.0, 1.75, 0), (0, 0, .3), .4); powder(M_flour(), .34, .12, 2, (-1.45, 1.35, 0)); cloth((2.1, -1.8, 0), 1.6, 1.7, '#ffffff', '#8fc7ea', .3); at([cutter('star', BUTTER)], (-1.9, -1.75, 0), (0, 0, .3), .26); at([cutter('heart', PINK)], (-1.35, -2.1, 0), (0, 0, -.2), .26); back('scene.counter', 'work')
@pic('scene.tray')
def _():
    sun(); planks('#ffd0dd', '#f7a6bf', key='pinkt'); cloth((-1.8, -1.85, 0), 2.0, 1.7, '#fff8ea', '#ffcf5a', .3); at(new(lambda: mitt_()), (2.0, 1.75, .12), (-pi / 2 + .05, 0, .5), .36); at(new(rpin), (-1.7, 2.0, 0), (0, 0, .5), .36); at(chipsbowl(), (2.0, -1.8, 0), (0, 0, 0), .42); back('scene.tray', 'work')
def mitt_():
    f = Field((-1.1, -.5, -.1), (1.3, .5, 2.7), .05); f.d = f.ell((0, 0, 1.55), (.78, .3, .95)).astype(np.float32); f.add(f.path([(-.05, 0, .35), (0, 0, 1.2)], [.62, .7]), .2); f.d = np.maximum(f.d, np.abs(f.y) - .3).astype(np.float32); f.add(f.path([(.45, 0, 1.0), (.85, 0, 1.35), (.95, 0, 1.62)], [.26, .25, .24]), .16); f.d = np.maximum(f.d, .12 - f.z).astype(np.float32); f.mesh('m', mat('mitt', MINT, .85, .1, MINT, .05, sheen=.4), smooth=5); rbox('c', 1.44, .72, .42, .12, mat('cuff', '#ffffff', .85, .1), 5, 0)
def chipsbowl(): 
    b = set(o.name for o in bpy.context.scene.objects); bowlful(1.05, .72, cer('#ffffff')); powder(M_choc(), .9, .32, 2, (0, 0, .42)); heap([chip()], 60, .74, .3, 2, (.9, 1.2), .75, .54); return [o for o in bpy.context.scene.objects if o.name not in b and not o.hide_render]
@pic('stage.tray')
def _():
    sun(); m = steel('tray', '#dfe4ea', .3); f = Field((-1.3, -1.1, -.05), (1.3, 1.1, .25), .022); f.d = f.box((0, 0, .08), (1.04, .84, .08), .06).astype(np.float32); f.cut(f.box((0, 0, .14), (.95, .75, .1), .05), .02); f.mesh('t', m, smooth=2); p = cloth((0, 0, 0), 1.84, 1.44, '#fffaf0', '#fffaf0', 0, z=.045); p.data.materials.clear(); p.data.materials.append(mat('paper', '#fff6e4', .75, .3, '#fff', .05, .08, bump=[(4, .3)])); warp(p, lambda P: np.stack([P[:, 0], P[:, 1], .05 + (P[:, 2] - .05) * .22], -1)); stage('stage.tray', 'work')
@pic('scene.sink')
def _():
    sun(); m = mat('enamel', '#fdfaf6', .22, .1, '#fff', .05, .9, .05); rbox('ct', 9, 7, .3, .05, mat('stone', '#f7ead9', .35, .1, '#fff', .05, .5, .1, mottle=[('#ecd6ba', 6, .5), ('#ffffff', 14, .4)]), 3).location = (0, 0, -.25); f = Field((-1.4, -1.3, -.9), (1.4, 1.3, .2), .04); f.d = f.box((0, 0, -.35), (1.22, 1.1, .44), .3).astype(np.float32); f.cut(f.box((0, 0, -.1), (1.08, .96, .6), .28), .05); o = f.mesh('s', m, smooth=3); hole = [q for q in bpy.context.scene.objects if q.name.startswith('ct')][0]; bm_ = rbox('cutb', 2.3, 2.06, 2, .28, None, 4); md = hole.modifiers.new('b', 'BOOLEAN'); md.object = bm_; md.operation = 'DIFFERENCE'; bm_.hide_render = True
    w = slab('w', lambda t: 1.02 / (np.abs(np.cos(t)) ** 8 + np.abs(np.sin(t) / .9) ** 8) ** (1 / 8), .02, .008, lambda x, y, s, th: .02 * np.sin(12 * np.hypot(x, y - .35)) * np.exp(-2 * np.hypot(x, y - .35)) + .008 * np.sin(x * 7) * np.sin(y * 6), lambda x, y, s, th, z: cmix('#a9e2f4', '#6fc3e4', .4 + .4 * np.sin(x * 5 + 2 * np.sin(y * 4)) * np.sin(y * 5)), vm('water', .04, .3, .2, 1., .01), z0=-.2); st = steel(); tube('tp', [(0, 1.55, 0), (0, 1.55, .7), (0, 1.35, 1.0), (0, 1.0, 1.05), (0, .82, .86)], .1, st); lathe('tb', spline([(0, 0), (.2, 0), (.2, .08), (.12, .14), (0, .14)], 3), st, 40).location = (0, 1.55, 0); [tube('k', [(s * .42, 1.55, 0), (s * .42, 1.55, .22), (s * .42, 1.42, .28), (s * .42, 1.2, .3)], [.08, .07, .06, .07], st) for s in (-1, 1)]
    cloth((-2.05, -1.4, 0), 1.3, 1.9, '#ffffff', '#ff8fb1', .1, stripes=True, k=3); at(herbs(), (2.0, 1.6, 0)); bt = at([lathe('b', spline([(0, 0), (.3, 0), (.32, .06), (.32, .7), (.2, .9), (0, .92)], 4), mat('soap', '#7fd0a4', .15, .5, '#c0f0d8', .2, 1., .03), 50), lathe('bc', spline([(.12, .9), (.12, 1.05), (.05, 1.08), (.05, 1.25), (0, 1.26)], 3), cer('#ffffff'), 30)], (-1.6, 1.6, 0)); back('scene.sink', 'work')

# ------------------------------------------------------------------ front view backdrops
def wall(c='#ffd9e4', c2='#ffffff', y=2.6, tiles=True, z0=-3., z1=7., W_=14):
    rbox('wl', W_, .1, z1 - z0, 0, mat('wall' + c, c, .8, .1, c, .05), 1).location = (0, y, (z0 + z1) / 2)
    if tiles:
        t = mat('wt' + c2, c2, .2, .15, c2, .05, .9, .05)
        for i in range(-9, 10):
            for j in range(6): rbox('t', .7, .1, .34, .03, t, 2).location = (i * .74 + (.37 if j % 2 else 0), y - .07, .15 + j * .38)
def window(x, z, w, h, y=2.5, night=False):
    fr = cer('#ffffff'); e = lambda c, k: mat('em' + c, c, .9, emit=k); s = grid_mesh('sky', np.array([[(x + (u - .5) * w, y, z + (v - .5) * h) for u in np.linspace(0, 1, 30)] for v in np.linspace(0, 1, 30)]), False, False); m = vcol(mat('skym', '#ffffff', 1.)); nt = m.node_tree; b = bsdf(m); a = [n for n in nt.nodes if n.type == 'VERTEX_COLOR'][0]; nt.links.new(a.outputs[0], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = .85; s.data.materials.append(m)
    def col(P): t = (P[:, 2] - z) / h + .5; c = cmix('#fff3d6', '#9adcf6', sstep(.2, .95, t)) if not night else cmix('#6a6fb8', '#2f3a7a', t); hl = .26 + .07 * np.sin(P[:, 0] * 2.1 + 1); g = (t < hl)[:, None]; h2 = (t < hl - .1 + .05 * np.sin(P[:, 0] * 3.3))[:, None]; c = np.where(g, hexl('#a5dc86' if not night else '#4a6a8a'), c); return np.where(h2, hexl('#7cc765' if not night else '#3d5a78'), c)
    paint(s, col); 
    for a_, b_, ww, hh in ((x, z + h / 2, w + .3, .16), (x, z - h / 2, w + .3, .16), (x - w / 2, z, .16, h + .1), (x + w / 2, z, .16, h + .1), (x, z, .09, h), (x, z, w, .09)): rbox('wf', ww, .16, hh, .03, fr, 3).location = (a_, y - .06, b_)
    rbox('ws', w + .5, .42, .1, .03, fr, 3).location = (x, y - .2, z - h / 2 - .1); return s
def shelf(x, z, w, y=2.4): rbox('sh', w, .55, .1, .03, wood(), 3).location = (x, y - .25, z); [tube('br', [(x + s * w * .4, y, z - .05), (x + s * w * .4, y - .05, z - .3), (x + s * w * .4, y - .42, z - .06)], .03, steel('brass', '#f2d79a')) for s in (-1, 1)]
def jars(x, z, y=2.15, n=3, s=.24, seed=1):
    F_ = [('#ffe0a0', '#ff8fb1'), ('#7a3a1c', '#ffcf5a'), ('#ff8a3a', '#8fd6b4'), ('#a5d86a', '#ff8fb1'), ('#c9202f', '#ffffff'), ('#f6e6c8', '#8fc7ea')]
    for i in range(n): c, l = F_[(i + seed) % 6]; at(new(jar, .9, 1.35 + .3 * ((i + seed) % 2), mat('jc' + c, c, .5, .3, c, .1), l, .82), (x + i * s * 2.35, y, z), (0, 0, 0), s)
def tabletop(c1, c2, z=0., y0=-3.6, y1=1.5, w=12, cloth_=True, k=2.6):
    if not cloth_: r = rbox('tt', w, y1 - y0, .22, .06, c1 if not isinstance(c1, str) else mat('ttw', c1, .42, .12, c1, .05, .35, .2, mottle=[(c2, .8, .5), (c2, 5, .25)], bump=[(2.4, .12)]), 4); r.location = (0, (y0 + y1) / 2, z - .11); return
    n, q = 260, 120; X, Y = np.meshgrid(np.linspace(-w / 2, w / 2, n), np.linspace(y0, y1, q), indexing='ij'); c = cmix(c1, c2, (np.sin(X * k * pi) > 0) * .5 + (np.sin(Y * k * pi) > 0) * .5); o = grid_mesh('tc', np.stack([X, Y, 0 * X + z], -1), False, False, vm('clothT', .8, .1, .05, 0, bump=[(50, .2)]), c); rbox('tu', w, y1 - y0, .3, .05, wood(), 3).location = (0, (y0 + y1) / 2, z - .17)
def blur(dist=None, f=1.6):
    """soft background, sharp foreground"""
    d = bpy.context.scene.camera.data; d.dof.use_dof = True; d.dof.focus_distance = dist; d.dof.aperture_fstop = f
def backf(name, view, center, D=NEAR, dof=.55, px=BG):
    s = bpy.context.scene; s.render.film_transparent = False; camera(center, D, D, px, view, 0, 22); c = s.camera; d = (c.location - Vector(center)).length; c.data.dof.use_dof = bool(dof); c.data.dof.focus_distance = d
    if dof: c.data.dof.aperture_fstop = c.data.lens / 1000 / (dof * 2 * .06) if False else .0; c.data.dof.aperture_fstop = max(.01, c.data.lens * .001 / (2 * dof * .09))
    kit._render(f'{kit.OUT}/{name}.png'); json.dump(dict(w=s.render.resolution_x, h=s.render.resolution_y, q=74, Q=kit.Q, opaque=1), open(f'{kit.OUT}/{name}.json', 'w')); s.render.film_transparent = True; print('  shot', name, flush=True)
FV = 24
@pic('scene.table')
def _():
    sun((0, 0, 0), 2.6); wall('#ffe9c9', '#fff8ec', 3.2); window(-1.7, 2.9, 2.3, 2.2, 3.1); shelf(2.0, 2.35, 2.6, 3.1); jars(1.15, 2.4, 2.85, 4, .24); rbox('ct', 14, 1.0, .2, .05, wood(), 3).location = (0, 2.7, .55); at(new(bowlful, .7, .5, cer('#8fd6b4')), (-2.2, 2.6, .65)); at(herbs(), (2.7, 2.6, .65)); tabletop('#ffffff', '#ff9dbb', 0, -4, 1.9); at(new(lathe, 'v', spline([(0, 0), (.26, 0), (.36, .25), (.2, .62), (.26, .74)], 5), cer('#8fc7ea'), 50), (-1.95, .9, 0)); [flowr((-1.95 + .2 * math.cos(i * 1.3), .9 + .16 * math.sin(i * 1.3), .95 + .14 * (i % 3)), ('#ffcf5a', '#ff8fb1', '#ffffff')[i % 3]) for i in range(7)]; at(new(tall_glass, .5, 1.1, mat('oj', '#ffb12e', .1, .4, '#ffd070', .2, .9), .8, .4), (1.95, .75, 0)); backf('scene.table', FV, (0, 0, 0))
def flowr(p, c): fc = mat('pt' + c, c, .5, .4, c, .06, .2); g = [put(ball('p', 1, fc, 14, 10, (.1, .1, .035)), (.1 * math.cos(a), .1 * math.sin(a), 0)) for a in np.linspace(0, TAU, 6, endpoint=False)] + [put(ball('c', .06, cer('#ffc93a' if c != '#ffcf5a' else '#e88a2a'), 12, 8), (0, 0, .03))]; e = group(g); e.location = p; e.rotation_euler = (.9, .3 * math.sin(p[0] * 9), 0); tube('st', [p, (p[0] * .5 + -1.95 * .5, .95, p[2] - .3), (-1.95, .9, .5)], .02, M_stem())
@pic('stage.table')
def _(): sun(); plate(.92, rim='#ffb84a'); group(meshes()).location = (0, -1.32, 0); bpy.context.view_layer.update(); stage('stage.table', FV, center=(0, 0, .0), px=1500)
@pic('scene.pour')
def _():
    sun((0, 0, 0), 2.6); wall('#cdeedd', '#e9f8f0', 2.6); window(1.6, 2.8, 2.2, 2.1, 2.5); shelf(-1.9, 2.4, 2.4, 2.5); jars(-2.7, 2.45, 2.25, 4, .23, 3); at(new(cpot, 1.3, 1.1, '#ff8fb1'), (-2.4, 1.5, 0), (0, 0, .3), .5); at(orange_pile(), (2.35, 1.5, 0)); tabletop('#f0c48c', '#d79d5c', 0, -4, 2.6, cloth_=False); cloth((0, -.1, 0), 2.7, 1.9, '#fff8ea', '#ffcf5a', .06, k=2.4); backf('scene.pour', 14, (0, 0, .78))
def orange_pile(): 
    b = set(o.name for o in bpy.context.scene.objects); bowlful(.75, .45, cer('#ffffff')); [put(citrus('#ff8a14', '#ffa53a', 0)[0], p, (0, 0, i), .27) for i, p in enumerate(((-.25, -.1, .5), (.28, -.1, .5), (0, .3, .5), (0, .05, .88)))]; return [o for o in bpy.context.scene.objects if o.name not in b]
@pic('scene.oven')
def _():
    sun((0, 0, 0), 2.6, 1., 1.2); wall('#fff0d8', '#ffffff', 2.2); c = cer('#ff9dbb'); lt = cer('#ffd3df'); f = Field((-1.3, -.3, -1.4), (1.3, .1, 1.4), .03)
    def slabw(x, z, w, h, y, d, m, r=.08): q = rbox('q', w, d, h, r, m, 4); q.location = (x, y, z); return q
    slabw(0, -1.45, 2.36, .7, .8, 2.4, c); slabw(0, 1.02, 2.36, .62, .8, 2.4, c); slabw(-1.03, -.1, .3, 2.2, .8, 2.4, c); slabw(1.03, -.1, .3, 2.2, .8, 2.4, c); slabw(0, 1.4, 2.5, .14, .75, 2.6, cer('#fff8f0'))
    # the door frame round the window
    fr = Field((-1.05, -.62, -.95), (1.05, -.3, .95), .025); fr.d = fr.box((0, -.44, -.04), (1.0, .08, .86), .07).astype(np.float32); fr.cut(fr.box((0, -.44, -.02), (.8, .4, .52), .1), .02); fr.mesh('dr', lt, smooth=2)
    # warm inside
    ins = mat('ovin', '#6a3a24', .6, emit=0); slabw(0, 0, 1.75, 1.2, 1.35, .1, mat('ovb', '#a4552a', .6, emit=.35)); slabw(0, -.62, 1.75, .1, .5, 1.7, ins); slabw(0, .62, 1.75, .1, .5, 1.7, ins); slabw(-.86, 0, .1, 1.2, .5, 1.7, ins); slabw(.86, 0, .1, 1.2, .5, 1.7, ins); [tube('rk', [(-.82, y, -.27), (.82, y, -.27)], .018, steel()) for y in np.linspace(-.25, 1.1, 9)]; tube('el', [(-.7, .5, .5), (-.4, .2, .5), (0, .7, .5), (.4, .2, .5), (.7, .5, .5)], .035, mat('heat', '#ff7a2a', .5, emit=6)); a = area((0, .3, .4), (0, .4, -.5), .8, 26, '#ffb060')
    tube('h', [(-.72, -.56, .72), (-.7, -.76, .73), (.7, -.76, .73), (.72, -.56, .72)], .055, steel()); [put(lathe('k', spline([(.13, 0), (.14, .08), (.1, .15), (0, .15)], 4), cer('#ffffff'), 40), (x, -.42, 1.03), (pi / 2, 0, 0)) for x in (-.8, -.42, .42, .8)]; put(lathe('dl', spline([(.2, 0), (.2, .05), (.17, .08), (0, .08)], 4), cer('#fff8ec'), 50), (0, -.42, 1.03), (pi / 2, 0, 0))
    for s in (-1, 1): slabw(s * 2.55, -.3, 2.55, 3.4, .9, 2.4, cer('#8fd6b4')); slabw(s * 2.55, 1.44, 2.7, .16, .8, 2.7, wood()); d = slabw(s * 2.5, -.35, 2.0, 2.3, -.33, .08, cer('#a9e2c8')); put(ball('kn', .08, steel('brass', '#f2d79a')), (s * 1.75, -.42, .3))
    at(new(cpot, 1.3, 1.1, '#ffcf5a'), (0, .8, 1.5), (0, 0, .2), .45); at(new(bowlful, .6, .42, cer('#ffffff')), (-2.3, .6, 1.55)); at(herbs(), (2.3, .6, 1.55)); backf('scene.oven', 6, (0, 0, 0), dof=.2)
@pic('scene.pantry')
def _():
    sun(); planks('#efc592', '#d59f60', .9, 12, key='ptry', L=10); cloth((0, 0, 0), 4.6, 2.6, '#fff8ea', '#ffc3d4', .0, k=1.7); back('scene.pantry', 52)
@pic('scene.guest')
def _():
    sun((0, 0, .4), 2.7); wall('#ffdcc8', '#fff4ea', 3.4, tiles=False); window(-1.75, 2.35, 2.0, 2.3, 3.3); window(1.75, 2.35, 2.0, 2.3, 3.3); [put(rbox('cu', .5, .14, 2.9, .06, mat('curt', '#ff9dbb', .85, .1, sheen=.3, bump=[(3, .5)]), 4), (x, 3.0, 2.3)) for x in (-2.95, -.55, .55, 2.95)]; rbox('wn', 14, .12, 2.6, 0, mat('wains', '#fff1e2', .6), 1).location = (0, 3.3, -.4); [rbox('wp', .06, .1, 2.4, .02, mat('wains2', '#f3d9c0', .6), 2).__setattr__('location', (i * .55, 3.22, -.4)) for i in range(-12, 13)]
    bk = Field((-.95, .7, -.6), (.95, 1.3, 1.9), .04); bk.d = bk.box((0, 1.0, .65), (.72, .1, 1.05), .1).astype(np.float32); bk.cut(bk.box((0, 1.0, .75), (.5, .4, .72), .1), .03); [bk.add(bk.path([(x, 1.0, 0), (x, 1.0, 1.55)], .05), .03) for x in (-.25, 0, .25)]; bk.mesh('ch', wood('wd3', '#c98d52', '#a86f38'), smooth=2); backf('scene.guest', 12, (0, 0, .4), dof=.4)
@pic('stage.guest')
def _():
    """the table in front of the guest: drawn after the person"""
    sun((0, 0, .4), 2.7); tabletop('#ffffff', '#ff9dbb', 0, -4, .55, 12); w = plate(.62, rim='#ffb84a'); g = [o for o in meshes() if o.name.startswith(('pl', 'rm'))]; [setattr(o, 'location', (0, -.55, .0)) for o in g]; at(new(lambda: spoon(2.2)), (.8, -.6, .05), (0, 0, -pi / 2), .32); shoot('stage.guest', meshes(), view=12, px=1500, frame=((0, 0, .4), NEAR, NEAR), quality=80, crop=True, shadow=False, lens=22)
def room(xmas=False, theme='#ffd3df'):
    """the whole kitchen"""
    fl = [mat('fl1', '#fff3e2', .3, .1, coat=.5, coat_r=.12), mat('fl2', '#ffd9b8', .3, .1, coat=.5, coat_r=.12)]
    for i in range(-7, 8):
        for j in range(8): rbox('f', .78, .78, .1, .02, fl[(i + j) % 2], 2).location = (i * .8, -3.6 + j * .8, -.05)
    wall('#ffe3ea', '#ffffff', 2.4, True, 0, 7, 12); [o.__setattr__('location', o.location + Vector((0, 0, 1.5))) for o in meshes() if o.name.startswith('t') and o.location.y < 2.4 and o.location.y > 2.2]; window(-1.05, 3.15, 1.7, 1.7, 2.13, night=xmas); cb = cer(theme); wh = cer('#fff8f0'); kn = steel('brass', '#f2d79a')
    for i, x in enumerate((-3.35, -2.25, -1.15, 1.5, 2.6, 3.7)): rbox('cb', 1.06, 1.0, 1.2, .05, cb, 4, .12).location = (x, 1.75, 0); rbox('cd', .88, .06, .95, .05, wh, 4).location = (x, 1.23, .74); put(ball('k', .05, kn), (x + (.3 if i % 2 else -.3), 1.17, .92))
    rbox('tp', 12, 1.16, .12, .04, wood(), 4, 1.32).location = (0, 1.72, 0)
    rbox('ov', 1.42, 1.05, 1.28, .08, cer('#ff8fb1'), 5, .06).location = (.18, 1.72, 0); rbox('od', 1.18, .06, .7, .06, cer('#ffd3df'), 4).location = (.18, 1.18, .56); rbox('ow', .84, .05, .4, .06, mat('owi', '#ff9a3a', .3, emit=.8, coat=1), 4).location = (.18, 1.14, .54); tube('oh', [(-.24, 1.13, .84), (.6, 1.13, .84)], .03, steel()); [put(lathe('k', [(.055, 0), (.055, .05), (0, .06)], cer('#ffffff'), 20), (x, 1.18, 1.14), (pi / 2, 0, 0)) for x in (-.25, .02, .32, .6)]; at(new(cpot, 1.3, 1.1, '#5fbf9a'), (-.12, 1.75, 1.44), (0, 0, .2), .24); at([*new(fpan)], (.55, 1.65, 1.44), (0, 0, 0), .2)
    shelf(1.85, 3.0, 2.5, 2.3); jars(1.0, 3.05, 2.05, 4, .2); shelf(1.85, 3.85, 2.5, 2.3); jars(1.55, 3.9, 2.05, 2, .17, 4); at(new(bowlful, .6, .4, cer('#8fc7ea')), (1.15, 2.05, 3.9), (0, 0, 0), .5); at(new(jug), (2.6, 2.05, 3.9), (0, 0, 0), .24)
    rl = tube('rl', [(-3.4, 2.2, 3.4), (-2.2, 2.2, 3.4)], .025, kn); [at([o for o in fn()], (x, 2.12, 3.32), (0, pi / 2, 0), .24) for x, fn in ((-3.2, wspoon), (-2.85, whisk), (-2.45, spatula))]
    rg = slab('rug', lambda t: 1.25 + 0 * t, .03, .012, None, lambda x, y, s, th, z: cmix('#fff4f6', '#ff9dbb', ((s * 4.2) % 1 > .5) * 1.), vm('rugm', .95, .1, .03, 0, sheen=.3, bump=[(40, .5)])); rg.location = (0, -.9, 0); rg.scale = (1.25, .8, 1); at(new(bowlful, .6, .42, cer('#ffffff')), (-1.6, 1.6, 1.44), (0, 0, 0), .55); [at(tomato(.13), (-1.6 + .12 * math.cos(i * 2.1), 1.6 + .12 * math.sin(i * 2.1), 1.72)) for i in range(3)]; at(new(shaker_), (1.2, 1.5, 1.44), (0, 0, 0), .14)
    ln = [(x, 2.0, 4.62 + .16 * math.cos((x + 4) * pi / 1.3)) for x in np.linspace(-3.6, 3.6, 40)]
    if not xmas:
        for i in range(12): x = -3.3 + i * .6; z = 4.62 + .16 * math.cos((x + 4) * pi / 1.3); q = prism('bt', [(-.2, 0), (.2, 0), (0, -.36)][::-1], .02, .005, mat('bunt' + str(i % 4), ('#ff8fb1', '#ffcf5a', '#8fd6b4', '#8fc7ea')[i % 4], .8), 1); put(q, (x, 1.98, z), (pi / 2, 0, 0))
        tube('ln', ln, .012, cer('#ffffff'), 6, 2)
    else: xmas_room(ln)
def xmas_tree(p, s=1.):
    g = vm('fir', .7, .15, .04, .05, bump=[(18, .9, 4)]); out = []; rn = random.Random(2)
    for i, (r, z, h) in enumerate(((.95, .45, .95), (.76, 1.0, .85), (.56, 1.5, .75), (.34, 1.95, .7))): o = lathe('fr', spline([(0, z + .05), (r * .75, z + .0), (r, z - .06), (r * .9, z + .08), (r * .45, z + h * .55), (.04, z + h)], 6), g, 90, wob=lambda a, q, zz: 1 + .09 * math.sin(a * 11 + i) * (q > .1) + .05 * math.sin(a * 23)); paint(o, lambda P: cmix('#2f7a3a', '#5fb35a', .4 + .5 * fbm(P, 7, i))); out.append(o)
    out.append(tube('tk', [(0, 0, 0), (0, 0, .5)], .12, wood())); cs = ['#e0303a', '#ffcf5a', '#8fc7ea', '#ff8fb1']; 
    for i in range(26): t = (i + .5) / 26; z = .42 + t * 1.95; r = .92 * (1 - t) ** .9 + .1; a = i * 2.4; out.append(put(ball('bb', .075, mat('bbl' + cs[i % 4], cs[i % 4], .12, .1, coat=1), 18, 12), (r * math.cos(a), r * math.sin(a), z)))
    for i in range(34): t = (i + .5) / 34; z = .4 + t * 2.0; r = .96 * (1 - t) ** .9 + .08; a = i * 3.9; out.append(put(ball('lt', .035, mat('lamp', '#ffe08a', .5, emit=5), 10, 8), (r * math.cos(a), r * math.sin(a), z)))
    out.append(put(prism('st', soft_out(star_out(.24, .5), 3, .2), .07, .03, mat('star', '#ffd24a', .3, emit=1.2, coat=1)), (0, .03, 2.85), (pi / 2, 0, 0))); at(out, p, (0, 0, 0), s)
def xmas_room(ln):
    gl = mat('garl', '#3f8a44', .8, bump=[(24, .9)]); tube('g', ln, .06, gl, 10, 3); cs = ['#ffd24a', '#ff6f7f', '#8fd6ff', '#9be08a']
    for i in range(27): p = ln[int(i * 1.48)]; put(ball('fl', .055, mat('fl' + cs[i % 4], cs[i % 4], .4, emit=3.2), 14, 10), (p[0], 1.93, p[2] - .07))
    xmas_tree((-2.75, .55, 0), 1.12); 
    for x, y, s, c, r in ((-2.0, -.05, .42, '#e0303a', '#ffd24a'), (-2.45, -.45, .34, '#8fd6b4', '#ffffff'), (-3.2, -.35, .38, '#8fc7ea', '#ff8fb1')): b = rbox('gb', s, s, s * .8, .03, cer(c), 3, 0); r1 = rbox('gr', s * 1.02, s * .16, s * .82, .01, cer(r), 2, 0); r2 = rbox('gr', s * .16, s * 1.02, s * .82, .01, cer(r), 2, 0); [setattr(q, 'location', (x, y, 0)) for q in (b, r1, r2)]
@pic('scene.kitchen')
def _(): sun((0, 0, 2), 3.4, 1.05, 1.1); room(); backf('scene.kitchen', 9, (0, 0, 2.0), 6.6, dof=0, px=1250)
@pic('scene.kitchen.xmas')
def _(): sun((0, 0, 2), 3.4, .8, 1.); room(True, '#ffc9d6'); backf('scene.kitchen.xmas', 9, (0, 0, 2.0), 6.6, dof=0, px=1250)
@pic('scene.picnic')
def _():
    sun((0, 0, .4), 2.7, 1.2); g = mat('grass', '#7cc95a', .9, .2, '#a8e07a', .05, mottle=[('#5fb045', 1.2, .6), ('#94dc6a', 5, .5)], bump=[(30, .9, 4)]); gr = grid_mesh('gr', np.array([[(x, y, -.6 + .3 * sstep(4, 12, y) + .08 * math.sin(x * .9) * math.sin(y * .7)) for x in np.linspace(-12, 12, 60)] for y in np.linspace(-5, 16, 50)]), False, False, g); sk_ = rbox('sky', 40, .1, 20, 0, mat('skyb', '#a6e0f7', 1., emit=.75), 1); sk_.location = (0, 18, 6); [put(orb('cl', 1, lambda N: .15 * fbm(N, 2, i), None, mat('cloud', '#ffffff', 1, .3, '#fff', .3, emit=.35), 40, 60, (1.7, .5, .6)), p) for i, p in enumerate(((-3.2, 15, 6.2), (2.8, 16, 7.0), (5.2, 15, 5.4)))]
    w = mat('chw', '#fffaf2', .7, .1); rf = mat('chr', '#e87a92', .6); at([rbox('b', 2.2, 1.6, 1.5, .02, w, 2, 0), prism('rf', [(-1.3, 0), (1.3, 0), (0, 1.05)], 1.9, .02, rf, 1), rbox('tw', .8, .8, 2.5, .02, w, 2, 0), lathe('sp', [(.62, 0), (0, 1.3)], rf, 4), tube('c1', [(0, 0, 0), (0, 0, .5)], .035, cer('#ffd24a')), tube('c2', [(-.15, 0, .3), (.15, 0, .3)], .035, cer('#ffd24a')), prism('dr', [(-.22, 0), (.22, 0), (.22, .55), (.12, .72), (0, .78), (-.12, .72), (-.22, .55)], .05, .01, wood()), put(ball('wn', .2, mat('stgl', '#8fc7ea', .2, emit=.3, coat=1), 24, 16, (1, .2, 1)), (0, 0, 0))], (1.6, 8.5, .1), (0, 0, -.2), 1.15)
    o = {q.name[:2]: q for q in meshes() if q.name[:2] in ('rf', 'tw', 'sp', 'c1', 'c2', 'dr', 'wn')}; o['rf'].location = (0, .95, 1.48); o['rf'].rotation_euler = (pi / 2, 0, 0); o['tw'].location = (0, -.9, 0); o['sp'].location = (0, -.9, 2.5); o['sp'].rotation_euler = (0, 0, pi / 4); o['c1'].location = (0, -.9, 3.7); o['c2'].location = (0, -.9, 3.7); o['dr'].location = (0, -1.28, 0); o['dr'].rotation_euler = (pi / 2, 0, 0); o['wn'].location = (0, -1.32, 1.7)
    for x, y, s in ((-4.0, 8, 1.5), (-2.2, 10, 1.2), (4.9, 8, 1.4), (6.3, 10, 1.6), (-6.0, 9, 1.6)): at([tube('t', [(0, 0, 0), (0, 0, 1.0)], .16, wood()), put(orb('lf', 1, lambda N: .14 * fbm(N, 3, x), lambda N: cmix('#5aa844', '#9bd96a', .5 + .5 * fbm(N, 4, 1)), vm('trl', .8, .2, .06, .05, bump=[(12, .8)]), 50, 70, (.95, .9, .85)), (0, 0, 1.6))], (x, y, -.3), (0, 0, 0), s)
    ln = [(x, 2.6, 3.05 - .22 * math.sin((x + 4) * pi / 2) ** 2) for x in np.linspace(-4, 4, 40)]; tube('ln', ln, .015, cer('#ffffff'), 6, 2); [put(prism('bt', [(-.2, 0), (.2, 0), (0, -.38)][::-1], .02, .005, mat('bunt' + str(i % 4), ('#ff8fb1', '#ffcf5a', '#8fd6b4', '#8fc7ea')[i % 4], .8), 1), (ln[int(i * 2.6)][0], 2.58, ln[int(i * 2.6)][2]), (pi / 2, 0, 0)) for i in range(15)]; backf('scene.picnic', 12, (0, 0, .4), dof=.3)
@pic('scene.xmas')
def _():
    sun((0, 0, .4), 2.7, .85); wall('#c9e2d2', '#fff', 3.4, tiles=False); window(1.5, 2.4, 2.2, 2.3, 3.3, True); xmas_tree((-1.95, 2.3, -.9), 1.15); ln = [(x, 3.0, 4.1 + .2 * math.cos((x + 4) * pi / 1.5)) for x in np.linspace(-4, 4, 40)]; tube('g', ln, .07, mat('garl', '#3f8a44', .8, bump=[(24, .9)]), 10, 3); cs = ['#ffd24a', '#ff6f7f', '#8fd6ff', '#9be08a']; [put(ball('fl', .07, mat('fl' + cs[i % 4], cs[i % 4], .4, emit=3.2), 14, 10), (ln[int(i * 1.48)][0], 2.92, ln[int(i * 1.48)][2] - .08)) for i in range(27)]; rbox('wn', 14, .12, 2.6, 0, mat('wains', '#fff1e2', .6), 1).location = (0, 3.3, -.4); backf('scene.xmas', 12, (0, 0, .4), dof=.4)
@pic('stage.xmas')
def _():
    sun((0, 0, .4), 2.7); tabletop('#ffffff', '#e8505e', 0, -4, .55, 12); plate(.62, rim='#4f9b5a'); [setattr(o, 'location', (0, -.55, 0)) for o in meshes() if o.name.startswith(('pl', 'rm'))]; [at([lathe('c', [(0, 0), (.09, 0), (.09, .5), (0, .52)], mat('wax', '#fff6e8', .5, .6, '#ffe6c0', .2), 24), put(ball('f', .06, mat('flm', '#ffb23a', .5, emit=8), 12, 10, (.7, .7, 1.6)), (0, 0, .64))], (x, .1, 0)) for x in (-1.3, 1.3)]; shoot('stage.xmas', meshes(), view=12, px=1500, frame=((0, 0, .4), NEAR, NEAR), quality=80, crop=True, shadow=False, lens=22)

# ---- things that can be added to the kitchen, each as its own layer in the backdrop's frame ----
def layer(name, objs):
    al = meshes()
    for q in al: q.is_holdout = q not in objs
    shoot(name, objs, view=9, px=1250, frame=((0, 0, 2.0), 6.6, 6.6), lens=22, crop=True, shadow=False, quality=82)
    for q in al: q.is_holdout = False
def fur(c, c2='#fff4e6'): return vm('catfur' + c, .85, .25, .05, 0, sheen=.3, bump=[(34, .7)])
def cat_parts(shut=False):
    O = '#f0a04a'; D_ = '#d9822e'; W = '#fff6ea'
    f = Field((-.6, -.5, -.02), (.6, .5, 1.25), .016); f.d = f.ell((0, .02, .3), (.33, .27, .34)).astype(np.float32); f.add(f.ell((0, -.02, .52), (.24, .22, .24)), .15); f.add(f.ell((0, -.06, .84), (.3, .25, .25)), .05)
    for q in (-1, 1): f.add(f.path([(q * .15, -.02, .99), (q * .25, -.02, 1.17)], [.11, .012]), .04); f.add(f.ell((q * .13, -.22, .08), (.1, .15, .085)), .05); f.add(f.ell((q * .25, .08, .15), (.17, .22, .16)), .08)
    o = [f.mesh('cat', fur(O), smooth=2)]
    def col(P):
        x, y, z = P[:, 0], P[:, 1], P[:, 2]; c = np.tile(hexl(O), (len(P), 1)); st = (np.sin(z * 27 + x * 3) > .55) * ((y > -.05) | ((z > .98) & (np.abs(x) < .1))); c = np.where(st[:, None], hexl(D_), c)
        bib = sstep(1.15, .85, np.sqrt((x / .17) ** 2 + ((z - .45) / .27) ** 2)) * (y < -.05); mz = sstep(1.15, .85, np.sqrt((x / .17) ** 2 + ((z - .75) / .1) ** 2)) * (y < -.2); paw = (z < .14) & (y < -.2); w = np.clip(bib + mz + paw, 0, 1)[:, None]; return c * (1 - w) + hexl(W) * w
    paint(o[0], col); ink = mat('catink', '#3a2015', .3, coat=.6)
    for q in (-1, 1):
        if shut: o.append(tube('ce', [(q * .12 + u * .065, -.305 + .02 * abs(u), .87 - .025 * (1 - u * u)) for u in np.linspace(-1, 1, 7)], .014, ink, 8, 4))
        else: o.append(put(ball('ce', 1, ink, 20, 14, (.047, .03, .062)), (q * .12, -.292, .875))); o.append(put(ball('cg', .016, mat('catg', '#ffffff', .3, emit=1.), 8, 6), (q * .12 - .018, -.325, .9)))
        o += [tube('wh', [(q * .09, -.3, .76 + k * .03), (q * .3, -.3, .76 + k * .06), (q * .43, -.25, .75 + k * .085)], [.006, .005, .002], mat('whisk_', '#ffffff', .5), 6, 4) for k in (-1, 1)]
        o.append(tube('ie', [(q * .175, -.085, 1.04), (q * .225, -.085, 1.12)], [.045, .008], mat('earin', '#ff9dbb', .7), 10, 4))
    o.append(put(ball('nz', 1, mat('catnose', '#ff7f9c', .4), 14, 10, (.032, .022, .024)), (0, -.335, .795))); o.append(tube('mo', [(-.055, -.31, .735), (-.02, -.325, .72), (0, -.328, .748), (.02, -.325, .72), (.055, -.31, .735)], .009, ink, 8, 4))
    o.append(tube('collar', [(.21 * math.cos(a), -.04 + .19 * math.sin(a), .625) for a in np.linspace(0, TAU, 24, endpoint=False)], .028, mat('catc', '#e8455f', .5), 10, 4, closed=True)); o.append(put(ball('bell', .05, steel('brass', '#f2d79a'), 14, 10), (0, -.25, .57)))
    return o
def cat_tail():
    t = tube('tail', [(.24, .1, .1), (.48, .08, .08), (.6, .06, .26), (.56, .05, .52), (.44, .04, .62)], [.085, .08, .075, .07, .055], fur('#f0a04a'), 24, 12); paint(t, lambda P: np.where((np.sin(P[:, 2] * 27 + P[:, 0] * 9) > .5)[:, None], hexl('#d9822e'), np.where((P[:, 2] > .57)[:, None], hexl('#fff6ea'), hexl('#f0a04a')))); return [t]
CAT_AT = (-1.42, 1.78, 2.35)
def kitchen_extra():
    def fresh(): kit.reset(); sun((0, 0, 2), 3.4, 1.05, 1.1); room()
    def placed(o, loc, sc): g = group(o); g.location = loc; g.scale = (sc,) * 3; bpy.context.view_layer.update(); return o
    fresh(); cab = [q for q in meshes() if q.name.split('.')[0] in ('cb', 'cd')]
    wm = mat('cabW', '#f4f4f4', .2, .1, '#ffffff', .05, .5, .1)
    for q in cab:
        if q.name.split('.')[0] == 'cb': q.data.materials.clear(); q.data.materials.append(wm)
    layer('decor.cabinets', [q for q in cab if q.name.split('.')[0] == 'cb'])
    for nm, mk in (('decor.cat', lambda: cat_parts()), ('decor.cat.blink', lambda: cat_parts(True)), ('decor.cat.tail', cat_tail)):
        fresh(); layer(nm, placed(mk(), CAT_AT, .56))
    fresh(); o = []
    for q in (-1, 1):
        x0 = -1.05 + q * 1.02; o.append(grid_mesh('ct', np.array([[(x0 + u * (.2 + .12 * abs(v - .3)) + .0, 1.93 + .06 * math.sin(u * 16), 2.2 + v * 1.95) for u in np.linspace(-1, 1, 40)] for v in np.linspace(0, 1, 30)]), False, False, mat('curt', '#ff7fa3', .85, .1, sheen=.3))); o.append(tube('tb', [(x0 - .22, 1.86, 2.8), (x0, 1.8, 2.77), (x0 + .22, 1.86, 2.8)], .04, cer('#ffd24a')))
    o.append(tube('rod', [(-2.35, 1.95, 4.18), (.25, 1.95, 4.18)], .035, steel('brass', '#f2d79a'))); layer('decor.curtain', o)
    fresh(); o = [lathe('pt', [(0, 0), (.17, 0), (.24, .34), (.26, .36), (0, .36)], cer('#d9825a'), 40)]
    for i in range(16): a = i * 2.4; h = .5 + .25 * (i % 4) / 3; o.append(put(leaf('lf', .5 + .1 * (i % 3), .24, M_leaf(), .2, .3), (.06 * math.cos(a), .06 * math.sin(a), h - .1), (0, -.9 + .25 * (i % 3), a)))
    layer('decor.plant', placed(o, (2.2, 1.5, 1.38), .8))
    fresh(); o = [tube('cord', [(.75, 1.2, 5.6), (.75, 1.2, 4.55)], .012, mat('cord', '#6a4a3a', .6)), lathe('sh', spline([(.42, 0), (.38, .14), (.22, .3), (.08, .36), (0, .36)], 6), cer('#ffcf5a'), 50), put(ball('bu', .13, mat('bulb', '#fff2c0', .4, emit=5), 16, 12), (.75, 1.2, 4.18))]; o[1].location = (.75, 1.2, 4.2); layer('decor.lamp', o)
    fresh(); o = []
    for i in range(30): q = rbox('rn', .22, .06, .24, .01, cer('#e8455f' if i % 2 else '#fff8ec'), 2); q.location = (-3.3 + i * .22 + .1, 1.13, 1.18); o.append(q)
    layer('decor.runner', o)
pic('decor.kitchen')(lambda: kitchen_extra())
