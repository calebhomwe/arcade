"""Tools: as you pick them up (pantry) and held in use (.use, working end = anchor)."""
from kit import *
import kit
from food import *
from larder import *
from dishes import bowlful, piped, tall_glass, basket, M_cream
pic = kit.pic
PINK, MINT, BUTTER, SKY, RED = '#ff8fb1', '#8fd6b4', '#ffcf5a', '#8fc7ea', '#ec3b55'
def wood(key='wd', c='#d9a261', c2='#b97f42'): return mat(key, c, .42, .12, '#e8bb80', .05, .35, .2, mottle=[(c2, 2.2, .5)], bump=[(3.2, .12)])
def sil(c): return mat('sil' + c, c, .34, .25, c, .06, .5, .15)
def hold(objs, a=.78, tilt=.55, roll=0.):
    """tools are modelled with the working end at the origin and the handle along +x; this holds them up to the right"""
    g = group(objs, 'hold'); g.rotation_mode = 'XYZ'; M = Matrix.Rotation(a, 4, 'Z') @ Matrix.Rotation(-tilt, 4, 'Y') @ Matrix.Rotation(roll, 4, 'X'); g.matrix_world = M; return g
def use(name, px=420, anchor=(0, 0, 0), **k): shoot(name + '.use', view='work', px=px, anchor=anchor, shadow=False, **k)
def lay(objs, z=0., a=.5, tilt=0.): g = group(objs); g.rotation_euler = (0, -tilt, a); drop_group(g, z); return g
def drop_group(g, z=0.): bpy.context.view_layer.update(); P = pts_of([o for o in meshes()]); g.location.z += z - P[:, 2].min()

def knife(L=2.6):
    P = [(0, .02), (.1, -.1), (.35, -.27), (.8, -.42), (1.4, -.5), (2.0, -.54), (2.32, -.54), (2.32, .13), (1.4, .16), (.6, .15), (.2, .1)]; b = prism('bl', P, .05, .012, steel('blade', '#e6ebf1', .2), 2, -.025); e = prism('ed', [(.03, -.03), (.12, -.125), (.37, -.29), (.8, -.44), (1.4, -.52), (2.0, -.56), (2.3, -.56), (2.3, -.44), (1.4, -.4), (.8, -.33), (.4, -.2), (.14, -.05)], .058, .012, steel('edge', '#ffffff', .12), 2, -.029)
    h = rbox('h', 1.45, .36, .24, .1, sil(PINK), 5); h.location = (3.02, -.12, 0); f = rbox('f', .12, .4, .26, .04, steel(), 3); f.location = (2.33, -.12, 0); r = [ball('r', .06, steel(), 16, 10, (1, 1, .4)) for _ in range(3)]; [setattr(q, 'location', (2.62 + i * .4, -.12, .12)) for i, q in enumerate(r)]; return [b, e, h, f] + r
def peeler():
    m = sil(MINT); o = [tube('h', [(.72, 0, 0), (1.3, 0, .02), (2.3, 0, 0), (2.7, 0, 0)], [.13, .19, .2, .16], m, flat=.75)]; o += [tube('a', [(.8, 0, 0), (.55, s * .32, 0), (.2, s * .56, 0), (-.02, s * .56, 0)], .075, m) for s in (-1, 1)]; b = rbox('b', .2, 1.08, .045, .015, steel('blade', '#e6ebf1', .2), 2); b.rotation_euler = (0, .35, 0); s = rbox('s', .05, .92, .06, .01, mat('slot', '#5b6470', .5), 2); s.rotation_euler = (0, .35, 0); return o + [b, s]
def whisk(L=3.3):
    o = []; m = steel('wire', '#f2f4f8', .2)
    for i in range(6):
        a = i * pi / 6; P = [(.75 + .75 * math.cos(q), .56 * math.sin(q) * (1 - .32 * math.cos(q)) * math.cos(a), .56 * math.sin(q) * (1 - .32 * math.cos(q)) * math.sin(a)) for q in np.linspace(.02, TAU - .02, 17)]
        o.append(tube('w', P, .032, m, 8, 5))
    o += [tube('h', [(1.45, 0, 0), (1.9, 0, 0), (2.8, 0, 0), (3.3, 0, 0)], [.13, .16, .17, .15], sil(PINK)), tube('c', [(1.4, 0, 0), (1.62, 0, 0)], .16, steel())]; return o
def wspoon():
    f = Field((-.12, -.5, -.2), (1.2, .5, .25), .025); d = f.ell((.48, 0, 0), (.5, .36, .12)); f.d = np.maximum(d, -f.ell((.46, 0, .12), (.42, .28, .12))).astype(np.float32); m = wood(); b = f.mesh('b', m, smooth=3); return [b, tube('h', [(.9, 0, .0), (1.3, 0, .02), (3.0, 0, .02), (3.4, 0, 0)], [.1, .085, .1, .12], m)]
def spatula():
    m = sil(RED); f = Field((-.1, -.62, -.12), (1.35, .62, .12), .022); f.d = f.box((.58, 0, 0), (.58, .5, .035), .03).astype(np.float32); f.d = np.maximum(f.d, -(f.x * .9 + .06 - np.abs(f.y) * .0)).astype(np.float32); [f.cut(f.path([(.32, y, 0), (.88, y, 0)], .055), .02) for y in (-.26, 0, .26)]; b = f.mesh('b', m, smooth=2); return [b, tube('n', [(1.1, 0, 0), (1.35, 0, .05), (1.6, 0, .2), (2.2, 0, .24)], [.07, .06, .06, .08], steel()), tube('h', [(2.1, 0, .24), (2.8, 0, .26), (3.5, 0, .24)], [.13, .16, .15], m)]
def ladle():
    m = steel(); f = Field((-.62, -.62, -.5), (.62, .62, .2), .025); d = f.ell((0, 0, 0), (.55, .55, .46)); d = np.maximum(d, -f.ell((0, 0, .02), (.5, .5, .42))); f.d = np.maximum(d, f.z - .02).astype(np.float32); b = f.mesh('b', m, smooth=2); b.location = (.1, 0, .12); return [b, tube('n', [(.58, 0, .14), (.8, 0, .3), (1.4, 0, .5), (2.4, 0, .6)], [.06, .055, .055, .07], m), tube('h', [(2.3, 0, .6), (2.9, 0, .62), (3.4, 0, .58)], [.11, .15, .14], sil(MINT))]
def tongs(open_=.32):
    m = steel(); o = []
    for s in (-1, 1): o += [tube('a', [(.1, s * open_, 0), (.8, s * (open_ + .1), 0), (2.0, s * .22, 0), (3.0, s * .1, 0)], [.08, .09, .1, .1], m, flat=.4), put(orb('t', .24, lambda N: .02 * np.cos(np.arctan2(N[:, 1], N[:, 0]) * 8), None, sil(PINK), 24, 40, (1.2, .5, .9)), (.05, s * open_, 0))]
    o.append(tube('e', [(2.7, 0, 0), (3.15, 0, 0)], .17, sil(PINK))); return o
def sieve(R=.72, sugar=False):
    m = steel(); g = ball('g', R, None, 44, 24); warp(g, lambda P: P * np.array((1, 1, .72))); bm = bmesh.new(); bm.from_mesh(g.data); bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.z > .02], context='VERTS'); bm.to_mesh(g.data); bm.free(); g.data.materials.append(m); w = g.modifiers.new('w', 'WIREFRAME'); w.thickness = .016
    b = ball('bk', R * .985, mat('mesh_bg', '#cfd6dd', .5, alpha=.35), 44, 24, (1, 1, .72)); bm = bmesh.new(); bm.from_mesh(b.data); bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.z > .02], context='VERTS'); bm.to_mesh(b.data); bm.free()
    o = [g, b, tube('r', [(R * math.cos(a), R * math.sin(a), 0) for a in np.linspace(0, TAU, 36, endpoint=False)], .05, m, closed=True), tube('n', [(R, 0, 0), (1.4, 0, .02), (1.8, 0, .02)], .05, m), tube('h', [(1.7, 0, .02), (2.3, 0, .03), (2.9, 0, .02)], [.11, .15, .13], sil(PINK))]
    if sugar: o.append(put(orb('su', 1, lambda N: .06 * fbm(N, 4, 1), None, mat('sugp', '#ffffff', .95, .4, '#ffffff', .1, bump=[(20, .4)]), sc=(R * .85, R * .85, .3)), (0, 0, -.08)))
    return o
def pbrush(): 
    m = mat('bris', '#f6e6c8', .75, .2, '#fff4dc', .05, bump=[(40, .8)]); b = rbox('b', .62, .72, .2, .07, m, 4); b.location = (.3, 0, 0); rn = random.Random(1); hair = [tube('hr', [(rn.uniform(-.06, .02), rn.uniform(-.33, .33), rn.uniform(-.08, .08)), (.4, rn.uniform(-.3, .3), rn.uniform(-.07, .1))], .022, m, 6, 2) for _ in range(46)]; f = rbox('f', .3, .78, .26, .05, steel(), 3); f.location = (.68, 0, 0); return [b, f] + hair + [tube('h', [(.8, 0, 0), (1.3, 0, .02), (2.4, 0, 0), (2.8, 0, 0)], [.2, .14, .16, .14], wood())]
def shaker_():
    lathe('b', spline([(0, 0), (.6, 0), (.68, .08), (.66, .7), (.58, 1.3), (0, 1.3)], 6), cer(PINK), 64); lathe('c', spline([(.6, 1.26), (.66, 1.3), (.66, 1.5), (.56, 1.66), (.28, 1.76), (0, 1.78)], 6), steel(), 64); h = mat('hole', '#5a4a48', .8); [put(ball('h', .045, h, 12, 8, (1, 1, .5)), (r * math.cos(a), r * math.sin(a), 1.78 if r == 0 else 1.768 if r < .3 else 1.722)) for r, n in ((0, 1), (.24, 6), (.42, 10)) for a in np.linspace(0, TAU, n, endpoint=False)]; emblem(prism('h', heart_out(.36), .05, .02, cer('#ffffff')), .665, .62); return meshes()
def icingbag(c='#ffe3ec', full='#ff9dbb'):
    f = Field((-.2, -.75, -.75), (3.0, .75, .75), .035); r = np.hypot(f.y, f.z); a = np.arctan2(f.z, f.y); R = np.interp(f.x, [.3, .9, 1.6, 2.1, 2.35, 2.6, 2.95], [.13, .38, .6, .5, .2, .22, .42]); f.d = (r - R * (1 + .03 * np.sin(a * 6 + f.x * 3) + .1 * np.sin(a * 7) * np.clip((f.x - 2.1) * 2, 0, 1))).astype(np.float32); f.d = np.maximum(f.d, np.maximum(.3 - f.x, f.x - 2.92)).astype(np.float32); b = f.mesh('b', mat('bag' + c, c, .5, .35, full, .12, .25, .3, bump=[(6, .2)]), smooth=4)
    n = lathe('n', [(.045, 0), (.06, .02), (.17, .42), (.2, .44), (.2, .5), (0, .5)], steel(), 40, wob=lambda a, r, z: 1 + (.25 * math.cos(a * 6) if z < .06 else 0)); n.rotation_euler = (0, pi / 2, 0); t = tube('t', [(2.42, .24 * math.cos(q), .24 * math.sin(q)) for q in np.linspace(0, TAU, 14, endpoint=False)], .05, cer(full), closed=True); return [b, n, t]
def jug(c='#ffffff', rim=SKY, liq=None, H=1.75):
    m = cer(c); o = [lathe('j', [(max(0, a), b) for a, b in spline([(0, 0), (.62, 0), (.74, .08), (.8, .6), (.74, 1.2), (.78, H - .1), (.82, H), (.78, H), (.72, H - .12), (.68, 1.2), (.7, .3), (0, .2)], 6)], m, 90, wob=lambda a, r, z: 1 + (.34 * math.exp(-((a - pi) / .3) ** 2) * max(0, (z - H + .55) / .55) if z > H - .55 else 0)), tube('h', [(.74, 0, H - .25), (1.25, 0, H - .28), (1.36, 0, .9), (1.15, 0, .5), (.78, 0, .42)], [.1, .1, .1, .1, .09], m)]
    b = lathe('bd', [(.795, .5), (.815, .52), (.815, .8), (.79, .82)], cer(rim), 90); o.append(b)
    if liq: o.append(lathe('l', [(0, H - .28), (.7, H - .28)], liq, 60))
    return o
def rpin(): m = wood(); return [tube('r', [(-1.6, 0, .36), (0, 0, .36), (1.6, 0, .36)], .36, m, 48), tube('a', [(-2.2, 0, .36), (2.2, 0, .36)], .09, wood('wd2', '#c48a4a', '#a06a30')), tube('h1', [(-2.55, 0, .36), (-2.2, 0, .36), (-1.85, 0, .36)], [.15, .18, .14], sil(PINK)), tube('h2', [(1.85, 0, .36), (2.2, 0, .36), (2.55, 0, .36)], [.14, .18, .15], sil(PINK))]
def masher(): m = steel(); P = [(.12, -.62, 0), (.12, -.3, 0), (0, -.3, 0)]; z = [(.0 + .0 * i, -.6 + .2 * i, 0) for i in range(7)]; w = tube('w', [((-.16 if i % 2 else .16), -.6 + .15 * i, 0) for i in range(9)], .06, m, 12, 8); return [w, tube('a', [(0, -.56, 0), (.6, -.5, .02), (1.0, -.12, .04), (1.5, 0, .05)], .055, m), tube('b', [(0, .56, 0), (.6, .5, .02), (1.0, .12, .04), (1.5, 0, .05)], .055, m), tube('h', [(1.4, 0, .05), (2.2, 0, .06), (2.9, 0, .05)], [.13, .18, .16], sil(MINT))]
def sauceb(c='#e0302a'): 
    b = lathe('b', spline([(0, 0), (.5, 0), (.62, .06), (.62, 1.2), (.52, 1.5), (0, 1.52)], 6), sil(c), 60); emblem(prism('h', heart_out(.4), .05, .02, cer('#ffffff')), .62, .62); n = lathe('n', [(0, 2.2), (.05, 2.2), (.07, 2.15), (.24, 1.56), (.42, 1.52), (.42, 1.4)], sil('#ffffff'), 40); return [o for o in meshes()]
def flip_x(objs):
    """model stands on z=0 with its mouth up at height h -> mouth at the origin, body along +x"""
    bpy.context.view_layer.update(); h = max(pts_of([o])[:, 2].max() for o in objs); g = group(objs, 'fl'); g.matrix_world = Matrix(((0, 0, -1, h), (0, 1, 0, 0), (1, 0, 0, 0), (0, 0, 0, 1))); bpy.context.view_layer.update(); return [g]
def held(name, build, px=420, a=.78, tilt=.55, roll=0., lying=True, lpx=340, la=.62):
    @pic(name)
    def _(build=build, name=name):
        studio(1.7); o = build()
        if lying: g = group(o); g.rotation_euler = (roll * .0, 0, la); drop_group(g); shoot(name, **PK(lpx))
        else: shoot(name, **PK(lpx))
        clear(); [bpy.data.objects.remove(e) for e in list(bpy.context.scene.objects) if e.type == 'EMPTY']
        o = build(); 
        if not lying: o = flip_x(o)
        hold(o, a, tilt, roll); use(name, px)
held('knife', knife, 430, .72, .35, .9); held('peeler', peeler, 330, .8, .5); held('whisk', whisk, 400, .8, .7); held('spoon', wspoon, 420, .8, .6); held('spatula', spatula, 430, .8, .35); held('ladle', ladle, 400, .8, .5); held('tongs', tongs, 400, .8, .45); held('brush', pbrush, 340, .8, .55); held('masher', masher, 340, .8, .9)
held('shaker', shaker_, 260, 1.05, 1.0, lying=False, lpx=220); held('sauce', sauceb, 230, 1.05, 1.0, lying=False, lpx=180); held('icingbag', icingbag, 330, .95, .85)
@pic('sieve')
def _(): studio(1.7); g = group(sieve(sugar=False)); g.rotation_euler = (0, 0, .5); drop_group(g); shoot('sieve', **PK(340)); clear(); o = sieve(sugar=True); g = group(o); g.rotation_euler = (0, 0, .6); drop_group(g); shoot('sugarsieve', **PK(340)); clear(); g = group(sieve(sugar=True)); g.rotation_euler = (0, 0, .6); g.location = (0, 0, .5); use('sieve', 420, (0, 0, .5))
@pic('jug')
def _(): studio(1.4); jug(); shoot('jug', **PK(290)); clear(); mk = mat('milk', '#fffdf7', .3, .5, '#fff6e8', .2, .5); g = group(jug(liq=mk)); g.rotation_euler = (0, -1.15, .3); g.location = (1.5, .4, .9); bpy.context.view_layer.update(); sp = g.matrix_world @ Vector((-1.08, 0, 1.74)); use('jug', 400, tuple(sp))
@pic('rollingpin')
def _(): studio(2.0); g = group(rpin()); g.rotation_euler = (0, 0, .5); shoot('rollingpin', **PK(400)); clear(); rpin(); shoot('rollingpin.use', view='work', px=880, anchor=(0, 0, .36))
@pic('grater')
def _():
    studio(1.5); m = steel('grt', '#dde3ea', .3); dk = mat('gh', '#565f6b', .5); w0, w1, H = .72, .5, 2.0; V = [(sx * w * 1.0, sy * w * .8, z) for z, w in ((0, w0), (H, w1)) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; o = mesh('b', V, [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (4, 5, 6, 7)], m, smooth=False); bev(o, .06, 4)
    for r in range(7):
        for c in range(5):
            z = .28 + r * .23; k = z / H; w = w0 + (w1 - w0) * k; x = ((c - 2) + (.5 if r % 2 else 0) - .12) * .22; 
            if abs(x) > w - .13: continue
            y = -w * .8; put(ball('t', .075, m, 16, 10, (1, .55, .8)), (x, y, z)); put(ball('h', .05, dk, 14, 8, (1.05, .5, .55)), (x, y - .028, z - .03))
    for r in range(9): 
        z = .3 + r * .18; k = z / H; w = w0 + (w1 - w0) * k; [put(ball('t', .035, dk, 10, 6, (.4, 1, .8)), (w, y, z)) for y in np.linspace(-.35, .35, 5)]
    tube('h', [(-.34, 0, H), (-.36, 0, H + .3), (0, 0, H + .44), (.36, 0, H + .3), (.34, 0, H)], .1, sil(PINK)); rbox('f', w0 * 2.14, w0 * 1.75, .12, .05, sil(PINK), 4, -.02); g = group(meshes()); g.rotation_euler = (0, 0, -.45); shoot('grater', **PK(280))
@pic('grater.use')
def _():
    studio(1.8); m = steel('grt', '#dde3ea', .3); dk = mat('gh', '#4d5560', .5); rbox('p', 2.5, 3.1, .1, .05, m, 4, 0); fr = sil(PINK); tube('fr', [(-1.28, -1.55, .06), (-1.28, 1.45, .06), (0, 1.62, .06), (1.28, 1.45, .06), (1.28, -1.55, .06), (0, -1.68, .06)], .1, fr, closed=True); tube('hd', [(-.5, 1.6, .06), (-.42, 2.2, .1), (0, 2.42, .1), (.42, 2.2, .1), (.5, 1.6, .06)], .12, fr)
    for r in range(11):
        for c in range(9):
            x = ((c - 4) + (.5 if r % 2 else 0) - .25) * .28; y = (r - 5) * .27
            if abs(x) > 1.14: continue
            put(ball('t', .1, m, 18, 12, (1, .85, .75)), (x, y, .09)); put(ball('h', .066, dk, 14, 8, (1.1, .62, .5)), (x, y - .035, .135))
    shoot('grater.use', view='work', px=560, anchor=(0, 0, .1))
@pic('bowl')
def _(): studio(1.9); bowlful(1.7, 1.25, cer(PINK)); i = [(1.62 * math.cos(a), 1.62 * math.sin(a), 1.25) for a in np.linspace(0, TAU, 40, endpoint=False)]; tube('r', i, .07, cer('#ffffff'), closed=True); ring_band('s', 1.4, .62, .74, cer('#ffffff'), .06); shoot('bowl', **PK(360))
def fpan(R=1.5, c='#3f434d', out=PINK, a=-.6, L=2.0):
    ins = mat('nonst', c, .38, coat=.35, coat_r=.25, bump=[(60, .03)]); o = [lathe('po', spline([(0, 0), (R * .8, 0), (R * .92, .06), (R, .36), (R + .03, .42)], 5), cer(out), 100), lathe('pi', spline([(R + .03, .42), (R - .02, .44), (R * .94, .34), (R * .84, .09), (R * .78, .07), (0, .07)], 5), ins, 100)]
    h = [tube('hd', [(R * .98, 0, .3), (R + .4, 0, .42), (R + .9, 0, .5), (R + L, 0, .5)], [.12, .13, .17, .19], sil('#fff1dc'), flat=.6), tube('hr', [(R * .95, 0, .28), (R + .35, 0, .4)], .15, steel(), flat=.6)]; g = group(h); g.rotation_euler = (0, 0, a); return o
@pic('pan')
def _(): studio(1.9); fpan(); shoot('pan', **PK(400))
def cpot(R=1.3, H=1.25, c=RED, lid=True):
    m = cer(c); o = [lathe('p', spline([(0, 0), (R * .9, 0), (R, .1), (R, H - .04), (R + .05, H), (R + .02, H + .03), (R - .06, H)], 5), m, 100), lathe('pi', [(R - .06, H), (R - .08, .12), (0, .1)], cer('#fff1dc'), 90)]; o += [tube('e', [(s * R * .97, -.32, H * .72), (s * (R + .28), -.3, H * .76), (s * (R + .28), .3, H * .76), (s * R * .97, .32, H * .72)], .1, m) for s in (-1, 1)]
    if lid: o += [lathe('l', spline([(R + .05, H + .02), (R, H + .1), (R * .7, H + .26), (R * .3, H + .34), (0, H + .35)], 6), m, 100), lathe('k', spline([(.1, H + .33), (.12, H + .42), (.24, H + .5), (.22, H + .62), (0, H + .66)], 6), sil('#fff1dc'), 50)]
    return o
@pic('pot')
def _(): studio(1.7); cpot(); shoot('pot', **PK(360))
@pic('tray')
def _(): studio(2.1); m = steel('tray', '#cfd5dc', .3); rbox('t', 3.8, 2.6, .1, .05, m, 4, 0); tube('r', [(-1.88, -1.28, .16), (1.88, -1.28, .16), (1.88, 1.28, .16), (-1.88, 1.28, .16)], .07, m, 12, 14, closed=True); shoot('tray', **PK(400))
@pic('board')
def _(): studio(1.9); m = wood(); f = Field((-2.1, -1.4, -.05), (2.1, 1.4, .3), .03); f.d = f.box((0, 0, .11), (1.8, 1.15, .11), .1).astype(np.float32); f.cut(f.cap((1.5, 0, -1), (1.5, 0, 1), .16), .04); f.mesh('b', m, smooth=3); put(tomato(.45)[0] if False else leaf('l', .7, .22, M_leaf(), .2, .2), (-.6, -.3, .24)); mini_ = group(tomato(.42)); mini_.location = (.2, .25, .55); shoot('board', **PK(400))
@pic('blender')
def _():
    studio(1.8); c = cer(PINK); lathe('b', spline([(0, 0), (.95, 0), (1.0, .1), (.9, .7), (.66, .95), (0, .96)], 6), c, 80); put(lathe('k', spline([(.22, 0), (.22, .1), (.16, .14), (0, .14)], 4), cer('#ffffff'), 40), (0, -.93, .42), (pi / 2 - .12, 0, 0)); g = glass('dglass', '#f2fafc', .03, .6, power=3., clear=1); lathe('g', [(0, .98), (.56, .98), (.6, 1.05), (.86, 2.7)], g, 80); lathe('l', [(0, 1.02), (.53, 1.02), (.7, 2.0), (0, 2.02)], mat('shake', '#ff9dbb', .25, .6, '#ffc6d6', .2, .6, .1, mottle=[('#ffb8cd', 2.4, .7)]), 70); tube('rim', [(.86 * math.cos(a), .86 * math.sin(a), 2.7) for a in np.linspace(0, TAU, 40, endpoint=False)], .035, mat('rimg', '#e6f4f7', .05, .2, '#ffffff', .1, 1., .02), closed=True); lathe('ld', spline([(.9, 2.7), (.92, 2.82), (.8, 2.92), (.36, 2.95), (.34, 3.1), (0, 3.12)], 5), c, 80); tube('h', [(.68, 0, 1.3), (1.2, 0, 1.45), (1.32, 0, 2.2), (.84, 0, 2.5)], .09, c); shoot('blender', **PK(230))
@pic('glass')
def _(): studio(1.4); tall_glass(.72, 1.9); shoot('glass', **PK(190))
@pic('mug')
def _(): studio(1.3); c = cer(SKY); lathe('mg', spline([(0, 0), (.72, 0), (.86, .08), (.9, .5), (.9, 1.35), (.88, 1.4), (.82, 1.35), (.8, .5), (.6, .2), (0, .2)], 6), c, 90); tube('h', [(.86, 0, 1.12), (1.32, 0, 1.1), (1.38, 0, .68), (1.24, 0, .38), (.85, 0, .34)], .1, c); emblem(prism('h', heart_out(.42), .05, .02, cer('#ffffff')), .89, .72); shoot('mug', **PK(270))
@pic('skewer')
def _(): studio(1.8); m = mat('skw', '#dcb074', .6); [tube('s', [(-1.9, y, .06), (0, y, .06), (1.9, y, .06)], [.05, .05, .02], m) for y in (-.3, -.1, .1, .3)]; tube('t', [(-.6, .42 * math.cos(q), .1 + .12 * math.sin(q)) for q in np.linspace(0, TAU, 14, endpoint=False)], .04, cer(PINK), closed=True); g = group(meshes()); g.rotation_euler = (0, 0, .5); shoot('skewer', **PK(340))
MAN = [(0, 1.28), (.3, 1.2), (.42, .95), (.36, .7), (.24, .56), (.5, .5), (.86, .56), (1.02, .4), (.94, .18), (.6, .1), (.4, .06), (.42, -.3), (.6, -.8), (.56, -1.06), (.3, -1.12), (.14, -.94), (0, -.55)]
def man_out(s=1.): R = [(x, y) for x, y in MAN]; L = [(-x, y) for x, y in MAN[1:-1]][::-1]; return [(x * s, y * s) for x, y in curve2(R + L, 6)]
def tree_out(s=1.): P = [(0, 1.2), (.5, .5), (.28, .5), (.78, -.15), (.5, -.15), (1.0, -.85), (.2, -.85), (.2, -1.15)]; Q = P + [(-x, y) for x, y in P[::-1][:-1]]; return [(x * s, y * s) for x, y in soft_out(Q, 5, .22)]
def bell_out(s=1.): P = [(0, 1.1), (.2, 1.02), (.5, .7), (.62, .1), (.72, -.4), (1.0, -.72), (.95, -.88), (.3, -.9), (.2, -1.12), (0, -1.18)]; Q = P + [(-x, y) for x, y in P[1:-1][::-1]]; return [(x * s, y * s) for x, y in curve2(Q, 5)]
CUTS = {'star': lambda s=1.: soft_out(star_out(1.15 * s, .55), 6, .2), 'heart': lambda s=1.: heart_out(1.1 * s, 60), 'round': lambda s=1.: [(s * math.cos(a), s * math.sin(a)) for a in np.linspace(0, TAU, 60, endpoint=False)], 'man': man_out, 'tree': tree_out, 'bell': bell_out}
def cutter(kind, c=PINK, h=.62):
    P = np.array(CUTS[kind]()); n = len(P); t = np.roll(P, -1, 0) - np.roll(P, 1, 0); t /= np.linalg.norm(t, axis=1)[:, None]; N = np.stack([t[:, 1], -t[:, 0]], 1); area_ = np.sum(P[:, 0] * np.roll(P[:, 1], -1) - np.roll(P[:, 0], -1) * P[:, 1]); N = N if area_ > 0 else -N; rows = []
    for off, z in ((0, 0), (.0, h * .72), (.12, h * .78), (.14, h * .9), (.1, h), (-.02, h), (-.05, h * .9), (-.05, 0)): Q = P + N * off; rows.append(np.stack([Q[:, 0], Q[:, 1], np.full(n, z)], -1))
    return grid_mesh('ct', np.array(rows), True, True, sil(c))
for i, (k, c) in enumerate((('star', BUTTER), ('heart', PINK), ('round', MINT), ('man', RED), ('tree', '#5fb56a'), ('bell', SKY))):
    def f(k=k, c=c): studio(1.3); cutter(k, c); shoot('cutter.' + k, view='pick', px=250); shoot('cutter.' + k + '.use', view='work', px=360, anchor=(0, 0, 0))
    pic('cutter.' + k)(f)
@pic('plate')
def _(): from dishes import plate; studio(1.9); plate(1.9); shoot('plate', view='front', px=420)
@pic('mitt')
def _():
    studio(1.5); f = Field((-1.1, -.5, -.1), (1.3, .5, 2.7), .035); f.d = f.ell((0, 0, 1.55), (.78, .3, .95)).astype(np.float32); f.add(f.path([(-.05, 0, .35), (0, 0, 1.2)], [.62, .7]) * 1.0 + .0, .2); f.d = np.maximum(f.d, np.abs(f.y) - .3).astype(np.float32); f.add(f.path([(.45, 0, 1.0), (.85, 0, 1.35), (.95, 0, 1.62)], [.26, .25, .24]), .16); f.d = np.maximum(f.d, .12 - f.z).astype(np.float32); f.mesh('m', mat('mitt', PINK, .85, .1, PINK, .05, sheen=.4, bump=[(5, .3), (60, .2)]), smooth=5); c = rbox('c', 1.44, .72, .42, .12, mat('cuff', '#ffffff', .85, .1, bump=[(60, .3)]), 5, 0); emblem(prism('h', heart_out(.42), .06, .025, mat('hf', '#ffffff', .8)), .27, 1.5); g = group(meshes()); g.rotation_euler = (0, .12, -.15); shoot('mitt', view='front', px=250)
@pic('timer')
def _(): 
    studio(1.2); g = group(strawberry()); g.rotation_euler = (pi, 0, 0); clear(); [bpy.data.objects.remove(e) for e in list(bpy.context.scene.objects) if e.type == 'EMPTY']; m = mat('tmr', RED, .2, .3, '#ff6a7a', .1, 1., .04); b = orb('b', 1, lambda N: -.1 * (N[:, 2] < -.75), None, m, sc=(1, 1, .92)); b.location = (0, 0, .8); w = lathe('w', [(.96, .74), (1.02, .76), (1.02, .9), (.96, .92)], cer('#fff6e4'), 90); [put(rbox('t', .035, .02, .1 if i % 3 else .15, .008, mat('tk', '#8a2433', .6), 2), (1.025 * math.cos(a), 1.025 * math.sin(a), .83), (0, 0, a + pi / 2)) for i, a in enumerate(np.linspace(0, TAU, 24, endpoint=False))]; gl_ = M_leaf(); [put(leaf('s', .62, .16, gl_, .2, .45), (0, 0, 1.68), (0, 0, i * TAU / 7)) for i in range(7)]; tube('st', [(0, 0, 1.66), (0, 0, 1.86), (.08, 0, 2.02)], [.07, .06, .08], M_stem()); sd = mat('sbs', '#f6cf5c', .35); [put(ball('sd', .045, sd, 12, 8, (.7, .6, 1.3)), (.98 * math.cos(a) * math.cos(q), .98 * math.sin(a) * math.cos(q), .8 + .92 * math.sin(q)), (0, 0, a)) for i, (a, q) in enumerate([(i * 2.4, .28 + (i % 4) * .16) for i in range(26)])]; shoot('timer', **PK(260))
@pic('juicer')
def _():
    studio(1.5); c = cer(BUTTER); bowlful(1.25, .72, c); lathe('dm', spline([(.62, .3), (.56, .5), (.36, .86), (.12, 1.08), (0, 1.1)], 7), c, 120, wob=lambda a, r, z: 1 + .12 * math.cos(a * 10) * (1 - z / 1.3)); tube('h', [(1.2, 0, .55), (1.6, 0, .58), (1.72, 0, .4), (1.24, 0, .3)], .09, c); lathe('j', [(.5, .3), (1.05, .32)], mat('lem', '#ffe875', .08, .5, '#fff3ae', .3, 1., .03), 60); shoot('juicer', view='front', px=360)
@pic('basket')
def _(): studio(2.0); basket(1.75, .85); shoot('basket', **PK(380))
@pic('oven')
def _():
    studio(1.6); c = cer(PINK); rbox('b', 2.4, 1.9, 2.5, .14, c, 5, 0); rbox('d', 2.05, .1, 1.45, .1, cer('#ffb3c8'), 4, .25).location = (0, -.96, 0); rbox('w', 1.55, .06, .85, .1, mat('wn', '#ff9a3a', .2, emit=.9, coat=1), 4, .5).location = (0, -1.02, 0); tube('h', [(-.8, -1.05, 1.55), (-.75, -1.18, 1.56), (.75, -1.18, 1.56), (.8, -1.05, 1.55)], .06, steel()); [put(lathe('k', spline([(.14, 0), (.14, .1), (.1, .13), (0, .13)], 4), cer('#ffffff'), 30), (x, -.96, 2.1), (pi / 2, 0, 0)) for x in (-.75, -.25, .25, .75)]; rbox('t', 2.5, 2.0, .1, .04, cer('#fff4f6'), 4, 2.5); [put(lathe('b', [(0, 0), (.36, 0), (.36, .05), (0, .06)], mat('burn', '#4a4650', .5), 40), (x, y, 2.6)) for x, y in ((-.6, .4), (.6, .4), (-.6, -.4), (.6, -.4))]; g = group(meshes()); g.rotation_euler = (0, 0, -.4); shoot('oven', **PK(300))
