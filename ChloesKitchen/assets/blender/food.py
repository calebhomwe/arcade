"""Ingredients: whole, peeled, cut."""
from kit import *
import kit
pic = kit.pic
W = lambda px=640, **k: dict(view='work', px=px, **k)
PK = lambda px=340, **k: dict(view='pick', px=px, **k)

# ------------------------------------------------------------------ leaves and stems
def M_leaf(): return mat('leaf', '#4f9f2f', .42, .35, '#7fc040', .06, .3, mottle=[('#8ccf4d', 3, .8), ('#2f7a22', 9, .5)], bump=[(26, .25)])
def M_stem(): return mat('stem', '#6fae3c', .5, .3, '#9fd060', .05, .1, mottle=[('#4d8a2a', 6, .5)])
def leaf(name, L, W_, m, bend=.25, curl=.15, n=9, thick=.014, vein=.35):
    V = []; F = []
    for i in range(n + 1):
        t = i / n; w = W_ * math.sin(pi * min(1, t * 1.02) ** .8) * (1 - t * .15); x = L * t; z = bend * L * math.sin(t * pi * .8) - curl * L * t * t
        for j in range(5): s = (j - 2) / 2; V.append((x, s * w, z + abs(s) * w * vein))
    F = [(i * 5 + j, i * 5 + j + 5, i * 5 + j + 6, i * 5 + j + 1) for i in range(n) for j in range(4)]
    o = mesh(name, V, F, m); solid(o, thick * L); sub(o, 1); return o
def calyx(n, L, W_, z, m, bend=.16, curl=.42, a0=.2, tilt=0): 
    out = []
    for i in range(n): out.append(put(leaf('sep', L * (1 + .18 * math.sin(i * 2.1)), W_, m, bend, curl), (0, 0, z), (0, tilt, i / n * TAU + a0)))
    return out
def group(objs, name='g'):
    e = link(bpy.data.objects.new(name, None))
    seen = set()
    for o in objs:
        while o.parent is not None and o.parent is not e: o = o.parent          # keep things that are already grouped together
        if o is not e and o.name not in seen: seen.add(o.name); o.parent = e
    return e

# ------------------------------------------------------------------ tomato
def tomato(r=1.):
    m = mat('tom', '#de2416', .32, .5, '#ff5a35', .16, .9, .1, mottle=[('#ff5426', 1.6, .5), ('#c01410', 5, .3)])
    def wob(a, rr, z): return 1 + .035 * math.sin(a * 5 + .4) * max(0, z / r + .2) + .012 * math.sin(a * 3)
    p = [(0, -.78), (.3, -.79), (.62, -.68), (.88, -.42), (1.0, -.05), (.95, .32), (.74, .62), (.45, .755), (.22, .74), (.07, .66), (0, .62)]
    o = [lathe('tomato', [(max(0, a) * r, b * r) for a, b in spline(p, 6)], m, 80, wob=wob)]; g = M_leaf()
    o += calyx(6, .68 * r, .12 * r, .69 * r, g, .2, .36); o.append(tube('stem', [(0, 0, .66 * r), (.02 * r, 0, .82 * r), (.1 * r, .03 * r, .97 * r)], [.06 * r, .05 * r, .06 * r], M_stem())); return o
@pic('tomato')
def _(): studio(1.05); tomato(); shoot('tomato', **PK())
@pic('tomato.whole')
def _(): studio(1.05); tomato(); shoot('tomato.whole', **W(560))
def tom_face(k=5):
    def cells(x, y, s, th):
        a = (th * k / TAU) % 1; w = sstep(.1, .24, a) * sstep(.1, .24, 1 - a); return w * sstep(.26, .4, s) * (1 - sstep(.74, .84, s))
    def col(x, y, s, th, z):
        P = np.stack([x, y, 0 * x], -1).reshape(-1, 3); n = fbm(P, 5, 2).reshape(x.shape); c = cmix('#f4553a', '#ff8262', .5 + .4 * n); g = cells(x, y, s, th)
        c = c * (1 - g[..., None]) + cmix('#e8451c', '#f59a3a', .45 + .5 * fbm(P, 7, 5).reshape(x.shape)) * g[..., None]; k2 = sstep(.12, .0, np.abs(s - .1))[..., None]; c = c * (1 - .5 * k2) + hexl('#ffc9a4') * .5 * k2
        e = np.maximum(sstep(.93, .985, s), (z > 0) * 1.)[..., None]; return c * (1 - e) + hexl('#d81f14') * e
    return cells, col
def tomato_slice(r=1., h=.24, k=5, seed=3):
    cells, col = tom_face(k); o = [slab('ts', lambda t: r * (1 + .02 * np.sin(5 * t) + .012 * np.sin(3 * t + 1)), h, .06, lambda x, y, s, th: -.05 * cells(x, y, s, th) + .008 * np.sin(x * 21) * np.sin(y * 19), col, vm('tslice', .26, .5, .1, .8, .08), nr=90)]
    sd = mat('tseed', '#f7dc9a', .3, .5, '#ffe9b0', .03, .6); rn = random.Random(seed); p = ball('seed', .042 * r, sd, 14, 10, (1.55, 1, .55))
    for i in range(k):
        for j in range(5): a = (i + rn.uniform(.3, .7)) / k * TAU; d = rn.uniform(.42, .7) * r; o.append(copy(p, (d * math.cos(a), d * math.sin(a), h - .012), (0, 0, a + rn.uniform(-.5, .5))))
    p.hide_render = True; return o
@pic('tomato.slice')
def _(): studio(1.); tomato_slice(); shoot('tomato.slice', **W(400))

# ------------------------------------------------------------------ cucumber
def cuke(L=4.7, r=.74):
    def disp(t, h): return .018 * np.sin(h * 9 + .8 * np.sin(t * 9)) + .03 * np.maximum(0, np.sin(t * 61 + 3 * np.sin(h * 5)) * np.sin(h * 7 + 1.7) - .72)
    def col(t, h, P):
        s = .5 + .5 * np.sin(h * 9 + .8 * np.sin(t * 9) + .6); k = np.clip(s * .6 + .28 * fbm(P.reshape(-1, 3), 2.2, 4).reshape(t.shape), 0, 1); c = cmix('#1f5a22', '#5fa63a', k); e = sstep(.1, .0, t)[..., None] + sstep(.93, 1, t)[..., None]; return c * (1 - e) + hexl('#8fc256') * e
    return [gourd('cuke', L, lambda t: r * (1 - np.abs(2 * t - 1) ** 7 * .28) * np.minimum(1, np.sqrt(np.maximum(0, 1 - np.abs(2 * t - 1) ** 9))), lambda t: (.12 * np.sin(t * pi), 0 * t), disp, col, vm('cuke', .34, .15, .06, .6, .12, bump=[(24, .2)]))]
@pic('cuke')
def _(): studio(1.9); o = cuke(4.2, .66); put(o[0], (0, 0, 0), (0, 0, .42)); shoot('cuke', **PK(380))
@pic('cuke.whole')
def _(): studio(2.3, key=1.05); cuke(); shoot('cuke.whole', **W(900))
def cuke_slice(r=1., h=.2, seed=2):
    def col(x, y, s, th, z):
        P = np.stack([x, y, 0 * x], -1).reshape(-1, 3); n = fbm(P, 6, 3).reshape(x.shape); c = cmix('#e4f3b8', '#c4e28a', sstep(.45, .9, s) + .12 * n); a = (th * 3 / TAU) % 1; w = sstep(.06, .2, a) * sstep(.06, .2, 1 - a) * sstep(.08, .2, s) * (1 - sstep(.5, .62, s)); c = c * (1 - .55 * w[..., None]) + hexl('#cfe79a') * .55 * w[..., None]
        k = sstep(.875, .92, s)[..., None]; c = c * (1 - k) + hexl('#7fb84a') * k; e = np.maximum(sstep(.95, .985, s), z > 0)[..., None]; return c * (1 - e) + cmix('#276428', '#4f9a35', .5 + .5 * np.sin(th * 9)) * e
    o = [slab('cs', lambda t: r * (1 + .01 * np.sin(9 * t)), h, .05, lambda x, y, s, th: -.02 * (s < .55), col, vm('cslice', .28, .5, .1, .7, .08), nr=90)]
    sd = mat('cseed', '#f3f7cf', .3, .5, '#ffffe0', .03, .6); rn = random.Random(seed); p = ball('seed', .05 * r, sd, 14, 10, (2.2, .9, .5))
    for i in range(3):
        for j in range(7): a = (i + rn.uniform(.2, .8)) / 3 * TAU; d = rn.uniform(.24, .56) * r; o.append(copy(p, (d * math.cos(a), d * math.sin(a), h - .012), (0, 0, a + rn.uniform(-.25, .25))))
    p.hide_render = True; return o
@pic('cuke.slice')
def _(): studio(1.); cuke_slice(); shoot('cuke.slice', **W(380))

# ------------------------------------------------------------------ carrot
def carrot(peeled=False, L=4.7, r=.84, green=True):
    prof = lambda t: r * np.clip((1.06 - .72 * t ** .9), 0, 2) * np.sqrt(np.clip(1 - np.abs(2 * t - 1) ** 14, 0, 1)) * (1 - .22 * sstep(.12, 0, t))
    rings = [(.13, .1), (.21, .05), (.3, .11), (.37, .04), (.46, .09), (.55, .05), (.63, .1), (.72, .06), (.8, .08), (.88, .05)]
    def disp(t, h):
        if peeled: return .012 * np.cos(h * 13)
        d = 0
        for i, (c, w) in enumerate(rings): d = d - .035 * np.exp(-((t - c) / .006) ** 2) * sstep(.1, .8, .5 + .5 * np.sin(h + i * 2.1) + w)
        return d + .012 * np.sin(t * 40 + 2 * np.sin(h * 2))
    def col(t, h, P):
        n = fbm(P.reshape(-1, 3), 3, 6).reshape(t.shape)
        if peeled: return cmix('#ff8a1c', '#ffa63e', .5 + .4 * np.sin(h * 13) + .2 * n)
        c = cmix('#f0720e', '#ff9430', .5 + .4 * n); g = np.zeros(t.shape)
        for i, (q, w) in enumerate(rings): g = np.maximum(g, np.exp(-((t - q) / .007) ** 2) * sstep(.1, .8, .5 + .5 * np.sin(h + i * 2.1) + w))
        c = c * (1 - .55 * g[..., None]) + hexl('#a94a08') * .55 * g[..., None]; k = sstep(.1, .02, t)[..., None]; return c * (1 - .5 * k) + hexl('#8f8a2c') * .5 * k
    o = [gourd('carrot', L, prof, lambda t: (.14 * np.sin(t * 3), 0 * t), disp, col, vm('carrotP' if peeled else 'carrot', .3 if peeled else .42, .4, .1, .7 if peeled else .35, .12, bump=None if peeled else [(30, .12)]))]
    if green:
        g = M_stem(); f = M_leaf(); rn = random.Random(4)
        for i in range(7):
            a = (i - 3) * .2; l = rn.uniform(.9, 1.35); b = (-L / 2 + .1, (i - 3) * .07, .05); q = (-L / 2 - l * math.cos(a), l * math.sin(a), .16 + rn.random() * .3); o.append(tube('gs', [b, ((b[0] + q[0]) / 2, (b[1] + q[1]) / 2, .3), q], [.06, .05, .03], g))
            for j in range(4):
                u = .45 + j * .18; X = b[0] + (q[0] - b[0]) * u; Y = b[1] + (q[1] - b[1]) * u
                for s in (-1, 1): o.append(put(leaf('gl', .34, .1, f, .2, .1, 5), (X, Y, .28), (0, -.2, pi - a + s * .7)))
    return o
@pic('carrot')
def _(): studio(2.1); g = group(carrot()); g.rotation_euler = (0, 0, .5); shoot('carrot', **PK(400))
@pic('carrot.whole')
def _():
    studio(2.6, key=1.05); a = carrot(); f = shoot('carrot.whole', **W(920)); clear(); carrot(True); shoot('carrot.peeled', frame=f, **W(920))
def round_slice(name, r, h, core, ring, skin, m, k=0, fr=.42):
    def col(x, y, s, th, z):
        P = np.stack([x, y, 0 * x], -1).reshape(-1, 3); n = fbm(P, 6, 3).reshape(x.shape); q = s + .03 * np.sin(th * 11) + .02 * np.sin(th * 23); c = cmix(core, ring, sstep(fr - .05, fr + .03, q)); g = np.exp(-((q - fr) / .03) ** 2)[..., None]; c = c * (1 - .35 * g) + hexl(skin) * .35 * g + .02 * n[..., None]; e = np.maximum(sstep(.94, .985, s), z > 0)[..., None]; return c * (1 - e) + hexl(skin) * e
    return [slab(name, lambda t: r * (1 + .018 * np.sin(3 * t) + .01 * np.sin(7 * t)), h, .05, lambda x, y, s, th: .006 * np.sin(th * 24) * s, col, m, nr=70)]
@pic('carrot.slice')
def _(): studio(1.); round_slice('cr', 1, .24, '#ffb14a', '#ff8a20', '#e86c0c', vm('crs', .32, .45, .12, .55, .1)); shoot('carrot.slice', **W(340))
def shred_heap(name, col, col2, n=230, R=1.15, H=.62, w=.05, L=.62, seed=1, curl=.12):
    rn = random.Random(seed); P = []
    for i in range(6): a = rn.uniform(-curl, curl) * 2; m = mat(f'{name}{i % 3}', mixh(col, col2, (i % 3) / 2), .36, .5, col, .08, .5, .15); P.append(tube(f'sh{i}', [(-L / 2, 0, 0), (-L / 6, a * .6, .02), (L / 6, a * .5, .03), (L / 2, -a * .4, 0)], [w * .7, w, w, w * .6], m, 8, 5, flat=.6))
    return heap(P, n, R, H, seed, (.75, 1.25), .86)
@pic('carrot.grated')
def _(): studio(1.1); shred_heap('cg', '#ff7d14', '#ffa53c'); shoot('carrot.grated', **W(480))
def chunks(name, m, n=30, s=.36, R=1.05, H=.55, seed=2, r=.05, top=None):
    rn = random.Random(seed); P = [rbox(f'ck{i}', s * rn.uniform(.85, 1.15), s * rn.uniform(.85, 1.15), s * rn.uniform(.8, 1.1), r, m, 3) for i in range(4)]; return heap(P, n, R, H, seed, (.85, 1.15), .72, s * .42)
@pic('carrot.bits')
def _(): studio(1.1); chunks('cb', mat('cbit', '#ff8a1e', .32, .5, '#ffa040', .12, .6, .1, mottle=[('#ffa844', 3, .6)])); shoot('carrot.bits', **W(480))

# ------------------------------------------------------------------ potato
def potato(peeled=False, seed=1, sc=(1.5, 1.08, .98)):
    rn = random.Random(seed); eyes = [Vector((rn.uniform(-1, 1), rn.uniform(-1, 1), rn.uniform(-.2, 1))).normalized() for _ in range(9)]
    def disp(N):
        d = .06 * fbm(N, 1.1, seed) + (.0 if peeled else .012 * fbm(N, 7, 3))
        for i, e in enumerate(eyes): q = np.sum((N - np.array(e)) ** 2, 1); d = d - (.02 if peeled else .05) * np.exp(-q / .006) + (0 if peeled else .018 * np.exp(-(np.sqrt(q) - .13) ** 2 / .002))
        if peeled: d = d + .012 * np.round(np.sin(np.arctan2(N[:, 2], N[:, 1]) * 6) * 1.4) / 1.4
        return d
    def col(N):
        if peeled: return cmix('#ffeaa0', '#ffdf84', .5 + .4 * fbm(N, 2, 3))
        c = cmix('#c98f4a', '#e3b470', .5 + .45 * fbm(N, 2.2, 5)); f = sstep(.55, .8, fbm(N, 13, 8))[:, None]; c = c * (1 - .5 * f) + hexl('#7d5226') * .5 * f
        for e in eyes: q = np.exp(-np.sum((N - np.array(e)) ** 2, 1) / .004)[:, None]; c = c * (1 - .6 * q) + hexl('#6f451c') * .6 * q
        return c
    return [orb('potato', 1, disp, col, vm('potP' if peeled else 'pot', .3 if peeled else .62, .45, .12, .6 if peeled else .06, .15, bump=None if peeled else [(34, .25)]), sc=sc)]
@pic('potato')
def _(): studio(1.5); put(potato()[0], rot=(0, 0, .3)); put(potato(seed=5, sc=(1.2, .95, .85))[0], (1.5, .95, -.1), (0, 0, -.6)); shoot('potato', **PK(380))
@pic('potato.whole')
def _(): studio(1.5); potato(); f = shoot('potato.whole', **W(640)); clear(); potato(True); shoot('potato.peeled', frame=f, **W(640))
@pic('potato.bits')
def _(): studio(1.1); chunks('pb', mat('pbit', '#ffe493', .34, .55, '#ffe9a8', .14, .5, .12, mottle=[('#fff0bd', 3, .5)]), 24, .42); shoot('potato.bits', **W(480))

# ------------------------------------------------------------------ onion
def onion(peeled=False):
    def disp(N): a = np.arctan2(N[:, 1], N[:, 0]); return .0035 * np.sin(a * 17 + 2 * np.sin(N[:, 2] * 3)) * (1 - N[:, 2] ** 2) + .02 * np.cos(a * 3 + 1) * (1 - N[:, 2] ** 2) + .4 * np.exp(-(np.arccos(np.clip(N[:, 2], -1, 1)) / .27) ** 1.5) - .05 * np.maximum(0, -N[:, 2] - .8)
    def col(N):
        a = np.arctan2(N[:, 1], N[:, 0]); l = .5 + .32 * np.sin(a * 23 + 3 * np.sin(N[:, 2] * 2.2)) + .18 * np.sin(a * 61 + 5 * np.sin(N[:, 2] * 1.7))
        if peeled: return cmix('#fffaf0', '#e9f0cf', l * .55 + .2 * np.maximum(0, N[:, 2]))
        c = cmix('#c9782a', '#eeb05c', l * .7 + .25 * fbm(N, 2, 3)); k = sstep(.8, .97, N[:, 2])[:, None]; return c * (1 - k) + hexl('#d8b071') * k
    o = [orb('onion', 1, disp, col, vm('oniP' if peeled else 'oni', .22 if peeled else .3, .55, .16, .8, .08), n=120, na=200, sc=(1, 1, .92))]
    if not peeled: r = mat('root', '#c9a878', .7); o += [tube('rt', [(0, 0, -.86), (.1 * math.cos(i), .1 * math.sin(i), -.97), (.17 * math.cos(i), .17 * math.sin(i), -1.02)], .015, r, 6, 4) for i in range(9)]
    return o
def lie(o, a=pi / 2, z=0): g = group(o); g.rotation_euler = (0, -a, z); return g
@pic('onion')
def _(): studio(1.1); onion(); shoot('onion', **PK())
@pic('onion.whole')
def _(): studio(1.1); lie(onion()); f = shoot('onion.whole', **W(580)); clear(); lie(onion(True)); shoot('onion.peeled', frame=f, **W(580))
def onion_face(x, y, s, th, z):
    q = s + .012 * np.sin(th * 5 + s * 9); w = .5 + .5 * np.cos(q * TAU * 6.5); c = cmix('#fdfdf0', '#dfe8bd', .75 * (1 - s) + .15); L = (w > .9) * 1.; L = sstep(.72, .98, w); c = c * (1 - .5 * L[..., None]) + hexl('#c4cf98') * .5 * L[..., None]; e = np.maximum(sstep(.955, .985, s), z > 0)[..., None]; return c * (1 - e) + hexl('#efe7cf') * e
@pic('onion.slice')
def _(): studio(1.); slab('os', lambda t: 1 + .012 * np.sin(3 * t), .2, .04, lambda x, y, s, th: .022 * np.abs(np.sin(s * pi * 6.5)), onion_face, vm('oslice', .2, .6, .14, .8, .07), nr=130); shoot('onion.slice', **W(380))
@pic('onion.half')
def _():
    studio(1.05); m = vm('ohalf', .2, .6, .14, .7, .08)
    slab('oh', lambda t: 1 + .012 * np.sin(3 * t), .8, .3, lambda x, y, s, th: .02 * np.abs(np.sin(s * pi * 6.5)) * (s < .92), lambda x, y, s, th, z: np.where((z > 0)[..., None], cmix('#c9782a', '#eeb05c', .5 + .5 * np.sin(th * 34)), onion_face(x, y, s, th, 0 * z)), m, nr=130); shoot('onion.half', **W(480))
@pic('onion.bits')
def _(): studio(1.1); m = mat('obit', '#ffffff', .24, .6, '#f4f6d8', .1, .7, .1, mottle=[('#e6efc6', 3, .6)]); P = [rbox(f'o{i}', .3, .26, .1, .035, m, 3) for i in range(3)]; heap(P, 70, 1.05, .5, 3, (.8, 1.25), .8, .05); shoot('onion.bits', **W(480))

# ------------------------------------------------------------------ sweet pepper
def pepper(col='#dc2a1c', col2='#ff6a3c'):
    def wob(a, r, z): return 1 + .085 * math.cos(a * 4 + .3) * (.55 + .45 * abs(z)) + .02 * math.sin(a * 2)
    p = [(0, -1.0), (.2, -.98), (.45, -1.08), (.7, -.98), (.84, -.6), (.93, -.05), (1., .42), (.93, .78), (.66, .95), (.38, .86), (.16, .74), (0, .7)]
    o = [lathe('pep', spline(p, 7), mat('pep' + col, col, .26, .4, col2, .12, 1., .06, mottle=[(col2, 1.3, .4)]), 96, wob=wob)]; g = M_stem()
    o.append(lathe('cap', spline([(0, .8), (.2, .83), (.36, .86), (.3, .92), (.14, .96), (0, .97)], 5), g, 40, wob=lambda a, r, z: 1 + .2 * math.cos(a * 5) * (r > .15))); o.append(tube('st', [(0, 0, .85), (.02, 0, 1.12), (.12, .04, 1.36)], [.13, .1, .13], g)); return o
@pic('pepper')
def _(): studio(1.15); pepper(); shoot('pepper', **PK(330))
@pic('pepper.whole')
def _(): studio(1.2); g = lie(pepper(), pi / 2); shoot('pepper.whole', **W(640))
def ring_rho(t): return 1 + .13 * np.cos(4 * t + .3) + .02 * np.sin(2 * t)
def pepper_ring(c='#e2331f', c2='#ff8a5c', h=.3):
    a = np.linspace(0, TAU, 200, endpoint=False); rows = []; R = ring_rho(a); q = 13
    for i in range(q): f = TAU * i / q; k = 1 - .1 + .1 * np.cos(f); rows.append(np.stack([R * k * np.cos(a), R * k * np.sin(a), np.full(200, h / 2 + h / 2 * np.sin(f))], -1))
    P = np.array(rows); S = np.cos(np.arange(q) * TAU / q)[:, None] * np.ones(200); C = cmix(c2, c, sstep(-.2, .8, S)); return [grid_mesh('pr', P, True, True, vm('pring', .25, .45, .1, .9, .06), C)]
@pic('pepper.slice')
def _(): studio(1.05); pepper_ring(); m = mat('prib', '#ffb49a', .3, .6, '#ffc9b0', .1, .5); [tube('rib', [(0, 0, .14), (.4 * math.cos(q), .4 * math.sin(q), .16), (.8 * math.cos(q), .8 * math.sin(q), .15)], [.04, .06, .1], m) for q in (.7, 2.27, 3.84, 5.41)][:0]; shoot('pepper.slice', **W(380))
@pic('pepper.bits')
def _(): 
    studio(1.1); ms = [mat(f'pbt{i}', c, .24, .45, c2, .1, 1., .06) for i, (c, c2) in enumerate((('#dc2a1c', '#ff6a3c'), ('#ffb81c', '#ffd75a'), ('#3f9a2c', '#86cc4a')))]; P = [rbox(f'p{i}', .34, .3, .13, .05, m, 3) for i, m in enumerate(ms)]; heap(P, 60, 1.05, .5, 5, (.8, 1.2), .8, .06); shoot('pepper.bits', **W(480))

# ------------------------------------------------------------------ lettuce
def ruffle(L, Wd, seed, m, c1='#8fd04a', c2='#4f9f2a', cup=.5, n=34, k=44, ruf=.13):
    u = np.linspace(0, 1, n); v = np.linspace(-1, 1, k); U, V = np.meshgrid(u, v, indexing='ij'); w = Wd * np.maximum(.02, np.sin(np.clip(U * .985 + .015, 0, 1) ** .74 * pi)) ** .52; e = np.maximum(np.abs(V) ** 3, U ** 6); r = ruf * 1.25 * e * np.sin(V * 6.5 + U * 8 + seed) + ruf * .55 * e * np.sin(V * 12 - U * 7 + seed * 2)
    X = U * L; Y = V * w; Z = cup * L * (U ** 2) * .75 + .28 * Wd * V ** 2 + r - .03 * np.exp(-(V / .06) ** 2); rib = np.exp(-(V / (.1 * (1.15 - U))) ** 2) * (1 - U * .8); c = cmix(c2, c1, .3 + .5 * (1 - U) + .3 * np.sin(V * 9 + U * 8 + seed) * .5); c = c * (1 - rib[..., None]) + hexl('#eef7cf') * rib[..., None]; ed = sstep(.75, 1, np.maximum(np.abs(V), U))[..., None]; c = c * (1 - .4 * ed) + hexl(c2) * .4 * ed
    P = np.stack([X, Y, Z], -1); V0 = P.reshape(-1, 3); i, j = np.meshgrid(np.arange(n - 1), np.arange(k - 1), indexing='ij'); i = i.ravel(); j = j.ravel(); F = np.stack([i * k + j, (i + 1) * k + j, (i + 1) * k + j + 1, i * k + j + 1], 1); o = meshnp('lf', V0, F, m, c.reshape(-1, 3)); solid(o, .025); return o
def M_let(): return vm('let', .38, .4, .06, .35, .15, bump=[(9, .25)])
def lettuce():
    m = M_let(); o = [orb('heart', .62, lambda N: .06 * fbm(N, 4, 2), lambda N: cmix('#c9ec86', '#e6f7b4', .5 + .5 * fbm(N, 5, 1)), m)]; put(o[0], (0, 0, .5))
    for r, n, tilt, sc, c1, c2 in ((.1, 5, -1.12, .92, '#d2f08e', '#8ccc4a'), (.12, 6, -.84, 1.12, '#a9dd5e', '#68b236'), (.12, 7, -.5, 1.3, '#8bcd4a', '#4b9a2a'), (.1, 8, -.2, 1.42, '#79c040', '#3f8a24')):
        for i in range(n): a = i / n * TAU + r * 31 + tilt; l = ruffle(1.15 * sc, .62 * sc, i * 1.7 + r * 50, m, c1, c2, .45); put(l, (r * math.cos(a), r * math.sin(a), .1), (0, tilt, a)); o.append(l)
    return o
@pic('lettuce')
def _(): studio(1.7); lettuce(); shoot('lettuce', **PK(380))
@pic('lettuce.whole')
def _(): studio(1.7); lettuce(); shoot('lettuce.whole', **W(680))
@pic('lettuce.leaf')
def _(): studio(1.4); put(ruffle(2.4, 1.05, 3, M_let(), cup=.12, n=60, k=70), (-1.2, 0, .05)); shoot('lettuce.leaf', **W(520))
@pic('lettuce.bits')
def _():
    studio(1.15); m = M_let(); P = [ruffle(.95, .3, i * 2.3, m, *c, cup=.25, n=16, k=18, ruf=.07) for i, c in enumerate((('#d2f08e', '#8ccc4a'), ('#a9dd5e', '#68b236'), ('#8bcd4a', '#4b9a2a'), ('#e6f7b4', '#a9dd5e')))]; heap(P, 74, 1.05, .6, 4, (.7, 1.15), .72, .12); shoot('lettuce.bits', **W(520))

# ------------------------------------------------------------------ avocado
AV = lambda t: 1 + .32 * np.exp(-((t - pi / 2) / .62) ** 2) - .05 * np.cos(2 * t)           # pear outline, stalk end up (+y)
def avocado(cut=None):
    if cut is None:
        def disp(N): a = np.arctan2(N[:, 1], N[:, 0]); k = np.arccos(np.clip(N[:, 1], -1, 1)); return .36 * np.exp(-(k / .62) ** 2) + .012 * fbm(N, 13, 3)
        return [orb('avo', 1, disp, lambda N: cmix('#27401c', '#5a7f30', .4 + .4 * fbm(N, 5, 2) + .25 * sstep(.4, 1, fbm(N, 17, 6))), vm('avoS', .42, .1, .04, .55, .16, bump=[(20, .7)]), sc=(1, 1, .95)), tube('st', [(0, 1.3, 0), (0, 1.42, .02)], .07, mat('avst', '#6f5a34', .7))]
    def col(x, y, s, th, z):
        P = np.stack([x, y, 0 * x], -1).reshape(-1, 3); n = fbm(P, 3, 2).reshape(x.shape); c = cmix('#fbf6b4', '#e6ec8e', sstep(.3, .75, s) + .15 * n); c = c * (1 - sstep(.7, .93, s)[..., None]) + hexl('#a9cf5a') * sstep(.7, .93, s)[..., None]; e = np.maximum(sstep(.95, .985, s), z > 0)[..., None]; return c * (1 - e) + cmix('#2c471e', '#57792e', .5 + .4 * np.sin(th * 21)) * e
    hole = lambda x, y, s, th: -.42 * np.sqrt(np.clip(1 - (x ** 2 + (y + .12) ** 2) / .2, 0, 1)) + .01 * np.sin(x * 9)
    o = [slab('avh', AV, .82, .42, hole, col, vm('avoF', .34, .55, .14, .45, .14), nr=110)]
    if cut == 'stone': o.append(put(orb('stone', .43, lambda N: .012 * fbm(N, 6, 1), lambda N: cmix('#7c4a22', '#b67a3e', .5 + .45 * fbm(N, 3, 4)), vm('stone', .3, .2, .05, .7, .1), sc=(1, 1.06, .9)), (0, -.12, .66)))
    return o
def turn(o, a=pi / 2): g = group(o); g.rotation_euler = (0, 0, a); return g
@pic('avocado')
def _():
    studio(1.6); a = group(avocado()); a.rotation_euler = (.5, 0, .75); a.location = (-.85, .6, .94); b = group(avocado('stone')); b.rotation_euler = (0, 0, -.35); b.location = (.95, -.35, 0); shoot('avocado', **PK(400))
@pic('avocado.whole')
def _(): studio(1.4); turn(avocado()); shoot('avocado.whole', **W(640))
@pic('avocado.half')
def _(): studio(1.4); turn(avocado('stone')); f = shoot('avocado.half', **W(640)); clear(); turn(avocado('none')); shoot('avocado.open', frame=f, **W(640))
@pic('avocado.slice')
def _():
    studio(1.1); 
    def col(x, y, s, th, z): c = cmix('#f6f3a8', '#cfe07a', sstep(.2, .9, s)); e = np.maximum(sstep(.9, .97, s), z > 0)[..., None] * (np.cos(th) > -.1)[..., None]; return c * (1 - e) + hexl('#7fae3c') * e
    # outer curve on the right, gentler inner curve where the stone was
    ts = np.linspace(-1, 1, 60); out_ = [(.8 * math.sqrt(max(0, 1 - y * y)), 1.15 * y) for y in ts]; inn = [(.16 * math.sqrt(max(0, 1 - y * y)) - .1 * math.exp(-(y / .4) ** 2) + .02, 1.15 * y) for y in ts[::-1][1:-1]]
    P = np.array(out_ + inn) - np.array((.42, 0)); ang = np.arctan2(P[:, 1], P[:, 0]); r = np.hypot(P[:, 0], P[:, 1]); o_ = np.argsort(ang)
    slab('avs', lambda t: np.interp((t + pi) % TAU - pi, ang[o_], r[o_], period=TAU), .17, .06, None, lambda x, y, s, th, z: np.where((x > .1)[..., None], col(x, y, s, th, z), cmix('#f3efa0', '#e2ea94', s)), vm('avoF', .34, .55, .14, .5, .12)); shoot('avocado.slice', **W(190))

# ------------------------------------------------------------------ mushroom, garlic, broccoli, corn
def mushroom():
    m = vm('mush', .5, .55, .14, .2, .2); cap = lathe('cap', spline([(.0, .2), (.42, .16), (.8, .08), (1.02, .16), (1.06, .38), (.92, .7), (.62, .98), (.28, 1.12), (0, 1.15)], 7), m, 72); paint(cap, lambda P: cmix('#c79a70', '#fff6e6', sstep(.02, .4, P[:, 2]) - .16 * sstep(.2, .9, fbm(P, 2.4, 3)))); st = lathe('st', spline([(0, -.72), (.3, -.72), (.4, -.6), (.36, -.2), (.42, .22), (0, .24)], 6), m, 48); paint(st, lambda P: cmix('#f7e8d2', '#fffaf0', .5 + .5 * fbm(P, 3, 2))); return [cap, st]
@pic('mushroom')
def _(): studio(1.4); a = group(mushroom()); a.location = (-.5, .3, 0); b = group(mushroom()); b.rotation_euler = (0, 1.15, -.7); b.location = (.95, -.45, -.12); b.scale = (.86,) * 3; shoot('mushroom', **PK(340))
@pic('mushroom.whole')
def _(): studio(1.2); g = group(mushroom()); g.rotation_euler = (0, pi / 2 - .1, 0); shoot('mushroom.whole', **W(560))
def mush_rho(t):
    x, y = np.cos(t), np.sin(t); cap = 1 / np.sqrt((x / 1.08) ** 2 + (np.where(y > 0, y / .95, y / .36)) ** 2); st = np.where((y < 0) & (np.abs(x / np.minimum(y, -1e-3)) < .42), 1.12, 0); return np.maximum(cap, st)
@pic('mushroom.slice')
def _():
    studio(1.); f = lambda t: np.convolve(np.tile(mush_rho(t), 3), np.ones(9) / 9, 'same')[len(t):2 * len(t)]
    def col(x, y, s, th, z): g = np.exp(-((y - .06 + .22 * x * x) / .07) ** 2) * sstep(.86, .74, np.abs(x)) * sstep(.2, .3, np.abs(x)) * (.75 + .25 * np.sin(x * 60)); c = cmix('#fffaf0', '#f3e4cd', sstep(.6, 1, s)); c = c * (1 - .6 * g[..., None]) + hexl('#b98a66') * .6 * g[..., None]; e = np.maximum(sstep(.95, .985, s), z > 0)[..., None]; return c * (1 - e) + hexl('#dcbd98') * e
    slab('ms', f, .18, .05, None, col, vm('mslice', .45, .6, .14, .25, .2)); shoot('mushroom.slice', **W(340))
def garlic():
    def disp(N): a = np.arctan2(N[:, 1], N[:, 0]); return .09 * np.abs(np.cos(a * 4)) * (1 - N[:, 2] ** 2) - .06 + .9 * np.maximum(0, N[:, 2] - .86) ** 1.1 * 3.4 - .06 * np.maximum(0, -N[:, 2] - .7)
    def col(N): a = np.arctan2(N[:, 1], N[:, 0]); g = .5 + .5 * np.sin(a * 40 + 3 * np.sin(N[:, 2] * 3)); c = cmix('#fffaf2', '#efe0dc', g * .5); k = (sstep(.4, 0, np.abs(np.cos(a * 4))) * (1 - np.abs(N[:, 2])))[:, None]; return c * (1 - .3 * k) + hexl('#cbb0b4') * .3 * k
    return [orb('gar', 1, disp, col, vm('gar', .4, .5, .12, .35, .2), n=130, na=220, sc=(1, 1, .82))]
@pic('garlic')
def _(): studio(1.2); garlic(); shoot('garlic', **PK(320))
def floret(seed=1, r=1., n=44):
    rn = random.Random(seed); m = vm('broc', .55, .25, .05, .12, .3, bump=[(16, .9, 3)]); st = mat('bst', '#a8d06a', .4, .5, '#c4e48a', .1, .3); o = [tube('s', [(0, 0, -1.0 * r), (0, 0, -.4 * r), (.03, 0, .1 * r)], [.24 * r, .27 * r, .4 * r], st)]
    P = [orb(f'b{i}', .3 * r, lambda N: .05 * fbm(N, 6, i + seed) + .03 * fbm(N, 15, i), lambda N: cmix('#2f7a22', '#74bb3e', .45 + .5 * fbm(N, 7, i)), m, 40, 60) for i in range(3)]
    for i in range(n): k = math.sqrt((i + .5) / n); a = i * 2.39996; z = math.sqrt(max(0, 1 - k * k * .92)); o.append(copy(P[i % 3], (.78 * r * k * math.cos(a), .78 * r * k * math.sin(a), (.2 + .55 * z) * r), (rn.random() * 6, rn.random() * 6, 0), rn.uniform(.75, 1.1)))
    for i in range(5): a = i * TAU / 5; o.append(tube('br', [(0, 0, -.5 * r), (.24 * r * math.cos(a), .24 * r * math.sin(a), -.1 * r), (.55 * r * math.cos(a), .55 * r * math.sin(a), .22 * r)], [.13 * r, .12 * r, .12 * r], st))
    for p in P: p.hide_render = True; p.location = (0, 0, -50)
    return o
@pic('broccoli')
def _(): studio(1.2); floret(); shoot('broccoli', **PK(340))
@pic('broccoli.bits')
def _(): studio(1.3); [setattr(group(floret(i + 2, .5, 26)), 'location', p) for i, p in enumerate(((-.6, .35, .45), (.5, .5, .45), (0, -.35, .5), (1.0, -.25, .42), (-1.0, -.3, .42)))]; [setattr(o, 'rotation_euler', (.5 * math.sin(i * 2), .5 * math.cos(i * 3), i)) for i, o in enumerate([o for o in bpy.context.scene.objects if o.type == 'EMPTY'])]; shoot('broccoli.bits', **W(500))
def corn(L=3.6, r=.62):
    rows, per = 14, 30
    def disp(t, h): k = h * rows / TAU; u = (t * per + (np.floor(k) % 2) * .5) % 1; v = k % 1; return .085 * (np.clip(1 - (2 * u - 1) ** 4, 0, 1) * np.clip(1 - (2 * v - 1) ** 4, 0, 1)) ** .5 - .05
    def col(t, h, P): k = h * rows / TAU; q = np.floor(k) * 7.3 + np.floor(t * per + (np.floor(k) % 2) * .5) * 3.1; u = (t * per + (np.floor(k) % 2) * .5) % 1; v = k % 1; e = np.clip(np.maximum(np.abs(2 * u - 1), np.abs(2 * v - 1)), 0, 1) ** 5; c = cmix('#ffd02a', '#ffe873', .5 + .5 * np.sin(q)); return c * (1 - .55 * e[..., None]) + hexl('#d08a10') * .55 * e[..., None]
    return [gourd('corn', L, lambda t: r * (1 - .42 * t ** 3) * np.sqrt(np.clip(1 - np.abs(2 * t - 1) ** 10, 0, 1)), None, disp, col, vm('corn', .28, .5, .1, .8, .08), n=420, na=420)]
@pic('corn')
def _():
    studio(1.9); o = corn(); m = vm('husk', .5, .35, .06, .15, .25, bump=[(5, .3)])
    for i in range(5): a = -1.3 + i * .65; l = ruffle(2.5, .62, i, m, '#b8dc72', '#7cb840', cup=.2, ruf=.02); put(l, (-1.75, 0, -.1), (a, .1, 0)); o.append(l)
    g = group(o); g.rotation_euler = (0, 0, .45); shoot('corn', **PK(400))
@pic('corn.whole')
def _(): studio(1.8); corn(4.2, .66); shoot('corn.whole', **W(820))

# ------------------------------------------------------------------ strawberry
def strawberry(leafy=True):
    prof = lambda z: np.interp(z, [-1.12, -1.0, -.7, -.3, .1, .45, .68, .8], [0, .2, .5, .78, .93, .92, .66, 0]); rn = random.Random(3); sd = []
    for i in range(150): k = (i + .5) / 150; z = .62 - 1.62 * k; sd.append((i * 2.39996, z))
    zs = -1.12 + 1.92 * (1 - np.cos(np.linspace(0, pi, 170))) / 2; a = np.linspace(0, TAU, 190, endpoint=False); Z, A = np.meshgrid(zs, a, indexing='ij'); R = np.array([np.interp(z, *zip(*[(u, v) for u, v in SB])) for z in zs])[:, None] * np.ones_like(A); X = R * np.cos(A); Y = R * np.sin(A); d = np.zeros_like(X); g = np.zeros_like(X); pos = []
    for b, z in sd: r = np.interp(z, *zip(*SB)); p = (r * math.cos(b), r * math.sin(b), z); q = (X - p[0]) ** 2 + (Y - p[1]) ** 2 + (Z - z) ** 2; e = np.exp(-q / .0042); d -= .05 * e; g = np.maximum(g, np.exp(-q / .0035)); pos.append((p, b, z))
    k = (R + d) / np.maximum(R, 1e-4); P = np.stack([X * k, Y * k, Z], -1); n = fbm(P.reshape(-1, 3), 1.6, 2).reshape(X.shape); c = cmix('#d3101f', '#f5303a', .55 + .4 * n); c = c * (1 - .45 * g[..., None]) + hexl('#8f0614') * .45 * g[..., None]; t = sstep(.45, .78, Z)[..., None]; c = c * (1 - t) + hexl('#ff9a86') * t
    o = [grid_mesh('sb', P, m=vm('sb', .26, .5, .12, 1., .07), col=c)]; sm = mat('sbs', '#f6cf5c', .35, .3, '#ffe08a', .03, .5); s0 = ball('sd', .032, sm, 12, 8, (.75, .55, 1.35))
    for p, b, z in pos:
        dz = .05; r1 = np.interp(z + dz, *zip(*SB)); r0 = np.interp(z - dz, *zip(*SB)); o.append(copy(s0, (p[0] * .985, p[1] * .985, p[2]), (0, math.atan2(r1 - r0, 2 * dz), b)))
    s0.hide_render = True
    if leafy: g = M_leaf(); o += calyx(9, .72, .15, .72, g, .22, .5, 0); o += calyx(6, .5, .12, .77, g, .5, .2, .3); o.append(tube('st', [(0, 0, .7), (.02, 0, .95), (.1, .03, 1.16)], [.055, .045, .055], M_stem()))
    return o
SB = [(-1.12, 0), (-1.09, .1), (-1.0, .24), (-.72, .5), (-.32, .78), (.08, .94), (.42, .93), (.64, .72), (.76, .38), (.8, 0)]
@pic('strawberry')
def _(): studio(1.2); g = group(strawberry()); g.rotation_euler = (-.3, .3, 0); shoot('strawberry', view='front', px=320)
@pic('strawberry.whole')
def _(): studio(1.3); g = group(strawberry()); g.rotation_euler = (0, -pi / 2, 0); shoot('strawberry.whole', **W(620))
@pic('strawberry.bit')
def _(): studio(1.2); g = group(strawberry()); g.rotation_euler = (-1.0, .25, .3); shoot('strawberry.bit', **W(200))
SR = lambda t: np.interp((t + TAU) % TAU, np.array([0, .45, .9, 1.25, pi / 2, 1.9, 2.25, 2.7, pi, 3.6, 4.1, 4.45, 3 * pi / 2, 4.97, 5.32, 5.82, TAU]), np.array([.86, .93, .92, .8, .72, .8, .92, .93, .86, .82, .88, 1.02, 1.12, 1.02, .88, .82, .86]))
def sberry_slice(h=.2):
    def col(x, y, s, th, z):
        P = np.stack([x, y, 0 * x], -1).reshape(-1, 3); n = fbm(P, 4, 2).reshape(x.shape); c = cmix('#ffd9cf', '#f7525a', sstep(.18, .8, s + .06 * np.sin(th * 9))); v = (np.abs(np.sin(th * 7)) > .93) * sstep(.25, .4, s) * (1 - sstep(.7, .85, s)); c = c * (1 - .4 * v[..., None]) + hexl('#ffe4da') * .4 * v[..., None]; w = np.exp(-((x) ** 2 / .012 + (y - .05) ** 2 / .16))[..., None]; c = c * (1 - .7 * w) + hexl('#fff3ea') * .7 * w; e = np.maximum(sstep(.93, .98, s), z > 0)[..., None]; return c * (1 - e) + hexl('#d9152a') * e
    return [slab('sbs', SR, h, .07, None, col, vm('sbsl', .26, .55, .12, .8, .08), nr=90)]
@pic('strawberry.slice')
def _(): studio(1.); sberry_slice(); shoot('strawberry.slice', **W(300))
@pic('strawberry.half')
def _(): studio(1.); g = group(sberry_slice(.6) + calyx(5, .5, .12, .3, M_leaf(), .1, .2, 1.2)); [put(o, (0, .74, .28), o.rotation_euler) for o in g.children if o.name.startswith('sep')]; shoot('strawberry.half', **W(340))

# ------------------------------------------------------------------ apple, banana, lemon, orange, small berries
def apple(peeled=False, col1='#d8232a', col2='#ffb03c'):
    p = [(0, -.72), (.16, -.76), (.36, -.86), (.62, -.76), (.88, -.38), (1.0, .08), (.95, .46), (.74, .76), (.46, .87), (.22, .8), (.08, .66), (0, .6)]
    o = lathe('apple', spline(p, 9), vm('appP' if peeled else 'app', .3, .5, .14, .5 if peeled else 1., .1 if peeled else .05), 120, wob=lambda a, r, z: 1 + .025 * math.cos(a * 5) * (abs(z) > .3))
    def col(P): a = np.arctan2(P[:, 1], P[:, 0]); n = fbm(P, 2, 3); st = np.sin(a * 46 + 3 * np.sin(P[:, 2] * 4)) * .5 + .5; k = np.clip(-.04 + .26 * np.sin(a + 2.2) + .22 * n + .2 * st, 0, .62); c = cmix(col1, col2, k); t = sstep(.42, .0, np.hypot(P[:, 0], P[:, 1]))[:, None] * (P[:, 2] > 0)[:, None]; return c * (1 - .7 * t) + hexl('#b9c04a') * .7 * t
    paint(o, (lambda P: cmix('#fff4cc', '#f8e2a4', .5 + .3 * fbm(P, 2.6, 4) + .1 * np.sin(np.arctan2(P[:, 1], P[:, 0]) * 13 + 5 * P[:, 2]))) if peeled else col); out = [o, tube('st', [(0, 0, .6), (.03, 0, .86), (.12, .04, 1.12)], [.035, .035, .055], mat('apst', '#6b4526', .6))]
    if not peeled: out.append(put(leaf('lf', .74, .2, M_leaf(), .2, .2), (.05, .02, .94), (0, -.35, .3)))
    return out
@pic('apple')
def _(): studio(1.1); apple(); shoot('apple', **PK(320))
@pic('apple.whole')
def _(): studio(1.15); apple(); f = shoot('apple.whole', **W(560)); clear(); apple(True); shoot('apple.peeled', frame=f, **W(560))
def wedge_slice(outer, flesh, core, h=.22):
    def rho(t): x, y = np.cos(t), np.sin(t); return 1 / np.maximum(np.maximum(np.sqrt((x / 1.) ** 2 + (np.maximum(y, 0) / .72) ** 2), 0), np.sqrt((x / 1.) ** 2 + (np.minimum(y, 0) / .16) ** 2))
    def col(x, y, s, th, z): c = cmix(flesh, core, np.exp(-((y - .0) ** 2 / .012 + x ** 2 / .16)) * .8); e = np.maximum(sstep(.9, .97, s), z > 0)[..., None] * (y > .06)[..., None]; return c * (1 - e) + hexl(outer) * e
    return [slab('ws', rho, h, .06, None, col, vm('wslice', .34, .55, .14, .5, .1))]
@pic('apple.slice')
def _(): studio(1.); wedge_slice('#d8232a', '#fff3cf', '#e4cf8a'); shoot('apple.slice', **W(320))
@pic('apple.bits')
def _(): studio(1.1); chunks('ab', mat('abit', '#fff1c4', .34, .55, '#fff3cc', .14, .5, .12, mottle=[('#f7e2a0', 3, .6)]), 26, .4); shoot('apple.bits', **W(480))
def banana(peeled=False, L=4.2, r=.56, q=0.):
    rad = lambda t: r * np.interp(t, [0, .03, .08, .16, .4, .6, .84, .94, .985, 1], [.2, .24, .3, .68, 1, 1, .74, .36, .2, .0] if not peeled else [0, .3, .62, .84, 1, 1, .8, .5, .24, 0])
    def disp(t, h): return (.045 * np.abs(np.cos(h * 2.5)) ** 3 - .02) * np.sin(np.clip(t, .05, .95) * pi) if not peeled else .02 * np.cos(h * 3)
    def col(t, h, P):
        if peeled: return cmix('#fff6cf', '#f6e2a0', .4 + .3 * np.sin(h * 11) + .2 * fbm(P.reshape(-1, 3), 3, 2).reshape(t.shape))
        c = cmix('#ffd12c', '#ffe564', .5 + .4 * fbm(P.reshape(-1, 3), 1.2, 3).reshape(t.shape)); g = sstep(.16, .02, t)[..., None] * .7 + sstep(.9, .97, t)[..., None] * .5; c = c * (1 - g) + hexl('#a9b53a') * g; f = (sstep(.86, 1.0, fbm(P.reshape(-1, 3), 6, 9).reshape(t.shape)) * .4)[..., None]; c = c * (1 - f) + hexl('#9a6424') * f; k = np.maximum(sstep(.985, 1, t), sstep(.02, 0, t))[..., None]; return c * (1 - k) + hexl('#4a3018') * k
    return [gourd('ban', L, rad, lambda t: (.95 * (4 * (t - .5) ** 2) - .3, 0 * t), disp, col, vm('banP' if peeled else 'ban', .42, .4, .1, .35, .15))]
@pic('banana')
def _():
    studio(1.7); a = banana(); b = banana(); put(a[0], (0, .1, 0), (0, 0, -.25)); put(b[0], (-.12, .78, .12), (.35, 0, -.1)); c = banana(); put(c[0], (-.2, 1.35, .3), (.7, 0, .06)); shoot('banana', **PK(400))
@pic('banana.whole')
def _(): studio(1.9); banana(); f = shoot('banana.whole', **W(780)); clear(); banana(True); shoot('banana.peeled', frame=f, **W(780))
@pic('banana.slice')
def _():
    studio(1.)
    def col(x, y, s, th, z): a = np.abs(((th * 3 / TAU) % 1) - .5) * 2; c = cmix('#fff3bf', '#fbe39a', sstep(.35, 1, s)); g = np.exp(-((s - .3) / .1) ** 2) * sstep(.25, .75, a); c = c * (1 - .55 * g[..., None]) + hexl('#b98d3c') * .55 * g[..., None]; e = np.maximum(sstep(.93, .98, s), z > 0)[..., None]; return c * (1 - e) + hexl('#f1d684') * e
    slab('bs', lambda t: 1 + .03 * np.cos(3 * t), .3, .07, None, col, vm('bslice', .42, .6, .14, .3, .15)); shoot('banana.slice', **W(300))
def citrus(col='#ffd21c', col2='#ffe95c', nip=.34, sc=(1, 1, 1)):
    return [orb('cit', 1, lambda N: nip * np.maximum(0, np.abs(N[:, 0]) - .86) * 3.2 - .012 * np.maximum(0, fbm(N, 26, 3)), lambda N: cmix(col, col2, .5 + .4 * fbm(N, 2, 2)), vm('cit' + col, .36, .45, .1, .6, .16, bump=[(24, .55)]), sc=sc)]
def citrus_face(rind='#ffd21c', pulp='#ffe04a', pulp2='#fff0a0', n=10):
    def col(x, y, s, th, z):
        a = (th * n / TAU) % 1; w = sstep(.03, .09, a) * sstep(.03, .09, 1 - a) * sstep(.1, .18, s) * (1 - sstep(.8, .85, s)); P = np.stack([s * 3, a * 9 + np.floor(th * n / TAU) * 3, 0 * s], -1).reshape(-1, 3); v = .5 + .5 * np.sin(a * 40 + 6 * s + 2 * fbm(P, 2, 1).reshape(s.shape)); c = cmix(pulp, pulp2, .5 * v); c = hexl('#fffbe8') * (1 - w[..., None]) + c * w[..., None]; e = np.maximum(sstep(.92, .955, s), z > 0)[..., None]; return c * (1 - e) + hexl(rind) * e
    top = lambda x, y, s, th: -.03 * (sstep(.03, .1, (th * n / TAU) % 1) * sstep(.03, .1, 1 - (th * n / TAU) % 1) * sstep(.1, .2, s) * (1 - sstep(.78, .85, s))) ; return col, top
@pic('lemon')
def _():
    studio(1.6); put(citrus()[0], (-.65, .45, .0), (0, 0, .35)); col, top = citrus_face(); h = slab('lh', lambda t: 1 + 0 * t, .8, .38, top, col, vm('citf', .24, .6, .14, .8, .07), nr=110); put(h, (1.05, -.5, -.7), (1.0, 0, .5)); shoot('lemon', **PK(380))
@pic('lemon.whole')
def _(): studio(1.3); citrus(); shoot('lemon.whole', **W(600))
@pic('lemon.half')
def _(): studio(1.05); col, top = citrus_face(); slab('lh', lambda t: 1 + 0 * t, .85, .4, top, col, vm('citf', .24, .6, .14, .8, .07), nr=130); shoot('lemon.half', **W(480))
@pic('lemon.slice')
def _(): studio(1.); col, top = citrus_face(); slab('ls', lambda t: 1 + 0 * t, .2, .05, top, col, vm('citf', .24, .6, .14, .8, .07), nr=130); shoot('lemon.slice', **W(360))
@pic('orange')
def _():
    studio(1.6); put(citrus('#ff8a14', '#ffa53a', 0)[0], (-.6, .5, 0)); g = M_leaf(); put(leaf('l', .7, .2, g, .2, .2), (-.6, .5, .98), (0, -.2, .5)); col, top = citrus_face('#ff8a14', '#ff9d2a', '#ffc063', 11); h = slab('oh', lambda t: 1 + 0 * t, .8, .38, top, col, vm('citf', .24, .6, .14, .8, .07), nr=110); put(h, (1.1, -.5, -.7), (1.0, 0, .5)); shoot('orange', **PK(380))
@pic('orange.slice')
def _(): studio(1.); col, top = citrus_face('#ff8a14', '#ff9d2a', '#ffc063', 11); slab('ls', lambda t: 1 + 0 * t, .2, .05, top, col, vm('citf', .24, .6, .14, .8, .07), nr=130); shoot('orange.slice', **W(340))
def blueberry(r=1.):
    def disp(N): a = np.arctan2(N[:, 1], N[:, 0]); k = np.hypot(N[:, 0], N[:, 1]); u = N[:, 2] > 0; return u * (.07 * np.exp(-((k - .3 - .05 * np.cos(a * 5)) / .07) ** 2) - .13 * np.exp(-(k / .22) ** 2))
    return orb('blue', r, lambda N: disp(N) * r, lambda N: cmix('#26347f', '#6f86d8', .4 + .4 * fbm(N, 2.4, 3) + .25 * np.maximum(0, N[:, 2])), vm('blue', .5, .2, .06, .3, .25), sc=(1, 1, .92))
@pic('blueberry')
def _(): studio(1.7); [put(blueberry(.8), p, r) for p, r in (((-.8, .5, 0), (.3, -.3, 0)), ((.8, .45, 0), (.4, .5, 0)), ((0, -.6, .02), (.75, .1, 0)), ((.05, .2, 1.05), (.5, -.4, 0)))]; shoot('blueberry', **PK(300))
@pic('blueberry.one')
def _(): studio(1.); put(blueberry(), rot=(.5, -.2, 0)); shoot('blueberry.one', **W(150))
def cherry1(): return lathe('ch', spline([(0, -.92), (.4, -.86), (.82, -.42), (.98, .08), (.86, .56), (.5, .82), (.2, .78), (0, .62)], 8), mat('cher', '#b80f22', .2, .45, '#ff3340', .12, 1., .04, mottle=[('#e0303a', 1.4, .5)]), 72)
@pic('cherry')
def _():
    studio(1.6); a = put(cherry1(), (-.95, -.1, 0), (0, .15, 0)); b = put(cherry1(), (1.0, .1, .02), (0, -.2, 0)); m = mat('chst', '#7f9a3a', .5, mottle=[('#6b5a2a', 4, .6)]); tube('s1', [(-.95, -.1, .62), (-.7, 0, 1.6), (.15, .2, 2.5)], [.05, .04, .07], m); tube('s2', [(1.0, .1, .62), (.85, .1, 1.6), (.15, .2, 2.5)], [.05, .04, .07], m); put(leaf('l', 1.2, .32, M_leaf(), .2, .3), (.15, .2, 2.48), (0, .1, -.1)); shoot('cherry', **PK(320))
@pic('cherry.one')
def _(): studio(1.1); cherry1(); tube('s1', [(0, 0, .6), (.1, .1, 1.2), (.5, .35, 1.75)], [.05, .04, .07], mat('chst', '#7f9a3a', .5)); shoot('cherry.one', **W(170))
