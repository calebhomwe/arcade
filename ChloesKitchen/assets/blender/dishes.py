"""Finished dishes, stacking layers, cooking states."""
from kit import *
import kit
from food import *
from larder import *
pic = kit.pic
kit.VIEWS['dish'] = 30
D = lambda px=600, **k: dict(view='dish', px=px, **k)

# ------------------------------------------------------------------ helpers
def plate(R=1.9, col='#ffffff', rim='#ff9dbb', z=0.):
    c = cer(col); lathe('pl', [(0, z), (R * .55, z), (R * .6, z + .03), (R * .97, z + .2), (R, z + .235), (R * .985, z + .262), (R * .95, z + .25), (R * .62, z + .1), (R * .56, z + .085), (0, z + .08)], c, 110)
    lathe('rm', [(R * .9, z + .222), (R * .94, z + .249), (R * .945, z + .254), (R * .9, z + .235)], cer(rim), 110); return z + .085
def piped(name, P, R, m, lobes=7, depth=.2, twist=.0, n=10, seg=70):
    S = spline([tuple(p) + (r,) for p, r in zip(P, R)], n); C = np.array([s[:3] for s in S]); Rr = np.array([s[3] for s in S]); T = np.gradient(C, axis=0); T /= np.linalg.norm(T, axis=1)[:, None]; u = np.cross(T[0], (0, 0, 1.)); u /= np.linalg.norm(u); a = np.linspace(0, TAU, seg, endpoint=False); G = []
    for i in range(len(C)): u = u - T[i] * (u @ T[i]); u /= np.linalg.norm(u); w = np.cross(T[i], u); r = Rr[i] * (1 + depth * np.cos(lobes * a + twist * i)); G.append(C[i] + np.outer(np.cos(a) * r, u) + np.outer(np.sin(a) * r, w))
    return grid_mesh(name, np.array(G), m=m)
def swirl(R=.6, H=.9, turns=2.6, m=None, z=0., w=.3, lobes=7, at=(0, 0)):
    n = 30; P = []; Q = []
    for i in range(n): t = i / (n - 1); r = (R - w * .8) * (1 - t) ** .85; a = t * turns * TAU; P.append((at[0] + r * math.cos(a), at[1] + r * math.sin(a), z + w * .7 + H * t)); Q.append(w * (1 - .55 * t) if i < n - 1 else .02)
    return piped('sw', P, Q, m or M_cream(), lobes)
def M_cream(c='#fffaf0', k='cream'): return mat(k, c, .42, .6, c, .16, .3, .2)
def drips(R, z, m, n=9, seed=1, down=.45, th=.07, res=.035, top=None):
    rn = random.Random(seed); f = Field((-R - .3, -R - .3, z - down - .3), (R + .3, R + .3, z + .3), res); f.d = f.ell((0, 0, z), (R * .72, R * .7, th)).astype(np.float32)
    for i in range(n): a = i / n * TAU + rn.uniform(-.2, .2); l = rn.uniform(.25, 1) * down; q = R * rn.uniform(1.0, 1.03); f.add(f.path([(R * .4 * math.cos(a), R * .4 * math.sin(a), z), (q * .93 * math.cos(a), q * .93 * math.sin(a), z), (q * 1.02 * math.cos(a), q * 1.02 * math.sin(a), z - .1), (q * 1.03 * math.cos(a), q * 1.03 * math.sin(a), z - .1 - l)], [th * 1.4, th * 1.2, th * 1.1, th * 1.25]), .11)
    return f.mesh('dr', m, smooth=2)
def M_syrup(): return mat('syrupD', '#b45c12', .06, .5, '#e08a2a', .2, 1., .02, mottle=[('#d07a1e', 1.6, .6)])
def mini(o, loc, rot=(0, 0, 0), sc=1.):
    g = group(o if isinstance(o, list) else [o]); g.location = loc; g.rotation_euler = rot; g.scale = (sc,) * 3; return g
def pancake(R=1.2, h=.22, z=0., k=.5, seed=1, m=None):
    """k: 0 raw batter, .5 golden, 1 too brown"""
    def col(x, y, s, th, zn):
        P = np.stack([x, y, 0 * x], -1).reshape(-1, 3); n = fbm(P, 2.6, seed).reshape(x.shape); f = fbm(P, 8, seed + 3).reshape(x.shape); raw = cmix('#fff0c0', '#f7dc9a', .5 + .4 * n); g = cmix('#f0b252', '#c67420', .45 + .34 * n + .16 * f); d = cmix('#8a4a16', '#4d260c', .5 + .4 * n)
        c = raw * (1 - min(1, k * 2)) + g * min(1, k * 2) if k <= .5 else g * (2 - 2 * k) + d * (2 * k - 1); rim = np.exp(-((s - .93) / .05) ** 2)[..., None] * (.8 if k > .1 else .2); c = c * (1 - rim) + hexl('#f8dda0' if k < .75 else '#b8823e') * rim; e = np.maximum(sstep(.965, .99, s), zn > 0)[..., None]; return c * (1 - e) + cmix('#fbe2a8', '#f1c67c', .5 + .4 * np.sin(th * 7)) * e
    return slab('pk', lambda t: R * (1 + .014 * np.sin(3 * t + seed) + .01 * np.sin(7 * t)), h, h * .48, lambda x, y, s, th: .02 * fbm(np.stack([x, y, 0 * x], -1).reshape(-1, 3), 3, seed).reshape(x.shape) - (.05 * sstep(.75, 1.05, fbm(np.stack([x, y, 0 * x], -1).reshape(-1, 3), 9, 5)).reshape(x.shape) if k < .2 else 0), col, m or vm('pkm', .5, .45, .12, .25, .25, bump=[(24, .12)]), z0=z)
def cake_stack(n=4, z=0.):
    for i in range(n): o = pancake(1.22 - .02 * i, .23, z + i * .235, .5, i + 1); o.location = (.03 * math.sin(i * 2.4), .03 * math.cos(i * 2.4), 0); o.rotation_euler = (0, 0, i * 1.7)
    return z + n * .235
def tri_toast(size=1.1, k=.7, h=.3, bread=True):
    """bread cut corner to corner: triangle lying flat"""
    rho = outline_rho(soft_out([(-size, -size * .52), (size, -size * .52), (0, size * .66)], 6, .12))
    def col(x, y, s, th, z): Q_ = np.stack([x, y, 0 * x], -1).reshape(-1, 3); n = fbm(Q_, 2.6, 5).reshape(x.shape); c = cmix('#f4c878', '#b8661e', np.clip(.25 + k * .5 + .4 * n, 0, 1)); e = (z > 0)[..., None] * (y < -size * .4)[..., None]; side = cmix('#fff0cf', '#f4d8a0', .5 + .3 * n) * e + hexl('#a8601e') * (1 - e); q = np.maximum(sstep(.95, .99, s), z > 0)[..., None]; return c * (1 - q) + side * q
    return slab('tt', rho, h, .06, lambda x, y, s, th: .012 * fbm(np.stack([x, y, 0 * x], -1).reshape(-1, 3), 9, 2).reshape(x.shape), col, vm('bread', .7, .35, .12, .08, .3, bump=[(26, .3)]), nr=60)
def curds(R=.9, H=.5, n=26, seed=2, m=None):
    rn = random.Random(seed); f = Field((-R - .4, -R - .4, -.1), (R + .4, R + .4, H + .5), .035); f.d = f.ell((0, 0, .1), (R * .95, R * .9, H * .7)).astype(np.float32)
    for i in range(n): a = i * 2.4; d = R * math.sqrt((i + .5) / n); f.add(f.ell((d * math.cos(a), d * math.sin(a), H * (1 - (d / R) ** 2) * .8 + .12), (rn.uniform(.18, .3), rn.uniform(.16, .27), rn.uniform(.13, .2)), Euler((rn.uniform(-.5, .5), rn.uniform(-.5, .5), rn.random() * 6))), .05)
    f.d += (.012 * np.sin(f.x * 13) * np.sin(f.y * 14)).astype(np.float32); o = f.mesh('cu', m or vm('curd', .32, .6, .18, .5, .12), smooth=2); paint(o, lambda P: cmix('#ffc21e', '#ffe27a', .5 + .5 * fbm(P, 2.6, 2))); return o
def chives(n, R, z, seed=1, zf=None):
    m = mat('chive', '#4fa52e', .4, .3, '#8fd860', .05, .4); rn = random.Random(seed); 
    for i in range(n): a = rn.random() * TAU; d = R * math.sqrt(rn.random()); L = .09; t = tube('cv', [(-L, 0, 0), (L, 0, 0)], .032, m, 10, 2); put(t, (d * math.cos(a), d * math.sin(a), (zf(d) if zf else z)), (rn.uniform(-.4, .4), rn.uniform(-.4, .4), rn.random() * 6))
def basil(loc, s=.5, a=0.): 
    m = mat('basil', '#3f9a2e', .36, .35, '#7fcf50', .06, .5, mottle=[('#66bb42', 3, .6)]); [put(leaf('b', s, s * .34, m, .2, .15), loc, (0, -.2, a + q)) for q in (-.9, .9, 0)]
def shine_bowl(R, H, col, z=0.): return bowlful(R, H, cer(col), z)

# ------------------------------------------------------------------ breakfast
@pic('pancakes')
def _():
    studio(2.0); z = plate(1.95, rim='#ffb84a'); t = cake_stack(4, z); drips(1.08, t + .02, M_syrup(), 9, 3, .5); b = rbox('bt', .52, .5, .2, .06, M_butter(), 4, t + .07); put(b, (.05, -.05, 0), (.04, .03, .5)); mini(strawberry(), (1.36, -.72, z + .3), (-.9, .4, .3), .3); [put(blueberry(.16), p, (.4, i, 0)) for i, p in enumerate(((1.0, -1.16, z + .15), (.68, -1.32, z + .15), (1.62, -.24, z + .15)))]; shoot('pancakes', **D())
def berry_top(z, n=5, R=.55):
    for i in range(n): a = i / n * TAU + .3; mini(sberry_slice(.16) if i % 2 else strawberry(False), (R * math.cos(a), R * math.sin(a), z + (.1 if i % 2 else .24)), ((-.5, .2, a) if i % 2 == 0 else (.35 * math.sin(a), -.35 * math.cos(a), a - pi / 2)), .34 if i % 2 else .3)
@pic('berrycakes')
def _():
    studio(2.0); z = plate(1.95); t = cake_stack(4, z); drips(1.08, t + .02, mat('bsy', '#d01a38', .06, .5, '#ff5a70', .2, 1., .02), 9, 5, .5); swirl(.46, .42, 1.8, z=t + .05, w=.23); berry_top(t + .04, 6, .72); mini(strawberry(), (0, 0, t + .78), (-.3, .2, 0), .27); shoot('berrycakes', **D())
@pic('scramble')
def _():
    studio(2.0); z = plate(1.95, rim='#8fd6b4'); a = tri_toast(1.0, .62); put(a, (-.95, .52, z), (.0, 0, .5)); b = tri_toast(1.0, .62); put(b, (-.62, .78, z + .2), (.18, .1, -.2)); o = curds(1.05, .6, 34); put(o, (.42, -.28, z)); 
    chives(26, .85, 0, 3, lambda d: z + .72 - .5 * (d / 1.05) ** 2); [p.__setattr__('location', p.location + Vector((.42, -.28, 0))) for p in bpy.context.scene.objects if p.name.startswith('cv')]; [mini(tomato(.34), q, (.1, .1, i)) for i, q in enumerate(((-1.12, -.62, z + .26), (-.66, -1.02, z + .26)))]; shoot('scramble', **D())
@pic('frenchtoast')
def _():
    studio(2.0); z = plate(1.95, rim='#c9a4f0'); [put(tri_toast(1.18, .75, .34), (x, y, z + h), r) for x, y, h, r in ((-.35, .42, 0, (0, 0, .25)), (.3, .1, .34, (.06, -.04, -.5)), (-.05, .0, .68, (.02, .06, .9)))]; drips(.62, z + 1.05, M_syrup(), 7, 4, .5); swirl(.36, .32, 1.6, z=z + 1.06, w=.19); [put(blueberry(.17), p, (.4, i, 0)) for i, p in enumerate(((1.15, -.75, z + .15), (.85, -1.05, z + .15), (1.42, -.45, z + .15), (-.2, -.28, z + 1.22), (1.1, -.45, z + .4)))]; mini(strawberry(), (-1.12, -.85, z + .3), (-.9, -.3, -.2), .3); mini(strawberry(), (-.7, -1.16, z + .28), (-.9, .5, .5), .27); shoot('frenchtoast', **D())
def avo_fan(z, n=6, w=1.5):
    for i in range(n):
        o = slab('af', lambda t: np.where(np.cos(t) > 0, 1, .55) / np.sqrt((np.cos(t) / .3) ** 2 + (np.sin(t) / .72) ** 2), .1, .045, None, lambda x, y, s, th, q: cmix('#f4f0a0', '#c3dd70', sstep(.1, .8, x / .3)) * (1 - (np.maximum(sstep(.9, .97, s), q > 0) * (np.cos(th) > -.1))[..., None]) + hexl('#79a93a') * (np.maximum(sstep(.9, .97, s), q > 0) * (np.cos(th) > -.1))[..., None], vm('avoF', .34, .55, .14, .5, .12), nr=30, na=90); put(o, ((i - (n - 1) / 2) * w / n, .05 * math.sin(i * 1.3), z + .02), (0, -.42, .12 * math.sin(i)))
@pic('avotoast')
def _():
    studio(1.9); z = plate(1.95, rim='#8fd6b4'); b = bread_slice(.7, .3, z); b.scale = (1.28, 1.28, 1); f = curds(.9, .16, 18, 5, vm('avm', .5, .5, .14, .2, .2)); paint(f, lambda P: cmix('#b9d667', '#dcec9a', .5 + .5 * fbm(P, 4, 1))); f.location = (0, -.05, z + .24); avo_fan(z + .42, 7, 1.7); [mini(tomato_slice(1, .24), p, r, .3) for p, r in (((.62, -.62, z + .42), (.25, .1, 0)), ((.18, -.78, z + .42), (.25, 0, .5)), ((-.62, -.66, z + .42), (.2, -.1, 1)))]
    sd = ball('s', .045, mat('ses', '#fff0c6', .45), 12, 9, (1.5, .95, .5)); rn = random.Random(2); [copy(sd, (rn.uniform(-.8, .8), rn.uniform(-.55, .6), z + .62), (0, 0, rn.random() * 6)) for _ in range(26)]; ch = mat('chf', '#d8301c', .3, coat=.5); [put(rbox('c', .07, .06, .02, .006, ch, 1), (rn.uniform(-.8, .8), rn.uniform(-.55, .6), z + .64), (rn.random(), rn.random(), rn.random() * 6)) for _ in range(22)]; sd.hide_render = True; shoot('avotoast', **D())
@pic('grilledcheese')
def _():
    studio(1.9); z = plate(1.95, rim='#ffb84a'); cm = mat('melt', '#ffb31f', .18, .6, '#ffd45a', .2, .9, .05)
    def half(loc, rot):
        a = tri_toast(1.2, .85, .3); c = Field((-1.4, -1.1, -.3), (1.4, 1.1, .5), .04); c.d = c.box((0, .0, .02), (1.0, .42, .07), .05).astype(np.float32); [c.add(c.cap((x, -.55, .02), (x + .04, -.68, .02 - l), .09, .1), .1) for x, l in ((-.7, .22), (-.35, .34), (.05, .18), (.4, .3), (.72, .16))]; m = c.mesh('m', cm, smooth=3); b = tri_toast(1.2, .85, .3); a.location = (0, 0, 0); m.location = (0, -.05, .33); b.location = (0, 0, .38); g = group([a, m, b]); g.location = loc; g.rotation_euler = rot
    half((-.42, .42, z), (0, 0, .3)); half((.45, -.28, z + .32), (.24, .05, -.25)); basil((1.25, -1.0, z + .05), .5, .4); shoot('grilledcheese', **D())

# ------------------------------------------------------------------ drinks
def tall_glass(R=.78, H=2.5, liq=None, fill=.86, rb=.62):
    g = glass('dglass', '#f2fafc', .03, .6, power=3., clear=1); lathe('g', [(0, 0), (rb * .95, 0), (rb, .06), (R, H)], g, 90); tube('rimg', [(R * math.cos(a), R * math.sin(a), H) for a in np.linspace(0, TAU, 40, endpoint=False)], .028, mat('rimg', '#e6f4f7', .05, .2, '#ffffff', .1, 1., .02), 10, 6, closed=True)
    if liq: k = .16 + (H - .16) * fill; r1 = rb - .08 + (R - rb) * (k / H); lathe('l', [(0, .17), (rb - .09, .17), (r1, k - .03), (r1 - .04, k), (0, k)], liq, 80); return k, r1
def straw(a, b, c1='#ff5f8c', c2='#ffffff', r=.075):
    o = tube('st', [a, tuple((np.array(a) + np.array(b)) / 2), b], r, None, 16, 60); L = Vector(b) - Vector(a); o.data.materials.append(vm('straw', .3, .1, .03, .6)); paint(o, lambda P: cmix(c1, c2, (((P - np.array(a)) @ np.array(L.normalized()) * 3.4) % 1 > .5) * 1.)); return o
@pic('milkshake')
def _():
    studio(2.1); m = mat('shake', '#ff9dbb', .25, .6, '#ffc6d6', .2, .6, .1, mottle=[('#ffb8cd', 2.4, .7), ('#f0628c', 8, .25)]); k, r = tall_glass(.86, 2.35, m, .97, .64); [swirl(.8, .95, 2.7, z=k - .1, w=.34)]; put(cherry1(), (.06, -.02, k + 1.12), (.1, .2, 0), .2); tube('cs', [(.08, 0, k + 1.24), (.16, 0, k + 1.5), (.34, .02, k + 1.66)], .022, M_stem()); straw((.42, .12, k - .5), (.86, .3, k + 1.75)); mini(strawberry(), (-.84, -.22, 2.26), (-.35, -.2, .3), .36)
    b = tube('drz', [(.42 * (1 - t * .7) * math.cos(t * 9), .42 * (1 - t * .7) * math.sin(t * 9) - .04, k + .32 + t * .62) for t in np.linspace(0, 1, 22)], .034, mat('bsy', '#d01a38', .06, .5, '#ff5a70', .2, 1., .02)); b.scale = (1.55, 1.55, 1); [mini([q], (.9 * math.cos(i * 1.7) * .55, .9 * math.sin(i * 1.7) * .5, k + .1)) for i, q in enumerate(())]; shoot('milkshake', view='front', px=330)
def ice(s=.4): return rbox('ice', s, s, s, s * .18, glass('iceg', '#e8f6fb', .3, .85, .05, 1.6), 4)
@pic('lemonade')
def _():
    studio(2.0); m = mat('lem', '#ffe875', .08, .5, '#fff3ae', .3, 1., .03, mottle=[('#fff2a0', 1.6, .6)]); k, r = tall_glass(.86, 2.4, m, .86, .66); col, top = citrus_face(); w = slab('ls', lambda t: 1 + 0 * t, .16, .05, top, col, vm('citf', .24, .6, .14, .8, .07), nr=90); put(w, (.8, -.05, 2.42), (pi / 2, .35, .5), .5); w2 = slab('ls', lambda t: 1 + 0 * t, .16, .05, top, col, vm('citf', .24, .6, .14, .8, .07), nr=90); put(w2, (-.22, -.12, k - .02), (.12, 0, .4), .46); [put(ice(.36), p, r_) for p, r_ in (((.3, -.3, k + .02), (.3, .2, .6)), ((.18, .35, k + .02), (.1, .5, .1)))]; g = mat('mint', '#4fb05a', .4, .35, '#8fe09a', .06, .4, mottle=[('#7fd080', 3, .6)], bump=[(9, .5)]); [put(leaf('mi', .52, .19, g, .2, .1), (-.28, .28, k + .06), (0, -.75 + .15 * i, i * 1.3)) for i in range(5)]; straw((.1, .2, .6), (.42, .32, 3.5), '#ffd02a'); shoot('lemonade', view='front', px=330)
@pic('hotchocolate')
def _():
    studio(1.8); c = cer('#d8343c'); lathe('mg', spline([(0, 0), (.72, 0), (.9, .08), (.98, .5), (.98, 1.5), (.96, 1.56), (.9, 1.5), (.88, .5), (.6, .2), (0, .2)], 6), c, 90); tube('h', [(.94, 0, 1.25), (1.42, 0, 1.22), (1.5, 0, .72), (1.36, 0, .4), (.93, 0, .36)], .11, c); s = prism('sn', soft_out(star_out(.34, .5, 6), 3, .2), .05, .02, cer('#ffffff')); emblem(s, .97, .8, 1.25); lathe('ch', [(0, 1.36), (.88, 1.36)], mat('hc', '#6b371c', .2, .4, '#a0603a', .1, .8), 60); swirl(.72, .55, 2.0, z=1.3, w=.32); mm = [mat('mm1', '#fffaf4', .6, .6, '#ffffff', .15), mat('mm2', '#ffc6d6', .6, .6, '#ffdfe8', .15)]
    for i, (p, r) in enumerate((((-.5, -.42, 1.52), (.5, .3, 0)), ((.42, -.5, 1.5), (.2, 1.2, .3)), ((.62, .2, 1.56), (.9, .2, 0)), ((-.62, .22, 1.52), (.1, .5, 0)))): q = rbox('m', .32, .32, .3, .09, mm[i % 2], 5); put(q, p, r)
    can = [(.5, .3, 1.3), (.62, .36, 2.3), (.66, .38, 2.62), (.86, .36, 2.86), (1.1, .32, 2.8), (1.16, .3, 2.56)]; o = tube('cn', can, .085, vm('candy', .2, .4, .1, 1., .04), 20, 24); paint(o, lambda P: cmix('#ffffff', '#e0242e', ((P[:, 2] * 2.6 + P[:, 0] * 1.5) % 1 > .5) * 1.)); [put(prism('ps', soft_out(star_out(.07, .5), 2, .2), .03, .01, cer('#ffd24a')), (.3 * math.cos(i * 2.4) * (i % 3 + 1) / 2, .3 * math.sin(i * 2.4) * (i % 3 + 1) / 2 - .1, 1.98 - .12 * (i % 3)), (.3, .2, i)) for i in range(0)]; shoot('hotchocolate', view='front', px=430)

# ------------------------------------------------------------------ bakery
def cookie(R=.62, k=.5, seed=1, chips=9, h=.2, dough=None):
    a, b = [('#fbe3b0', '#f3cf90'), ('#e9b464', '#bf7a30'), ('#8f5422', '#5c300f')][0 if k < .2 else 1 if k < .8 else 2]
    def col(x, y, s, th, z): n = fbm(np.stack([x, y, 0 * x], -1).reshape(-1, 3), 5, seed).reshape(x.shape); return cmix(a, b, np.clip(.3 + .35 * n + .5 * sstep(.6, 1, s), 0, 1))
    o = [slab('ck', lambda t: R * (1 + .025 * np.sin(4 * t + seed) + .02 * np.sin(9 * t + seed)), h, h * .5, lambda x, y, s, th: .05 * np.sqrt(np.clip(1 - s * s, 0, 1)) + .022 * fbm(np.stack([x, y, 0 * x], -1).reshape(-1, 3), 6 / R * .62, seed + 1).reshape(x.shape), col, vm('ckm', .62, .4, .1, .08, .3, bump=[(20, .4)]), nr=50, na=130)]; rn = random.Random(seed)
    for i in range(chips): d = R * .82 * math.sqrt((i + .5) / chips); q = i * 2.4 + seed; c = chip(); put(c, (d * math.cos(q), d * math.sin(q), h - .015), (rn.uniform(-.5, .5), rn.uniform(-.5, .5), 0), R * rn.uniform(.95, 1.25)); o.append(c)
    return o
@pic('cookies')
def _():
    studio(2.0); z = plate(1.95, rim='#8fc7ea'); 
    for i, (p, r) in enumerate((((-.78, .5, z), (0, 0, 0)), ((.72, .55, z), (0, 0, 1)), ((-.05, -.62, z), (0, 0, 2)), ((-.95, -.55, z + .06), (0, .14, 3)), ((.98, -.42, z + .08), (.1, -.12, 4)), ((0, .12, z + .24), (.05, 0, 5)))): mini(cookie(.68, .5, i + 1, 10), p, r)
    mini(cookie(.68, .5, 8, 10), (.42, -.75, z + .3), (.55, .1, .4)); shoot('cookies', **D())
def cupcake(frost, wrap, topper=None, kind='cream'):
    o = [lathe('wr', [(.0, 0), (.44, 0), (.66, .62), (.63, .62), (0, .5)], cer(wrap), 120, wob=lambda a, r, z: 1 + .035 * math.cos(a * 26))]; c = orb('ck', .66, lambda N: .02 * fbm(N, 4, 1), lambda N: cmix('#f2c67c', '#cf8d3e', .5 + .4 * fbm(N, 3, 2)), vm('ckt', .7, .4, .1, .05, .3, bump=[(20, .3)]), sc=(1, 1, .45)); put(c, (0, 0, .6)); o.append(c); s = swirl(.66, .72, 2.5, mat('fr' + frost, frost, .4, .55, frost, .14, .35, .2), .68, .3); o.append(s); cols = ['#ff5d8f', '#ffc23d', '#6fd08c', '#6fb4ff', '#c58bf5']; rn = random.Random(3)
    for i in range(22): a = rn.random() * TAU; t = rn.random(); r = .62 * (1 - t * .8); q = tube('sp', [(-.05, 0, 0), (.05, 0, 0)], .018, cer(cols[i % 5]), 8, 2); put(q, (r * math.cos(a), r * math.sin(a), .92 + t * .55), (rn.random(), rn.random(), rn.random() * 6)); o.append(q)
    if topper == 'berry': g = mini(strawberry(), (0, 0, 1.72), (-.35, .25, 0), .24); o.append(g)
    elif topper == 'cherry': q = cherry1(); put(q, (0, 0, 1.62), (0, .1, 0), .17); o.append(q); o.append(tube('cs', [(0, 0, 1.72), (.06, 0, 1.94), (.2, .02, 2.06)], .018, M_stem()))
    elif topper == 'star': q = put(prism('st', soft_out(star_out(.27, .5), 4, .22), .09, .03, cer('#ffd24a')), (0, .04, 1.82), (pi / 2, 0, -1)); o.append(q)
    return o
@pic('cupcakes')
def _():
    studio(1.9); z = plate(1.95, rim='#ffb84a'); mini(cupcake('#ff9dbb', '#fff4e2', 'berry'), (-.72, .32, z)); mini(cupcake('#fff6e6', '#8fc7ea', 'cherry'), (.78, .4, z)); mini(cupcake('#9fe0c0', '#ffd9e4', 'star'), (.05, -.72, z), (0, 0, 1)); shoot('cupcakes', **D(560))
def roll(R=.5, k=.5, cross=True, seeds=0):
    a, b = [('#fbecc8', '#f3dba4'), ('#f0b458', '#b5661c'), ('#8a4c18', '#50290c')][0 if k < .2 else 1 if k < .8 else 2]; o = orb('rl', R, lambda N: .012 * fbm(N, 2.4, 2) - (.05 * R * 2 * (np.exp(-(N[:, 0] / .07) ** 2) + np.exp(-(N[:, 1] / .07) ** 2)) * sstep(.45, .8, N[:, 2]) if cross else 0), lambda N: cmix('#f8dfae' if .2 < k < .8 else a, cmix(a, b, np.clip(.45 + .5 * N[:, 2] + .25 * fbm(N, 2.4, 3), 0, 1)), sstep(-.55, .15, N[:, 2])), vm('rolm', .3 if k > .1 else .55, .4, .12, .75 if k > .1 else .1, .12), sc=(1, 1, .74)); return o
def basket(R=1.8, H=.85, m=None):
    m = m or mat('wick', '#c98d4e', .6, .15, '#e0ac6c', .05, .2, mottle=[('#a86f34', 5, .6)]); n = 26
    for k in range(8): z = .06 + k * H / 8; r = R * (.8 + .2 * z / H); tube('w', [((r + .035 * (1 if (i + k) % 2 else -1)) * math.cos(TAU * i / n / 1), (r + .035 * (1 if (i + k) % 2 else -1)) * math.sin(TAU * i / n), z) for i in range(n)], .062, m, 10, 4, closed=True)
    for i in range(n): a = TAU * i / n; tube('u', [(R * .8 * math.cos(a), R * .8 * math.sin(a), 0), (R * math.cos(a), R * math.sin(a), H)], .05, m, 8, 3)
    tube('rm', [(R * 1.01 * math.cos(a), R * 1.01 * math.sin(a), H + .03) for a in np.linspace(0, TAU, 40, endpoint=False)], .09, m, closed=True); lathe('fl', [(0, .03), (R * .8, .03)], m, 50)
def cloth_ring(R, z, c1='#ffffff', c2='#ff7fa6', seed=1, k=5.5):
    a = np.linspace(0, TAU, 220, endpoint=False); rr_ = np.linspace(.1, 1.18, 40); P = []; 
    for r in rr_: rag = 1 + .05 * np.sin(a * 4 + 1) * r; q = R * r * rag; zz = z + .5 * np.clip(r - .72, 0, .3) * 2.2 - 1.6 * np.clip(r - 1.02, 0, 1) + .035 * np.sin(a * 11 + seed) * sstep(.6, 1.1, r); P.append(np.stack([q * np.cos(a), q * np.sin(a), zz], -1))
    P = np.array(P); u = (np.sin(P[..., 0] * k) > 0) * .5 + (np.sin(P[..., 1] * k) > 0) * .5; o = grid_mesh('cl', P, m=vm('cloth', .85, .1, .05, 0, bump=[(60, .25)]), col=cmix(c1, c2, u)); solid(o, .03); return o
@pic('breadrolls')
def _():
    studio(2.0); basket(1.75, .8); cloth_ring(1.62, .55); 
    for i in range(6): a = i * TAU / 5 + .3; r = .92 if i < 5 else 0; put(roll(.62), (r * math.cos(a), r * math.sin(a), .96 if i < 5 else 1.26), (.1 * math.sin(a), -.1 * math.cos(a), a))
    shoot('breadrolls', **D(560))
def lattice_pie(R=1.45, k=.5, fill='#d99032', z=0., cut=False):
    a, b = [('#fbeabf', '#f4d99c'), ('#eeb45c', '#bb7024'), ('#85481a', '#4c260c')][0 if k < .2 else 1 if k < .8 else 2]; m = vm('crst', .5, .35, .1, .35, .2, bump=[(16, .2)]); pc = lambda P: cmix(a, b, np.clip(.4 + .45 * fbm(P, 3, 2) + .25 * sstep(.2, .7, P[:, 2] - z), 0, 1)); d = lathe('dsh', [(0, z), (R * .78, z), (R * .82, z + .03), (R * 1.04, z + .5), (R * 1.0, z + .52), (0, z + .3)], cer('#ff9dbb'), 100); f = orb('fl', 1, lambda N: .05 * fbm(N, 4, 2), None, mat('af' + fill, fill, .12, .5, '#ffcf70', .2, .9, .06, mottle=[('#f3b854', 2.4, .7)]), sc=(R * .96, R * .96, .22)); put(f, (0, 0, z + .46)); out = [d, f]
    for ax in (0, 1):
        for i in range(-2, 3):
            c = i * R * .36; h = math.sqrt(max(.01, (R * .97) ** 2 - c * c)); P = []
            for t in np.linspace(-1, 1, 15): x = t * h; zz = z + .5 + .2 * math.sqrt(max(0, 1 - (x * x + c * c) / R ** 2)) + .035 * math.cos(x / (R * .36) * pi + (ax + i) * pi); P.append((x, c, zz) if ax == 0 else (c, x, zz))
            o = tube('lt', P, .15, m, 14, 5, flat=.36); paint(o, pc); out.append(o)
    rm = grid_mesh('rim', np.array([np.stack([(R * 1.0 + (.13 + .03 * np.cos(t * 26)) * math.cos(q)) * np.cos(t), (R * 1.0 + (.13 + .03 * np.cos(t * 26)) * math.cos(q)) * np.sin(t), z + .56 + (.1 + .035 * np.cos(t * 26)) * math.sin(q)], -1) for q in np.linspace(0, TAU, 14, endpoint=False) for t in [np.linspace(0, TAU, 260, endpoint=False)]]), True, True, m); paint(rm, pc); out.append(rm); return out
@pic('applepie')
def _(): studio(1.7); lattice_pie(); mini(apple(), (1.55, -1.12, .33), (0, .1, .5), .4); put(leaf('l', .5, .16, M_leaf(), .2, .2), (1.05, -1.45, .05), (0, 0, .2)); shoot('applepie', **D())
def pizza(R=1.75, k=.5, z=0., tops=True):
    a, b = [('#fbeecb', '#f5dfae'), ('#efbc6a', '#c07a2c'), ('#8a5020', '#50290f')][0 if k < .2 else 1 if k < .8 else 2]; ch = [('#fff0c0', '#ffe39a'), ('#ffd45e', '#f0a02e'), ('#c98228', '#8a4c14')][0 if k < .2 else 1 if k < .8 else 2]
    def top(x, y, s, th): P = np.stack([x, y, 0 * x], -1).reshape(-1, 3); return .22 * np.exp(-((s - .9) / .065) ** 2) * (1 + .2 * np.sin(th * 9 + 2 * np.sin(th * 4))) + .035 * fbm(P, 3.4, 2).reshape(x.shape) * (s < .82)
    def col(x, y, s, th, zn): P = np.stack([x, y, 0 * x], -1).reshape(-1, 3); n = fbm(P, 3.2, 3).reshape(x.shape); c = cmix(ch[0], ch[1], np.clip(.45 + .5 * n, 0, 1)); sauce = sstep(.4, .8, fbm(P, 2.6, 9).reshape(x.shape)) * .85 + sstep(.76, .8, s) * (s < .85); sauce = np.clip(sauce, 0, 1)[..., None]; c = c * (1 - sauce) + cmix('#e0452a', '#c4301a', .5 + .5 * n) * sauce; e = np.maximum(sstep(.8, .84, s), zn > 0)[..., None]; return c * (1 - e) + cmix(a, b, np.clip(.4 + .5 * n, 0, 1)) * e
    slab('pz', lambda t: R * (1 + .012 * np.sin(5 * t)), .16, .07, top, col, vm('pzm', .38, .45, .12, .4, .16, bump=[(14, .15)]), nr=130, na=300, z0=z)
    if tops:
        for i in range(7): t = i * 2.4; d = R * (.24 + .42 * ((i * .618) % 1)); mini(tomato_slice(1, .2), (d * math.cos(t), d * math.sin(t), z + .195), (.03, .03, i), .27)
        for i in range(6): t = i * 2.4 + 1.1; d = R * (.3 + .38 * ((i * .38) % 1)); o = pepper_ring(('#3f9a2c', '#ffc23a')[i % 2], ('#86cc4a', '#ffe07a')[i % 2], .2); mini(o, (d * math.cos(t), d * math.sin(t), z + .19), (0, 0, i), .23)
        for i in range(5): t = i * 2.4 + 2.0; d = R * .5; basil((d * math.cos(t), d * math.sin(t), z + .24), .4, i)
@pic('pizza')
def _(): studio(2.0); w = mat('bwood', '#d9a261', .45, .1, '#e8bb80', .05, .3, .2, mottle=[('#b97f42', 2, .5)]); lathe('bd', [(0, 0), (2.05, 0), (2.1, .05), (2.1, .13), (2.05, .17), (0, .17)], w, 100); rbox('h', .9, .5, .17, .08, w, 4, 0).location = (2.45, 0, 0); pizza(z=.17); g = group(meshes()); g.rotation_euler = (0, 0, -.5); shoot('pizza', **D(640))

# ------------------------------------------------------------------ mains
def noodles(R=1.15, H=.55, n=90, z=0., seed=2, col=('#ffdf86', '#f3c55c')):
    m = [mat(f'nd{i}', mixh(col[0], col[1], i / 2), .32, .5, '#ffe9a8', .1, .5, .12) for i in range(3)]; rn = random.Random(seed)
    for i in range(n):
        k = i / n; r0 = R * (1.0 - .75 * k) * rn.uniform(.55, 1.05); a0 = rn.random() * TAU; arc = rn.uniform(2.2, 5); cx, cy = rn.uniform(-.2, .2) * R, rn.uniform(-.2, .2) * R; P = []
        for j in range(9): a = a0 + arc * j / 8; q = r0 * (1 + .12 * math.sin(j * 1.7 + i)); x, y = cx + q * math.cos(a), cy + q * math.sin(a); d = min(1, math.hypot(x, y) / (R * 1.15)); P.append((x, y, z + .06 + H * (1 - d * d) * (.35 + .65 * k) + .03 * math.sin(j * 2.3 + i)))
        tube('n', P, .055, m[i % 3], 8, 5)
def meatball(r=.32, k=.5, seed=1):
    a, b = [('#e0776a', '#c4544a'), ('#9c5a34', '#6b3818'), ('#5a2f16', '#371a0a')][0 if k < .2 else 1 if k < .8 else 2]; return orb('mb', r, lambda N: r * (.05 * fbm(N, 3.4, seed) + .04 * fbm(N, 9, seed)), lambda N: cmix(a, b, .5 + .45 * fbm(N, 4, seed)), vm('mbm', .45, .3, .08, .4, .2, bump=[(20, .3)]), None and 0 or 70, 100)
@pic('spaghetti')
def _():
    studio(1.95); z = plate(1.95, rim='#ff8a6a'); noodles(1.3, .66, 110, z); s = curds(.78, .28, 22, 7, vm('tsc', .2, .5, .14, .8, .08)); paint(s, lambda P: cmix('#c9301a', '#ef5a34', .5 + .5 * fbm(P, 4, 1))); s.location = (0, 0, z + .5); [put(meatball(.27, .5, i), p) for i, p in enumerate(((-.3, -.32, z + .92), (.36, -.22, z + .93), (.02, .32, z + 1.0)))]; basil((.02, -.05, z + 1.1), .46, -1.2); rn = random.Random(1); pm = mat('parm', '#fff3c4', .6, .4); [put(tube('p', [(-.07, 0, 0), (0, .02, .01), (.07, 0, 0)], .018, pm, 6, 3), (rn.uniform(-.7, .7), rn.uniform(-.7, .5), z + .9), (rn.random(), rn.random(), rn.random() * 6)) for _ in range(26)]; shoot('spaghetti', **D())
def dumpling(k=.5, s=1.):
    """half moon with pleats, flat side down"""
    a, b = [('#fff6e4', '#f7e6c6'), ('#ffe9bf', '#dc9a48'), ('#c98a42', '#7a4517')][0 if k < .2 else 1 if k < .8 else 2]; n, q = 90, 60; u = np.linspace(-1, 1, n); v = np.linspace(0, TAU, q, endpoint=False); U, V = np.meshgrid(u, v, indexing='ij'); w = np.sqrt(np.clip(1 - np.abs(U) ** 2.4, 0, 1)); X = U * .95; Y = .4 * w * np.cos(V) - .12 * U ** 2 + .06; Z = .46 * w * np.maximum(-.42, np.sin(V)) + .2 * w; top = np.exp(-((V - pi / 2) / .5) ** 2); Z = Z + top * w * (.1 + .06 * np.sin(U * 22)); Y = Y + top * .07 * np.sin(U * 22 + .8)
    P = np.stack([X, Y, Z], -1) * s; o = grid_mesh('dp', P, m=vm('dpm', .4, .55, .14, .35, .18)); paint(o, lambda P: cmix(a, b, np.clip(.25 + .4 * fbm(P, 3, 2) + .65 * sstep(.2, -.05, P[:, 2]), 0, 1))); return o
@pic('dumplings')
def _():
    studio(2.0); w = mat('bamb', '#dcae6c', .5, .15, '#efc98c', .05, .3, mottle=[('#c08f4e', 6, .5)]); lathe('st', [(0, .1), (1.6, .1), (1.62, 0), (1.82, 0), (1.84, .05), (1.84, .68), (1.8, .72), (1.7, .72), (1.68, .68), (1.68, .2), (0, .2)], w, 100); [tube('b', [(1.85 * math.cos(a), 1.85 * math.sin(a), z) for a in np.linspace(0, TAU, 40, endpoint=False)], .035, mat('bamb2', '#b67f3e', .6), closed=True) for z in (.12, .62)]
    lf = ruffle(3.0, 1.35, 3, M_let(), cup=.03, n=40, k=44, ruf=.05); put(lf, (-1.5, 0, .2)); 
    [put(dumpling(.42, .7), p, (0, 0, r)) for p, r in (((-.78, .55, .36), .2), ((.62, .7, .36), -.15), ((-.05, .02, .4), .05), ((-.85, -.52, .36), -.2), ((.78, -.45, .36), .3))]; bw = bowlful(.62, .4, cer('#ffffff')); bw.location = (1.75, -1.55, 0); sy = lathe('sy', [(0, .3), (.52, .3)], mat('soy', '#4a2412', .08, .2, coat=1), 50); sy.location = (1.75, -1.55, 0); shoot('dumplings', **D(620))
def skewer(items, L=3.6, k=.5):
    out = [tube('sk', [(-L / 2 - .75, 0, 0), (0, 0, 0), (L / 2 + .4, 0, 0)], [.05, .05, .03], mat('skw', '#dcb074', .6))]; n = len(items); ch = [('#ffd9b8', '#f5bd94'), ('#efae58', '#b4681f'), ('#7e4719', '#4a260c')][0 if k < .2 else 1 if k < .8 else 2]; dk = 0 if k < .8 else .55
    for i, it in enumerate(items):
        x = (i - (n - 1) / 2) * L / n
        if it == 'c': o = orb('c', .36, lambda N: .05 * fbm(N, 2.3, i) - .16 * (np.max(np.abs(N), 1) - .75), lambda N: cmix(ch[0], ch[1], .45 + .5 * fbm(N, 2.2, i)), vm('skc', .5, .45, .12, .18, .3), 40, 60, (.92, 1.05, .95))
        elif it in 'pyg': c = {'p': '#e0321f', 'y': '#ffbe28', 'g': '#4fa334'}[it]; c = mixh(c, '#3a1c0c', dk); o = rbox('p', .16, .74, .7, .06, mat('skp' + it + str(k), c, .24, .45, c, .1, 1., .06), 4); o.rotation_euler = (.2 * i, 0, .08)
        elif it == 'o': o = slab('o', lambda t: .38 + 0 * t, .14, .05, None, lambda x, y, s, th, z: cmix(mixh('#f4e2f2', '#5a2c18', dk), mixh('#c98ac0', '#5a2c18', dk), (.5 + .5 * np.cos(s * 20)) * .8), vm('sko', .25, .5, .1, .7)); o.rotation_euler = (0, pi / 2, 0)
        elif it == 't': o = orb('t', .36, None, None, mat('skt' + str(k), mixh('#e22a1a', '#4a1408', dk), .2, .5, '#ff6a4a', .14, 1., .05), 40, 60)
        elif it == 'm': o = orb('m', .34, None, None, mat('skm' + str(k), mixh('#e9cfae', '#5a3418', dk + (.15 if k > .2 else 0)), .5, .4, '#fff0dc', .1, .2), 40, 60, (.8, 1.05, 1.05))
        elif it == 'z': o = slab('z', lambda t: .4 + 0 * t, .26, .06, None, lambda x, y, s, th, z: cmix(mixh('#eef5c4', '#6a4018', dk), '#3f8a2c', np.maximum(sstep(.86, .92, s), z > 0)), vm('skz', .3, .5, .1, .5)); o.rotation_euler = (0, pi / 2, 0)
        else: continue
        o.location = (x, 0, 0) if it not in 'oz' else (x - .07, 0, 0); out.append(o)
    return out
KB = 'cptgcoycmzcpt'
@pic('kebabs')
def _():
    studio(2.1); z = plate(2.15, rim='#8fd6b4'); [mini(skewer(q, 3.0), (dx, y, z + h), (.2, 0, r), .98) for q, dx, y, h, r in (('ctgcoycpz', 0, .62, .42, .1), ('zcptcgomc', .05, -.05, .44, .02), ('cytcpgczt', -.05, -.72, .42, -.06))]; [mini(slab('lw', lambda t: np.where(np.sin(t) > 0, 1, .08), .3, .06, None, lambda x, y, s, th, q: cmix('#ffe14a', '#fff2a8', .5), vm('citf', .24, .6, .14, .8, .07), nr=30), p, r, .34) for p, r in (((1.55, -1.0, z + .05), (.5, 0, .4)),)]; g = M_leaf(); [put(leaf('l', .4, .13, g, .2, .2), (-1.5, -1.05, z + .04), (0, -.2, i * 1.2)) for i in range(5)]; shoot('kebabs', **D(620))
def taco():
    n, q = 70, 40; a = np.linspace(-1, 1, n); r = np.linspace(0, 1, q); P = np.zeros((n, q, 3)); 
    A = np.linspace(0, TAU, 160, endpoint=False); rr2 = np.linspace(.02, 1, 40); G = []
    for t in rr2: x = t * np.cos(A) * 1.0; y = t * np.sin(A) * 1.0; f = np.abs(y); s = np.sign(y); wd = .3; yy = s * np.where(f < .3, f * .95, .285 + (f - .3) * .2); zz = np.where(f < .3, .16 * (f / .3) ** 2, .16 + (f - .3) * .97); G.append(np.stack([x, yy + .008 * np.sin(x * 14), zz + .01 * np.sin(x * 9)], -1))
    o = grid_mesh('sh', np.array(G), m=vm('shell', .55, .35, .08, .15, .3, bump=[(18, .25)])); paint(o, lambda P: cmix('#f7c558', '#d98d24', .4 + .5 * fbm(P, 4, 2) + .3 * (fbm(P, 11, 3) > .7))); solid(o, .035); out = [o]; rn = random.Random(4); m = [mat('tl1', '#7cc843', .4, .4, '#b5e67a', .06, .3), mat('tl2', '#a5dc62', .4, .4, '#d2f2a0', .06, .3)]
    out.append(put(orb('mm', .5, lambda N: .06 * fbm(N, 6, 1), lambda N: cmix('#8a4a26', '#5e2f14', .5 + .5 * fbm(N, 5, 2)), vm('tcm', .5, .3, .08, .4, .2), sc=(1.65, .42, .5)), (0, 0, .34)))
    for i in range(46): x = rn.uniform(-.8, .8); out.append(put(ruffle(.34, .12, i, M_let(), '#c9ef86', '#79c040', cup=.4, n=8, k=8, ruf=.05), (x, rn.uniform(-.13, .13), .34 + .52 * math.sqrt(max(0, 1 - x * x)) * rn.uniform(.6, 1)), (rn.uniform(-.6, .6), rn.uniform(-1.4, -.4), rn.random() * 6)))
    for i in range(12): x = rn.uniform(-.75, .75); out.append(put(rbox('t', .15, .15, .13, .035, mat('tdice', '#e8321e', .25, .5, '#ff7a50', .1, .9, .06), 3), (x, rn.uniform(-.13, .13), .46 + .56 * math.sqrt(max(0, 1 - x * x))), (rn.random(), rn.random(), rn.random())))
    cm = M_cheese(); [out.append(put(tube('c', [(-.13, 0, 0), (0, .03, .02), (.13, 0, 0)], .025, cm, 8, 3), (x := rn.uniform(-.75, .75), rn.uniform(-.15, .15), .52 + .6 * math.sqrt(max(0, 1 - x * x))), (rn.random(), rn.random(), rn.random() * 6))) for _ in range(30)]; return out
@pic('taco')
def _(): studio(1.9); z = plate(1.95, rim='#ffb84a'); [mini(taco(), (x, y, z), (r, 0, q), 1.15) for x, y, r, q in ((.3, .68, -.06, .42), (-.3, -.55, -.12, .42))]; shoot('taco', **D())
@pic('burger')
def _():
    studio(1.75); z = plate(1.95, rim='#ff8a6a'); burger(z); f = mat('fry', '#ffcf58', .4, .5, '#ffe596', .1, .4, .2, mottle=[('#eaa63a', 3, .5)]); rn = random.Random(3); [put(rbox('f', .15, .15, rn.uniform(.8, 1.15), .03, f, 3), (1.32 + rn.uniform(-.25, .25), -.55 + rn.uniform(-.5, .5), z + .1 + rn.random() * .22), (pi / 2 + rn.uniform(-.2, .2), rn.uniform(-.2, .2), rn.uniform(-.7, .9))) for _ in range(15)]; shoot('burger', **D(560))
def lettuce_ring(R=1.0, z=0., m=None, seed=1):
    a = np.linspace(0, TAU, 300, endpoint=False); G = []; C = []
    for t in np.linspace(0, 1, 22): e = t ** 2; w = np.sin(a * 11 + seed) * .11 + np.sin(a * 19 + 2) * .045; r = R * (.2 + 1.0 * t) + e * .05 * np.sin(a * 7); G.append(np.stack([r * np.cos(a), r * np.sin(a), z + .05 + e * w - .1 * e], -1)); C.append(cmix('#cdf090', '#62b234', np.clip(.15 + .75 * t + .15 * np.sin(a * 23), 0, 1)))
    o = grid_mesh('lr', np.array(G), m=m or M_let(), col=np.array(C)); solid(o, .03); return o
def cheese_drape(z=0., R=1.11, w=1.0, m=None):
    n = 60; u = np.linspace(-w, w, n); X, Y = np.meshgrid(u, u, indexing='ij'); d = np.hypot(X, Y); k = np.clip(d - R, 0, 1); Z = z + .035 - k * 1.15; X2 = X * (1 - .12 * k / np.maximum(d, .1)); Y2 = Y * (1 - .12 * k / np.maximum(d, .1)); P = np.stack([X2, Y2, Z], -1).reshape(-1, 3); i, j = np.meshgrid(np.arange(n - 1), np.arange(n - 1), indexing='ij'); i = i.ravel(); j = j.ravel(); o = meshnp('cd', P, np.stack([i * n + j, (i + 1) * n + j, (i + 1) * n + j + 1, i * n + j + 1], 1), m or mat('chs2', '#ffb526', .28, .5, '#ffd45a', .14, .6, .1)); solid(o, .055); return o
def burger(z=0.):
    bun_bottom(z); z += .34; lettuce_ring(1.0, z); z += .07; g = patty(1); g[0].location = (0, 0, z); g[0].scale = (1.02, 1.02, .95); z += .37; cheese_drape(z); z += .06
    for i in range(3): a = i * TAU / 3 + .5; mini(tomato_slice(1, .24, seed=i), (.44 * math.cos(a), .44 * math.sin(a), z), (0, 0, i), .56)
    z += .14; m = vm('oslice', .2, .6, .14, .8, .07); [put(grid_mesh('on', np.array([np.stack([(r + .035 * math.cos(q)) * np.cos(t), (r + .035 * math.cos(q)) * np.sin(t), .035 * math.sin(q) + 0 * t], -1) for q in np.linspace(0, TAU, 8, endpoint=False)]), True, True, m, col=np.tile(hexl('#eccbe6'), (8, 120, 1))), (.12 * math.cos(i * 2), .12 * math.sin(i * 2), z + .03 * i)) for i, r in enumerate((.85, .66, .74)) for t in [np.linspace(0, TAU, 120, endpoint=False)]]; z += .09; bun_top(z); return z + .9
@pic('salad')
def _():
    studio(1.9); shine_bowl(1.85, 1.1, '#ffffff'); m = M_let(); put(orb('fill', 1, lambda N: .08 * fbm(N, 4, 2), lambda N: cmix('#5fa832', '#a9dd5e', .5 + .5 * fbm(N, 5, 1)), m, sc=(1.5, 1.5, .55)), (0, 0, .75)); rn = random.Random(3)
    for i in range(30): a = i * 2.4; r = 1.45 * math.sqrt((i + .5) / 30); put(ruffle(rn.uniform(.8, 1.15), .42, i, m, *(('#d2f08e', '#8ccc4a'), ('#a9dd5e', '#68b236'), ('#8bcd4a', '#4b9a2a'))[i % 3], cup=.35, n=18, k=20, ruf=.09), (r * .8 * math.cos(a), r * .8 * math.sin(a), .72 + .5 * (1 - (r / 1.5) ** 2)), (rn.uniform(-.3, .3), rn.uniform(-.9, -.2), a + rn.uniform(-.6, .6)))
    [mini(tomato_slice(1, .3, seed=i), p, r, .33) for i, (p, r) in enumerate((((-.75, -.62, 1.36), (.7, -.3, 0)), ((.62, -.85, 1.3), (.8, .2, 0)), ((.15, .1, 1.62), (.35, .3, 1)), ((-1.0, .3, 1.36), (.2, -.5, 2))))]; [mini(cuke_slice(1, .2, i), p, r, .33) for i, (p, r) in enumerate((((-.2, -.95, 1.34), (.85, 0, 0)), ((.95, -.2, 1.4), (.4, .5, 1)), ((-.45, .05, 1.6), (.4, -.3, 2)), ((.6, .55, 1.5), (0, .3, 0)), ((-.62, .75, 1.42), (-.2, -.2, 0))))]
    cr = vm('crou', .7, .3, .08, .1, .3, bump=[(22, .5)]); [put(paint(rbox('cr', .28, .26, .24, .04, cr, 3), lambda P: cmix('#fbdc9c', '#c07a2c', .45 + .5 * fbm(P + i, 4, i))), p, (i, .4 * i, i)) for i, p in enumerate(((.25, -.6, 1.55), (-.15, -.35, 1.68), (.75, .15, 1.62), (-.7, -.2, 1.62), (.1, .6, 1.62), (-1.05, -.35, 1.4)))]; sm = mat('crr', '#ff8a1e', .32, .5, '#ffa040', .12, .6); [put(tube('cs', [(-.25, 0, 0), (0, .05, .05), (.25, 0, 0)], .035, sm, 8, 4), (rn.uniform(-.9, .9), rn.uniform(-.9, .6), 1.62), (rn.random(), rn.random(), rn.random() * 6)) for _ in range(12)]; shoot('salad', **D(600))
def soup_bowl(col, liq, R=1.6, H=1.05, lv=.8, rim=None): shine_bowl(R, H, col); r = R * .925; o = slab('sp', lambda t: r + 0 * t, .06, .02, lambda x, y, s, th: .012 * np.sin(x * 4) * np.sin(y * 5), None, liq, z0=H * lv - .06); return H * lv
def spoon(L=2.2, m=None):
    m = m or steel(); b = Field((-.45, -.34, -.16), (.5, .34, .16), .02); d = b.ell((0, 0, .02), (.4, .27, .13)); b.d = np.maximum(d, -b.ell((0, 0, .1), (.37, .24, .15))).astype(np.float32); o = b.mesh('sb', m, smooth=3); h = tube('sh', [(.36, 0, .02), (.7, 0, .06), (L * .75, 0, .05), (L, 0, .02)], [.06, .05, .065, .09], m, flat=.5); return [o, h]
@pic('soup')
def _():
    studio(1.75); z = soup_bowl('#8fd6b4', M_liq('tsoup', '#ea5a22', '#ff8e3e', .1)); c = mat('crm2', '#fff6e4', .3, .5, '#fff', .1, .4); P = [(.62 * (1 - t * .85) * math.cos(t * 11), .62 * (1 - t * .85) * math.sin(t * 11) - .1, z + .012) for t in np.linspace(0, 1, 26)]; tube('cs', P, [.03 + .05 * math.sin(i * .8) ** 2 for i in range(26)], c, flat=.35); basil((.1, -.1, z + .05), .4, .5); cr = vm('crou', .7, .3, .08, .1, .3, bump=[(22, .5)]); [put(paint(rbox('cr', .26, .25, .22, .04, cr, 3), lambda P: cmix('#fbdc9c', '#c07a2c', .5 + .5 * fbm(P + i, 4, i))), p, (.3 * i, .2, i)) for i, p in enumerate(((-.7, .5, z + .07), (-.95, .2, z + .07), (-.6, .15, z + .07), (.8, .55, z + .07), (.95, .2, z + .06)))]; chives(16, 1.1, z + .02, 5); shoot('soup', **D(560))
@pic('soupbowl')
def _(): studio(1.75); shine_bowl(1.6, 1.05, '#8fd6b4'); shoot('soupbowl', view='front', px=360)
@pic('porridge')
def _():
    studio(1.75); z = soup_bowl('#8fc7ea', mat('porr', '#f3dfb8', .5, .5, '#fff0d0', .14, .3, .2, mottle=[('#dcbd85', 9, .5), ('#fff3d8', 3, .5)], bump=[(9, .9, 4)])); [mini(sberry_slice(.18), p, r, .32) for p, r in (((-.55, .35, z), (.1, 0, .3)), ((-.8, -.05, z), (.1, 0, 1.2)), ((-.45, -.1, z + .05), (.2, .1, 2.2)))]; [put(blueberry(.17), p, (.5, i, 0)) for i, p in enumerate(((.45, .5, z + .1), (.75, .3, z + .1), (.5, .15, z + .12), (.85, -.02, z + .1)))]; 
    [mini(slab('bs', lambda t: 1 + .03 * np.cos(3 * t), .26, .07, None, lambda x, y, s, th, q: cmix('#fff3bf', '#f6dc92', sstep(.35, 1, s)), vm('bslice', .42, .6, .14, .3, .15), nr=30), p, r, .3) for p, r in (((-.2, -.75, z), (.1, 0, 0)), ((.2, -.82, z + .02), (.1, 0, 0)), ((0, -.5, z + .06), (.2, 0, 0)))]; tube('hn', [(.9 * math.sin(t * 6) * (1 - t * .3), .7 - t * 1.5, z + .06 + .05 * math.sin(t * 9)) for t in np.linspace(0, 1, 18)], .05, M_syrup(), flat=.6); shoot('porridge', **D(560))
def rice_mound(R, H, z, col, m2=(), n=900, seed=1, size=.052):
    m = mat('rc' + col, col, .45, .5, col, .08, .3); b = orb('bs', 1, lambda N: .02 * fbm(N, 6, 1), None, m, sc=(R * .97, R * .97, H * .96)); b.location = (0, 0, z); g = [ball(f'g{i}', size, m, 10, 8, (2.2, .85, .85)) for i in range(2)]; rn = random.Random(seed)
    def at(d, a, o, k=0): zz = z + H * math.sqrt(max(0, 1 - (d / R) ** 2)) + k; o.location = (d * math.cos(a), d * math.sin(a), zz); o.rotation_euler = (rn.uniform(-.5, .5) + .7 * d / R * math.sin(a), rn.uniform(-.5, .5) - .7 * d / R * math.cos(a), rn.random() * 6); return o
    for i in range(n): d = R * .99 * math.sqrt((i + .5) / n); at(d, i * 2.39996, link(rn.choice(g).copy()))
    for p, k in m2:
        for i in range(k): d = R * .92 * math.sqrt(rn.random()); at(d, rn.random() * TAU, link(p.copy()), .03)
        p.hide_render = True
    for p in g: p.hide_render = True
    return z + H
def pea(): return ball('pea', .1, mat('pea', '#5fb53a', .3, .5, '#9be06a', .1, .7), 20, 14)
def dice(c, s=.16, k='dc'): return rbox(k, s, s, s, s * .22, mat(k + c, c, .3, .5, c, .1, .6), 3)
@pic('friedrice')
def _():
    studio(1.75); shine_bowl(1.6, 1.0, '#ff9dbb'); e = orb('eg', .16, lambda N: .05 * fbm(N, 3, 1), None, mat('egb', '#ffd24a', .4, .5, '#ffe99a', .1, .3), 20, 30, (1.2, .9, .5)); rice_mound(1.42, .62, .8, '#f4d79a', ((pea(), 34), (dice('#ff8a1e', .15), 34), (e, 26), (dice('#e0321f', .13), 18)), 1100); chives(30, 1.0, 0, 4, lambda d: .8 + .62 * math.sqrt(max(0, 1 - (d / 1.42) ** 2)) + .05); shoot('friedrice', **D(560))
@pic('jollof')
def _():
    studio(1.95); z = plate(1.95, rim='#ffb84a'); rice_mound(1.12, .62, z, '#ee6a2a', ((pea(), 14), (dice('#ff8a1e', .13), 14), (dice('#c92a18', .13), 12)), 900); [o.__setattr__('location', o.location + Vector((-.42, .12, 0))) for o in meshes() if o.name[:2] in ('bs', 'g0', 'g1') or o.name.startswith(('pea', 'dc'))]; mini(drumstick(), (.78, -.55, z + .42), (0, -.12, -.5), .54)
    pl = lambda i: slab('pl', lambda t: .34 * (1 + .25 * np.abs(np.cos(t))), .12, .05, None, lambda x, y, s, th, q: cmix('#ffcf4a', '#c97a1e', np.clip(.3 + .5 * fbm(np.stack([x, y, 0 * x], -1).reshape(-1, 3), 6, i).reshape(x.shape) + .4 * sstep(.7, 1, s), 0, 1)), vm('plt', .35, .5, .1, .5), nr=30, na=90); [put(pl(i), p, r) for i, (p, r) in enumerate((((1.22, .55, z), (.0, 0, .4)), ((.95, .82, z + .08), (.1, .1, 1.2)), ((1.35, .22, z + .1), (.15, -.1, .2))))]; basil((-.5, .02, z + .66), .42, .6); shoot('jollof', **D())
@pic('fruitsalad')
def _():
    studio(1.8); shine_bowl(1.7, 1.05, '#c9a4f0'); rn = random.Random(5); m = mat('mel', '#ff6a5e', .3, .5, '#ff9a8a', .12, .7); kids = []
    for i in range(34):
        a = i * 2.4; d = 1.3 * math.sqrt((i + .5) / 34); p = (d * math.cos(a), d * math.sin(a), .82 + .5 * (1 - (d / 1.35) ** 2) + rn.uniform(-.05, .05)); r = (rn.uniform(-.6, .3), rn.uniform(-.5, .5), rn.random() * 6); k = i % 6
        if k == 0: mini(strawberry(i % 2 == 0), p, (rn.uniform(-1.1, -.4), r[1], r[2] * .3), .3)
        elif k == 1: put(blueberry(.19), p, r)
        elif k == 2: col, top = citrus_face('#ff8a14', '#ff9d2a', '#ffc063', 11); put(slab('os', lambda t: 1 + 0 * t, .2, .05, top, col, vm('citf', .24, .6, .14, .8, .07), nr=60), p, r, .32)
        elif k == 3: put(slab('bs', lambda t: 1 + .03 * np.cos(3 * t), .3, .08, None, lambda x, y, s, th, q: cmix('#fff3bf', '#f6dc92', sstep(.35, 1, s)), vm('bslice', .42, .6, .14, .3, .15), nr=30), p, r, .28)
        elif k == 4: put(rbox('mel', .4, .36, .34, .07, m, 4), p, r)
        else: put(orb('gr', .2, None, None, mat('grape', '#9bcc4a', .2, .6, '#d0f08a', .2, .8, .05), 24, 34, (1, 1, 1.2)), p, r)
    g = mat('mint', '#4fb05a', .4, .35, '#8fe09a', .06, .4, mottle=[('#7fd080', 3, .6)], bump=[(9, .5)]); [put(leaf('mi', .4, .15, g, .2, .1), (0, -.1, 1.5), (0, -.6, i * 1.3)) for i in range(5)]; shoot('fruitsalad', **D(560))
