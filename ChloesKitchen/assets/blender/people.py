"""The people: Chloe, Micah, Claire, Grandma, Grandad and four neighbours. One head builder, one body builder, many looks.
World: head centre = origin, head about 2 units high, face toward -y, feet at z = FEET."""
from kit import *
import kit
from food import group, leaf, M_leaf, strawberry
from larder import cer, steel, heart_out, star_out, soft_out, emblem
from tools import wspoon, MAN
pic = kit.pic
FEET = -4.05
HZ = -.12                                      # the whole head sits this much lower, so the neck stays short

LOOK = {
 'chloe':   dict(skin='#99593a', dark='#6d3a23', hair='#2c1914', style='puffs', bow='#ff6fa8', lash=1, brow=.052, iris=('#2a120a', '#a85f1e'), top='#fff3e6', apron='#ff5f8f', legs='#5b7fb5', shoe='#ffffff', trim='#ff9dbb', girl=1, badge='berry'),
 'micah':   dict(skin='#8d5134', dark='#633320', hair='#1f1310', style='fade', lash=0, brow=.07, iris=('#1f0f08', '#7d431a'), top='#ffffff', stripes='#8fc3ea', apron='#2f86d6', legs='#33466b', shoe='#f4f7fb', trim='#ffffff', jaw=1, badge='fish'),
 'claire':  dict(skin='#94532f', dark='#69361c', hair='#2c1914', style='braids', bow='#ff6fc0', lash=1, brow=.052, iris=('#2a120a', '#b06a1e'), top='#ee6fb6', apron=None, legs='#4a6ea8', shoe='#ffffff', trim='#ffffff', glasses='clear', girl=1, hood=1),
 'grandma': dict(skin='#8d5230', dark='#64341b', hair='#dcd6d4', style='bun', lash=1, brow=.045, browc='#bdb5b2', iris=('#2a120a', '#8a4f20'), top='#a889dc', apron=None, legs='#6a5a8a', shoe='#ffffff', trim='#ffffff', glasses='gold', girl=1, old=1),
 'grandad': dict(skin='#7d4627', dark='#552a14', hair='#e6e1de', style='balding', lash=0, brow=.075, browc='#e2dcd8', iris=('#1f0f08', '#7d431a'), top='#4f9b72', apron=None, legs='#5a4a3a', shoe='#ffffff', trim='#ffffff', beard=1, old=1, jaw=1),
 'rose':    dict(skin='#f0bd98', dark='#cf8a63', hair='#b4532a', style='updo', lash=1, brow=.045, browc='#8a3d1e', iris=('#173a2a', '#5fae7a'), top='#6fc79a', apron='#fff3e0', legs='#7a8f5a', shoe='#ffffff', trim='#ffffff', girl=1, flower=1),
 'sam':     dict(skin='#c68a5e', dark='#97613a', hair='#2a1c18', style='short', lash=0, brow=.075, iris=('#1f0f08', '#7d431a'), top='#3f6fc4', apron=None, legs='#33466b', shoe='#ffffff', trim='#ffd24a', cap='#3f6fc4', jaw=1),
 'mia':     dict(skin='#f5cba6', dark='#d79a70', hair='#2d1d1b', style='pigtails', lash=1, brow=.045, iris=('#2a160c', '#8a5a2a'), top='#ffc23a', apron=None, legs='#5b7fb5', shoe='#ffffff', trim='#ffffff', bow='#6fd0a8', girl=1),
 'ben':     dict(skin='#e6ae84', dark='#bd7d53', hair='#7d4a26', style='short', lash=0, brow=.07, browc='#6a3c1e', iris=('#1c2f4a', '#5f9ad0'), top='#ffffff', apron='#c99a62', legs='#6a5a4a', shoe='#ffffff', trim='#ffffff', stubble=1, tash=1, jaw=1),
}

def sk(L): return vm('skin', .5, .45, .09, .12, .35, bump=[(38, .02)])
def paintm(key, rough=.4, coat=.3, **k): return vm(key, rough, .2, .04, coat, .15, **k)

def pstudio(size, c, **k): studio(size, c, key=.95, fill=2.0, rim=1.2, world_k=.62)
# ------------------------------------------------------------------ head
def eye_at(s): return np.array((s * .37, -.80, .03))
ER = (.262, .14, .308)
def head_field(L, res=.024):
    f = Field((-1.3, -1.25, -1.15), (1.3, 1.15, 1.2), res); f.d = f.ell((0, .06, .14), (.98, .96, .92)).astype(np.float32); j = L.get('jaw', 0)
    f.add(f.ell((0, -.1, -.3), (.86 + .02 * j, .78, .62)), .3)
    for s in (-1, 1): f.add(f.ell((s * .43, -.46, -.32), (.36, .34, .29)), .26); f.add(f.ell((s * 1.0, .1, -.16), (.13, .21, .27), Euler((0, s * .12, s * .25))), .06); f.cut(f.ell((s * 1.09, -.0, -.15), (.07, .15, .18), Euler((0, s * .12, s * .25))), .06)
    f.add(f.ell((0, -.46, -.76), (.3 + .1 * j, .26, .17 + .02 * j)), .3)
    f.add(f.ell((0, -.95, -.2), (.115, .12, .1)), .1)
    for s in (-1, 1): f.add(f.ell((s * .115, -.92, -.245), (.09, .09, .072)), .05)
    for s in (-1, 1): f.cut(f.ell((s * .37, -.98, .03), (.27, .17, .29)), .16)      # soft hollows so the eyes sit in the face
    if L.get('old'):
        for s in (-1, 1): f.cut(f.path([(s * .27, -.95, -.3), (s * .42, -.86, -.42), (s * .47, -.78, -.55)], .012), .05)
    return f
def front_y(f, x, z):
    """y of the face surface at x,z"""
    i = int(round((x - f.lo[0]) / f.res)); k = int(round((z - f.lo[2]) / f.res)); c = f.d[np.clip(i, 0, f.d.shape[0] - 1), :, np.clip(k, 0, f.d.shape[2] - 1)]; w = np.where(c < 0)[0]
    return float(f.lo[1] + w[0] * f.res) if len(w) else -.5
def on(f, pts, out=0.): return [(x, front_y(f, x, z) - out, z) for x, z in pts]

SM = lambda x, w=.36, up=.16, z0=-.55: z0 + up * (abs(x) / w) ** 2.0
MK = {'open': (.40, .17, .29), 'talk': (.25, .09, .15), 'beam': (.36, .17, .17)}
def mouth(f, L, kind):
    """returns (distance in x,z for painting) after cutting the head field; adds teeth and tongue objects"""
    objs = []; x, z = f.x, f.z; op = MK.get(kind)
    m2 = None
    if kind in MK:
        w, up, dn = op; t = np.clip(np.abs(x) / w, 0, 1.4); top = -.46 + .13 * t ** 2 - (.02 if kind == 'talk' else 0); bot = -.46 - dn * np.sqrt(np.clip(1 - t ** 2.2, 0, 1)) + .13 * t ** 2; m2 = np.maximum(np.maximum(z - top, bot - z), (np.abs(x) - w) * .9)
    elif kind == 'oh': m2 = np.sqrt((x / 1.0) ** 2 + ((z + .56) / 1.25) ** 2) - .115
    elif kind == 'yum': pass
    if m2 is not None:
        f.cut(np.maximum(m2, np.maximum(f.y + .55, -1.4 - f.y)), .03)
        dk = mat('mouth_in', '#5c1a1c', .5, .3, '#a03030', .05)
        if kind != 'oh':
            w = op[0]; tw = w * .86; objs.append(tube('teeth', [(tw * u, front_yy(f, tw * u) + .05, -.465 + .13 * (tw * u / w) ** 2 - .02) for u in np.linspace(-1, 1, 9)], [.03] + [.052] * 7 + [.03], mat('teeth', '#fffaf2', .25, .3, '#fff', .05, .6), 14, 6))
            if kind == 'open': objs.append(put(ball('tongue', 1, mat('tongue', '#ee6f78', .35, .5, '#ff8a90', .08, .4), 30, 20, (.2, .16, .085)), (0, -.72, -.655), (.25, 0, 0)))
        else: pass
    else:
        P = {'smile': [(q, SM(q)) for q in np.linspace(-.36, .36, 9)], 'yum': [(q, SM(q, .3, .12, -.5)) for q in np.linspace(-.3, .3, 9)], 'side': [(q, -.5 + .03 * math.sin(q * 7 + 1) + .09 * max(0, q) ** 1.0) for q in np.linspace(-.17, .22, 8)], 'wobble': [(q, -.52 + .028 * math.sin(q * 26)) for q in np.linspace(-.2, .2, 11)], 'smirk': [(q, SM(q, .33, .13, -.52) + .05 * q) for q in np.linspace(-.28, .35, 9)]}[kind]
        Q = on(f, P, -.004); n = len(Q); r = [.017 + .012 * math.sin(pi * i / (n - 1)) for i in range(n)]; objs.append(tube('mline', Q, r, mat('mline' + L['dark'], mixh(L['dark'], '#4a1410', .45), .5, .2), 10, 6))
        for q in (Q[0], Q[-1]): objs.append(put(ball('dimple', .03, mat('mline' + L['dark'], '#000000'), 12, 8, (1, .5, 1)), q))
        if kind == 'yum': xx = .13; zz = SM(xx, .3, .12, -.5) - .045; objs.append(put(ball('tongue', 1, mat('tongue', '#ee6f78', .35, .5, '#ff8a90', .08, .4), 30, 20, (.082, .05, .066)), (xx, front_y(f, xx, zz) - .005, zz), (.2, 0, .1)))
    return m2, objs
def front_yy(f, x): return float(-.78 + .34 * x * x)
def lid_shell(s, k, lo, m, top=True, seg=46):
    """part of a slightly bigger eye covering it from above down to lo (local z, -1..1)"""
    c = eye_at(s); a = np.linspace(0, TAU, 72, endpoint=False); zs = np.linspace(1, lo, seg); P = []
    for z in zs: r = math.sqrt(max(1e-6, 1 - z * z)); P.append(np.stack([ER[0] * k * r * np.cos(a), ER[1] * k * r * np.sin(a), np.full(72, ER[2] * k * z)], -1))
    o = grid_mesh('lid', np.array(P)[::-1], m=m); put(o, tuple(c), (0, 0, s * .3)); return o
def eyept(s, u, v, k=1.0):
    """point on the eye: u across -1..1, v up -1..1"""
    r2 = max(0, 1 - u * u - v * v); p = np.array((ER[0] * k * u, -ER[1] * k * math.sqrt(r2), ER[2] * k * v)); a = s * .3; c = eye_at(s); return (c[0] + p[0] * math.cos(a) - p[1] * math.sin(a), c[1] + p[0] * math.sin(a) + p[1] * math.cos(a), c[2] + p[2])
def eye(s, L, kind, gaze=(0, 0), skinm=None):
    o = []; W = mat('white', '#ffffff', .08, .15, '#fff0ea', .03, 1., .02); ink = mat('ink', '#23110c', .35, coat=.4)
    if kind in ('open', 'wide', 'soft'):
        big = 1.06 if kind == 'wide' else 1; g = np.array((-s * .10 + gaze[0], gaze[1])); ir = .68 if kind != 'wide' else .57
        def col(N):
            x, z = N[:, 0], N[:, 2]; d = np.hypot((x - g[0]) * ER[0], (z - g[1]) * ER[2]) / ER[0]; fr = N[:, 1] < 0; c = np.tile(hexl('#fffdfb'), (len(N), 1)); q = cmix(L['iris'][0], L['iris'][1], sstep(.25, -.45, (z - g[1])) * .95 * sstep(.2, .42, d)); st = .5 + .5 * np.sin(np.arctan2(z - g[1], x - g[0]) * 26); q = q * (.86 + .2 * st[:, None] * sstep(.3, .5, d)[:, None])
            a = ((d < ir) & fr)[:, None]; e = sstep(ir - .03, ir, d)[:, None]; c = np.where(a, q * (1 - .75 * sstep(ir - .13, ir, d)[:, None]), c); p = ((d < ir * .56) & fr)[:, None]; c = np.where(p, hexl('#0d0605'), c)
            for dx, dz, r in ((-.17, .23, .155), (.17, -.2, .075)): h = ((np.hypot((x - g[0] - dx) * ER[0], (z - g[1] - dz) * ER[2]) / ER[0] < r) & fr)[:, None]; c = np.where(h, np.array((1., 1., 1.)) * 1.15, c)
            up = sstep(.35, .95, z)[:, None] * .35; return c * (1 - up * np.array((.55, .6, .55)))
        e = orb('eye', 1, None, col, vm('eyem', .08, .05, .02, 1., .015), 260, 300, tuple(q * big for q in ER)); put(e, tuple(eye_at(s)), (0, 0, s * .3)); o.append(e)
        fa = np.linspace(math.radians(14), math.radians(166), 15); P = [eyept(s, math.cos(q) * .955, math.sin(q) * (.84 if kind != 'wide' else .945), 1.07 * big) for q in fa]; t = .036 if L.get('lash') else .026
        o.append(lid_shell(s, 1.05 * big, .72 if kind != 'wide' else .9, skinm)); o.append(tube('lash', P, [t * (.3 + .7 * math.sin(pi * (i + .5) / 15) ** .7) for i in range(15)], ink, 12, 5))
        if L.get('lash'):
            for q, ln in ((24, .13), (41, .12)): q = math.radians(q); a = eyept(s, s * math.cos(q) * .96, math.sin(q) * (.84 if kind != 'wide' else .945), 1.07 * big); o.append(tube('ls', [a, (a[0] + s * ln * .6, a[1] - .05, a[2] + ln * .3), (a[0] + s * ln * .95, a[1] - .05, a[2] + ln * .85)], [.026, .018, .005], ink, 10, 5))
    else:                                       # closed: 'shut' resting, 'smile' happy arch
        q = lid_shell(s, 1.0, -.98, skinm); q.scale = (.98, .72, .98); o.append(q); up = kind == 'smile'; P = [eyept(s, u, (.16 - .34 * u * u) if up else (-.34 + .3 * u * u), 1.0) for u in np.linspace(-.88, .88, 11)]; t = .042 if L.get('lash') else .034; o.append(tube('lash', P, [t * (.4 + .6 * math.sin(pi * (i + .6) / 12) ** .6) for i in range(11)], ink, 12, 6))
        if L.get('lash'):
            for q, ln in ((.86, .13), (.68, .11)): v = (.16 - .34 * q * q) if up else (-.34 + .3 * q * q); a = eyept(s, s * q, v, 1.09); d = 1 if up else -.55; o.append(tube('ls', [a, (a[0] + s * ln * .6, a[1] - .03, a[2] + d * ln * .3), (a[0] + s * ln, a[1] - .03, a[2] + d * ln * .8)], [.026, .018, .006], ink, 10, 5))
    return o
FACE = {  # eyes left,right ; gaze ; brow lift ; brow tilt (inner up +) ; mouth
 'happy': ('open', 'open', (0, 0), .02, 0, 'beam'), 'joy': ('smile', 'smile', (0, 0), .06, 0, 'open'), 'wow': ('wide', 'wide', (0, .02), .11, 0, 'oh'), 'think': ('open', 'open', (.22, .3), .05, -.05, 'side'), 'yum': ('smile', 'smile', (0, 0), .03, 0, 'yum'),
 'oops': ('open', 'open', (0, -.1), .05, .11, 'wobble'), 'wink': ('open', 'smile', (0, 0), .04, 0, 'smirk'), 'proud': ('shut', 'shut', (0, 0), .05, 0, 'smile'), 'blink': ('shut', 'shut', (0, 0), .02, 0, 'beam'), 'talk': ('open', 'open', (0, 0), .02, 0, 'talk'), 'grin': ('open', 'open', (0, 0), .05, 0, 'open')}
def brow(f, s, L, lift, tilt):
    r = L['brow']; P = []; n = 7
    for i in range(n): u = i / (n - 1); x = s * (.19 + .39 * u); z = .455 + lift + .06 * math.sin(pi * u) - .035 * u + tilt * (1 - u) - tilt * u * .35; P.append((x, front_y(f, x, z) - .012, z))
    R = [r * .78 * (.75 + .3 * math.sin(pi * (i + 1) / n)) * (1 - .55 * (i / (n - 1)) ** 2) for i in range(n)]; bc = L.get('browc') or mixh(L['hair'], L['skin'], .28); o = tube('brow', P, R, mat('brow' + bc, bc, .65, bump=[(30, .4)]), 14, 7); return o
def hairline(P, L):
    """signed: >0 where hair grows (skull above and behind the hairline)"""
    x, y, z = np.abs(P[..., 0]), P[..., 1], P[..., 2]; h = .70 - .10 * np.exp(-((x - .0) / .16) ** 2) * 0 - .62 * np.clip(x / .98, 0, 1.2) ** 3.0; return (z - h) + np.clip(y + .12, 0, 2) * 1.5
def head(name, face='happy', hair=True, hat=None):
    L = LOOK[name]; f = head_field(L); el_, er_, gz, bl, bt, mk = FACE[face]; brows = [brow(f, s, L, bl, bt * (1)) for s in (-1, 1)]; m2, ob = mouth(f, L, mk); S = sk(L); o = f.mesh('head', S, smooth=2); fade = L['style'] in ('fade', 'short', 'balding')
    def col(P):
        x, y, z = P[:, 0], P[:, 1], P[:, 2]; n = fbm(P, 1.7, 3); c = cmix(L['skin'], L['dark'], .1 + .1 * n + .25 * sstep(-.55, -1.0, z)); bl_ = np.exp(-(((np.abs(x) - .56) / .2) ** 2 + ((z + .3) / .16) ** 2)) * (y < 0) * (.42 if L.get('girl') else .2); c = c * (1 - bl_[:, None]) + hexl('#e0553f') * bl_[:, None]; ns = np.exp(-(((x) / .16) ** 2 + ((z + .19) / .11) ** 2)) * (y < -.85) * .07; c = c * (1 - ns[:, None]) + hexl('#c9583a') * ns[:, None]
        e = np.exp(-((np.abs(x) - 1.03) / .07) ** 2 - ((z + .15) / .16) ** 2) * .4; c = c * (1 - e[:, None]) + hexl(mixh(L['dark'], '#b03a28', .3)) * e[:, None]
        if m2 is not None:
            if mk == 'oh': q = np.sqrt(x ** 2 + ((z + .56) / 1.25) ** 2) - .115
            else: w, up, dn = MK[mk]; t = np.clip(np.abs(x) / w, 0, 1.4); top = -.46 + .13 * t ** 2 - (.02 if mk == 'talk' else 0); bot = -.46 - dn * np.sqrt(np.clip(1 - t ** 2.2, 0, 1)) + .13 * t ** 2; q = np.maximum(np.maximum(z - top, bot - z), (np.abs(x) - w) * .9)
            fr = y < -.4; lp = np.exp(-((q - .03) / .03) ** 2) * fr * .55; c = c * (1 - lp[:, None]) + hexl(mixh(L['skin'], '#b8443c', .6)) * lp[:, None]; ins = (sstep(.012, -.012, q) * fr)[:, None]; c = c * (1 - ins) + hexl('#4f1516') * ins
        if fade:
            h = hairline(P, L); side = sstep(-.42, .5, z); a = sstep(-.02, .05, h) * np.where(np.abs(x) > .55, side, 1) * np.where(y > .2, sstep(-.62, .1, z), 1); a = a * (.97 if L['style'] != 'balding' else .6); g = .5 + .5 * fbm(P, 24, 1); a = np.clip(a * (1.0 + .12 * (g - .5)), 0, 1); c = c * (1 - a[:, None]) + hexl(L['hair']) * a[:, None]
        if L.get('stubble'): a = sstep(-.35, -.6, z) * (y < .3) * sstep(.0, .25, np.abs(z + .5) + np.abs(x) * .8 - .12) * .4; c = c * (1 - a[:, None]) + hexl(L['hair']) * a[:, None]
        return c
    paint(o, col); out = [o] + brows + ob + eye(-1, L, el_, gz, None) + eye(1, L, er_, gz, None)
    lidm = mat('lid' + name, mixh(L['skin'], L['dark'], .1), .45, .35, L['skin'], .06, .2)
    for q in out:
        if q.name.startswith('lid'): q.data.materials.clear(); q.data.materials.append(lidm)
    if L.get('tash'): t = mat('hair' + L['hair'], L['hair'], .5, bump=[(24, .5)]); out += [tube('ta', [(0, -.99, -.36), (s * .16, -.95, -.37), (s * .33, -.83, -.41)], [.06, .062, .012], t) for s in (-1, 1)]
    if L.get('beard'):
        b = Field((-1.1, -1.15, -1.25), (1.1, .4, -.1), .03); hf = b.ell((0, -.1, -.3), (.9, .82, .68)); hf = smin(hf, b.ell((0, -.46, -.8), (.36, .3, .24)), .25); r_ = -(b.z + .22 + .34 * np.clip(1 - np.abs(b.x) / .62, 0, 1)); cut = np.maximum(hf, -r_ * 1.0); cut = np.maximum(cut, b.y - .15); cut = -smin(-cut, b.ell((0, -.95, -.5), (.27, .5, .1)), .05); b.d = (cut - .03 + .02 * np.sin(b.x * 21 + 2 * np.sin(b.z * 9)) * np.sin(b.z * 17)).astype(np.float32); out.append(b.mesh('beard', mat('hair' + L['hair'], L['hair'], .6, .3, '#ffffff', .05, bump=[(16, .6)]), smooth=2)); t = mat('hair' + L['hair'], L['hair']); out += [tube('ta', [(0, -1.0, -.35), (s * .17, -.96, -.37), (s * .36, -.82, -.45)], [.07, .075, .02], t) for s in (-1, 1)]
    if L.get('glasses'): out += glasses(L, f)
    if hair: out += hairdo(name, L, f, hat)
    drop_head(out); return out, f
def drop_head(objs):
    for q in objs:
        if q.parent is None and q.location.z > -40: q.location.z += HZ
def glasses(L, f):
    gm = mat('frame', '#f4e9ef', .12, .1, coat=1) if L['glasses'] == 'clear' else mat('frameg', '#f0c35a', .2, metal=.7, coat=.6); o = []
    for s in (-1, 1): c = (s * .385, -1.02, .0); a = np.linspace(0, TAU, 30, endpoint=False); o.append(tube('gl', [(c[0] + .325 * math.cos(q), c[1] + .07 * (math.cos(q) * s) ** 1 * 1.0 + .02, c[2] + .325 * math.sin(q)) for q in a], .026, gm, 12, 5, closed=True)); o.append(tube('tm', [(s * .72, -.93, .06), (s * .93, -.55, .04), (s * 1.0, .0, .02)], .022, gm))
    o.append(tube('br', [(-.075, -1.04, .06), (0, -1.09, .09), (.075, -1.04, .06)], .024, gm)); return o

# ------------------------------------------------------------------ hair
def M_hair(L): return mat('hair' + L['hair'], L['hair'], .42, .1, mixh(L['hair'], '#8a5a3a', .4), .03, .3, .25, mottle=[(mixh(L['hair'], '#7a4a30' if L['hair'] < '#9' else '#ffffff', .3), 5, .6)])
def scalp(L, ridges=None, res=.028, th=.055, extra=None):
    f = Field((-1.2, -1.15, -.95), (1.2, 1.25, 1.25), res); d = f.ell((0, .06, .14), (.98 + th, .96 + th, .92 + th)); P = np.stack([f.x, f.y, f.z], -1); h = hairline(P, L)
    if ridges is not None: d = d + ridges(f.x, f.y, f.z)
    d = np.maximum(d, -h * .8 + .0); d = np.maximum(d, -(f.z + .72 + .3 * np.clip(-f.y, 0, 1))); f.d = d.astype(np.float32); return f
def curls(name, c, R, n, r, m, seed=1, sq=(1, 1, 1), keep=None):
    """an afro puff: many springy little curls on a ball"""
    rn = random.Random(seed); P = []
    for i in range(3):
        k = 5.2 + i * .7
        P.append(orb(f'{name}c{i}', r * .74, lambda N, k=k, i=i: r * (.17 * np.sin(N[:, 0] * k * .8 + i) * np.sin(N[:, 1] * k * .8 + 2 * i) * np.sin(N[:, 2] * k * .8 + 1)), None, m, 24, 34))
    out = [ball(name, R * .93, m, 40, 28, sq)]; out[0].location = c
    for i in range(n):
        z = 1 - 2 * (i + .5) / n; a = i * 2.39996; q = math.sqrt(1 - z * z); v = Vector((q * math.cos(a) * sq[0], q * math.sin(a) * sq[1], z * sq[2])) * R; p = Vector(c) + v
        if keep and not keep(p): continue
        o = copy(P[i % 3], p, (rn.random() * 6, rn.random() * 6, rn.random() * 6), rn.uniform(.78, 1.22)); out.append(o)
    for p in P: p.hide_render = True; p.location = (0, 0, -50)
    return out
def bowtie(c, s, col, rot=(0, 0, 0), tails=True):
    m = mat('bow' + col, col, .45, .25, col, .05, .25, .2, sheen=.3); f = Field((-1.15, -.42, -.9), (1.15, .42, .75), .03)
    for d in (-1, 1):
        l = f.ell((d * .56, 0, .06), (.52, .26, .46), Euler((0, d * -.2, 0))); f.add(l, .02)
    pinch = .16 * np.exp(-(f.x / .2) ** 2); f.d = f.d + pinch.astype(np.float32); [f.cut(f.ell((d * .78, -.3, .09), (.26, .16, .24)), .12) for d in (-1, 1)]; f.add(f.ell((0, -.04, .03), (.17, .2, .2)), .02)
    if tails: [f.add(np.maximum(f.path([(d * .08, .04, -.05), (d * .3, .06, -.42), (d * .42, .02, -.75)], [.1, .17, .2]), np.abs(f.y - .05) - .05), .03) for d in (-1, 1)]
    f.d += (.012 * np.sin(np.arctan2(f.z, np.abs(f.x)) * 14) * np.clip(1 - np.abs(np.abs(f.x) - .4) * 2, 0, 1)).astype(np.float32); o = f.mesh('bow', m, smooth=3); return put(o, c, rot, s)
def braid(P0, m, n=9, r=.17, bow=None):
    """plait hanging from P0 (list of points), made of interlocking lobes"""
    S = spline(P0, 12); out = []; L = len(S); 
    for i in range(n * 2):
        t = i / (n * 2); k = int(t * (L - 2)); p = Vector(S[k]); d = (Vector(S[k + 1]) - p).normalized(); sd = 1 if i % 2 else -1; q = r * (1 - .35 * t); u = Vector((1, 0, 0)); o = ball('br', 1, m, 20, 14, (q * .62, q * .6, q * 1.0)); o.location = p + u * sd * q * .42; o.rotation_euler = (0, sd * .62 + math.atan2(d.x, -d.z) * 1.0, 0); out.append(o)
    e = Vector(S[-1])
    if bow: out.append(bowtie(tuple(e + Vector((0, -.1, .02))), .24, bow))
    out.append(put(ball('tl', 1, m, 20, 14, (r * .55, r * .5, r * 1.0)), tuple(e - Vector((0, 0, r * .9))))); return out
def hairdo(name, L, f, hat=None):
    m = M_hair(L); st = L['style']; o = []
    if st in ('puffs', 'braids'):
        px, pz = (.98, .52) if st == 'puffs' else (.92, .6)
        def rid(x, y, z):
            ax = np.abs(x); u = np.arctan2(z - pz + .0, -(y + .05)); dist = np.sqrt((ax - px) ** 2 + (y - .1) ** 2 + (z - pz) ** 2); return -.03 * np.abs(np.cos(u * 7.5)) * sstep(.1, .5, dist) + .05 * np.exp(-(x / .035) ** 2)
        o.append(scalp(L, rid).mesh('scalp', m, smooth=2))
        for s in (-1, 1):
            if st == 'puffs': o += curls(f'pf{s}', (s * 1.17, .16, .58), .5, 260, .115, m, 3 + s); o.append(bowtie((s * .86, -.62, .74), .46, L['bow'], (0, s * -.5, s * .35)))
            else: o += curls(f'pf{s}', (s * .84, .12, .98), .36, 120, .1, m, 5 + s); o.append(bowtie((s * .74, -.5, 1.0), .44, L['bow'], (0, s * -.5, s * .4))); o += braid([(s * .98, .02, -.3), (s * 1.1, -.12, -.8), (s * 1.08, -.3, -1.4), (s * 1.0, -.42, -1.95)], m, 8, .24, L['bow'])
    elif st == 'fade':
        rn = random.Random(5); P = []
        for i in range(4): q = [(.075 * math.cos(t * 2.3), .075 * math.sin(t * 2.3), (t / 5 - .5) * .13) for t in np.linspace(0, 5, 13)]; P.append(tube(f'cc{i}', q, .043, m, 8, 3))
        n = 620
        for i in range(n):
            z = 1 - 1.15 * (i + .5) / n; a = i * 2.39996; q = math.sqrt(max(0, 1 - z * z)); p = np.array((.98 * q * math.cos(a), .06 + .96 * q * math.sin(a), .14 + .92 * z)); h = float(hairline(p, L)); 
            if h < .02 or p[2] < .6 + (.0 if p[1] < 0 else -.1): continue
            k = .985 + rn.uniform(0, .05) + .13 * float(sstep(.5, .95, p[2])); c = np.array((0, .06, .14)); v = c + (p - c) * k; o.append(copy(P[i % 4], tuple(v), (rn.random() * 6, rn.random() * 6, rn.random() * 6), rn.uniform(.85, 1.25)))
        for p in P: p.hide_render = True; p.location = (0, 0, -50)
    elif st == 'short':
        g = scalp(L, lambda x, y, z: -.05 * np.abs(np.sin(x * 6 + 2 * np.sin(y * 3) + z * 2)) - .07 * sstep(.3, .9, z), th=.06); o.append(g.mesh('scalp', m, smooth=1)); g = Field((-.95, -1.2, .4), (.95, .2, 1.4), .03); [g.add(g.path([(-.5 + i * .2, -.2, 1.02), (-.35 + i * .2, -.72, .98 - .02 * i), (-.12 + i * .19, -.93, .74 - .02 * i)], [.17, .17, .05]), .06) for i in range(6)]; o.append(g.mesh('fr', m, smooth=2))
    elif st == 'balding': 
        for s in (-1, 1): g = curls(f'gd{s}', (s * .9, .3, .12), .32, 110, .085, m, 4, (.5, 1.35, 1.1)); o += g
    elif st == 'bun': o.append(scalp(L, lambda x, y, z: -.03 * np.abs(np.sin(np.arctan2(x, z - .2) * 13 + 0 * y)), th=.07).mesh('scalp', m, smooth=2)); o += curls('bn', (0, .25, 1.3), .4, 170, .1, m, 4, (1.15, 1, .85))
    elif st == 'updo':
        o.append(scalp(L, lambda x, y, z: -.035 * np.abs(np.sin(np.arctan2(x - .35, z) * 11)), th=.09).mesh('scalp', m, smooth=2)); g = Field((-1.0, -1.25, .1), (1.0, .2, 1.3), .03); [g.add(g.path([(.35, -.35, 1.05), (.35 - .28 * i, -.82, .92 - .05 * i), (-.05 - .3 * i, -.86 + .1 * i, .66 - .13 * i), (-.3 - .28 * i, -.6 + .2 * i, .34 - .1 * i)], [.12, .16, .13, .04]), .05) for i in range(3)]; g.add(g.path([(.35, -.35, 1.05), (.7, -.68, .8), (.9, -.45, .35)], [.12, .16, .05]), .05); o.append(g.mesh('fr', m, smooth=2)); s = orb('bn', .42, lambda N: -.04 * np.abs(np.sin(np.arctan2(N[:, 1], N[:, 0]) * 2 + 9 * N[:, 2])), None, m, sc=(1.1, 1, .9)); s.location = (0, .3, 1.28); o.append(s)
    elif st == 'pigtails':
        o.append(scalp(L, lambda x, y, z: -.025 * np.abs(np.cos(np.arctan2(z - .3, -(y + .05)) * 9)) + .05 * np.exp(-(x / .03) ** 2), th=.07).mesh('scalp', m, smooth=2)); g = Field((-.9, -1.25, .3), (.9, 0, 1.2), .028); [g.add(g.path([(-.6 + .2 * i, -.55, .98), (-.56 + .19 * i, -.9, .72), (-.54 + .18 * i, -.98, .46 + .04 * abs(i - 3))], [.12, .13, .07]), .04) for i in range(7)]; o.append(g.mesh('fr', m, smooth=2))
        for s in (-1, 1): g = Field((.6, -.5, -1.3) if s > 0 else (-1.9, -.5, -1.3), (1.9, .6, .5) if s > 0 else (-.6, .6, .5), .035); g.add(g.path([(s * 1.02, .1, .12), (s * 1.38, .06, -.1), (s * 1.42, -.02, -.6), (s * 1.26, -.05, -1.05)], [.17, .29, .27, .05]), .05); g.d += (.02 * np.sin(np.arctan2(g.y, g.x - s * 1.35) * 9)).astype(np.float32); o.append(g.mesh('pt', m, smooth=2)); o.append(bowtie((s * 1.08, -.2, .16), .3, L['bow'], (0, 0, s * .4)))
    if L.get('flower'):
        fc = mat('petal', '#fff4f7', .5, .4, '#ffd0de', .06, .2); c = Vector((.78, -.62, .62)); g = [put(ball('p', 1, fc, 18, 12, (.13, .05, .09)), (.12 * math.cos(a), 0, .12 * math.sin(a)), (0, -a, 0)) for a in np.linspace(0, TAU, 6, endpoint=False)[:5]] + [ball('ce', .07, cer('#ffc93a'), 16, 10)]; e = group(g); e.location = c; e.rotation_euler = (.1, .2, .75); o += g
    if L.get('cap'):
        cm = mat('pcap', L['cap'], .7, bump=[(60, .2)]); g = Field((-1.3, -1.7, .3), (1.3, 1.3, 1.6), .035); g.d = np.maximum(g.ell((0, .06, .42), (1.1, 1.08, .92)), .52 - g.z - .1 * g.y).astype(np.float32); g.add(np.maximum(g.ell((0, -.75, .56), (.78, .82, .5)), np.abs(g.z - .6 - .16 * (g.y + .9) + .16 * g.x ** 2) - .035), .03); o.append(g.mesh('cap', cm, smooth=3)); o.append(put(prism('bd', soft_out(star_out(.17, .55), 3, .2), .05, .02, cer('#ffd24a')), (0, -.98, .92), (pi / 2 + .25, 0, 0)))
    return o

# ------------------------------------------------------------------ hats (worn by Chloe and Micah)
def hat(kind, L):
    c0 = {'chef': '#ffffff', 'beret': '#e8455f', 'bandana': '#ffcf5a', 'cap': '#5fbf9a', 'berryhat': '#ee2f45', 'party': '#8f7af0', 'santa': '#d8283a'}[kind]; m = mat('hat' + kind, c0, .75, .25, c0, .06, sheen=.25, bump=[(7, .12), (70, .12)]); o = []; T = Matrix.Rotation(-.1, 4, 'X')
    if kind == 'chef':
        f = Field((-1.2, -1.2, .7), (1.2, 1.25, 2.6), .035); 
        for i in range(9): a = i * TAU / 9; f.add(f.ell((.56 * math.cos(a), .08 + .56 * math.sin(a), 1.78 + .05 * math.sin(i * 2)), (.42, .42, .38)), .1)
        f.add(f.ell((0, .08, 1.95), (.72, .72, .42)), .12); f.add(f.path([(0, .06, 1.2), (0, .08, 1.7)], [.66, .6]), .1); f.d += (.012 * np.sin(np.arctan2(f.y - .08, f.x) * 18) * np.clip((1.75 - f.z) * 3, 0, 1)).astype(np.float32); f.d = np.maximum(f.d, 1.02 - f.z).astype(np.float32); o.append(f.mesh('ch', m, smooth=4)); b = lathe('bd', spline([(.72, .84), (.78, .86), (.78, 1.24), (.72, 1.27), (.66, 1.2)], 4), mat('hatb', '#ffffff', .7, .2, '#fff', .05, bump=[(60, .1)]), 90); b.location = (0, .04, 0); o.append(b)
    elif kind == 'beret': f = Field((-1.3, -1.2, .6), (1.3, 1.3, 1.6), .035); f.d = f.ell((.12, .06, 1.12), (1.02, .98, .3), Euler((0, .16, 0))).astype(np.float32); f.add(f.path([(.2, .06, 1.38), (.24, .06, 1.56)], .05), .06); o.append(f.mesh('b', m, smooth=3))
    elif kind == 'bandana':
        g = scalp(L, None, .03, .12); g.d = np.maximum(g.d, .62 - g.z - .2 * np.clip(g.y, -1, .3)).astype(np.float32); q = g.mesh('b', vm('band', .75, .2, .05, 0, bump=[(60, .15)]), smooth=2); paint(q, lambda P: np.where((((P[:, 0] * 3.2 + np.floor(P[:, 2] * 3.6) * .5) % 1 - .5) ** 2 + ((P[:, 2] * 3.6) % 1 - .5) ** 2 < .035)[:, None], hexl('#ffffff'), hexl(c0))); o.append(q); o.append(bowtie((.62, -.62, .98), .34, c0, (0, .7, .6)))
    elif kind == 'cap': g = Field((-1.3, -1.9, .3), (1.3, 1.3, 1.7), .035); g.d = np.maximum(g.ell((0, .06, .42), (1.12, 1.1, .98)), .6 - g.z - .1 * g.y).astype(np.float32); g.add(np.maximum(g.ell((0, -.8, .62), (.76, .95, .5)), np.abs(g.z - .66 - .14 * (g.y + .9) + .18 * g.x ** 2) - .04), .03); o.append(g.mesh('c', m, smooth=3)); o.append(put(ball('bt', .07, m), (0, .06, 1.41))); o.append(put(prism('h', soft_out(star_out(.2, .55), 3, .2), .05, .02, cer('#ffffff')), (0, -1.0, 1.0), (pi / 2 + .3, 0, 0)))
    elif kind == 'berryhat':
        q = orb('b', 1, None, None, mat('hatberry', c0, .4, .3, '#ff6a7a', .08, .5), 60, 90, (.8, .78, .72)); q.location = (0, .06, 1.22); warp(q, lambda P: P * np.stack([1 + 0 * P[:, 0], 1 + 0 * P[:, 0], np.where(P[:, 2] < 0, .5, 1)], -1)); o.append(q); sd = mat('sbs', '#ffd86a', .4); o += [put(ball('s', .045, sd, 12, 8, (.7, .6, 1.3)), (.8 * math.cos(a) * math.cos(t), .06 + .78 * math.sin(a) * math.cos(t), 1.22 + .72 * math.sin(t)), (0, 0, a)) for a, t in [(i * 2.4, .15 + .25 * (i % 4)) for i in range(26)]]; o += [put(leaf('l', .55, .17, M_leaf(), .15, .42), (0, .06, 1.9), (0, 0, i * TAU / 7)) for i in range(7)]; o.append(tube('st', [(0, .06, 1.88), (.02, .06, 2.1), (.1, .06, 2.26)], [.06, .05, .07], M_leaf()))
    elif kind == 'party': q = lathe('p', [(.62, .9), (.02, 2.25)], None, 80); q.data.materials.append(vm('party', .4, .2, .05, .4)); q.location = (0, .04, 0); bm = bmesh.new(); bm.from_mesh(q.data); bmesh.ops.subdivide_edges(bm, edges=[e for e in bm.edges if abs(e.verts[0].co.z - e.verts[1].co.z) > .5], cuts=60); bm.to_mesh(q.data); bm.free(); paint(q, lambda P: cmix('#8f7af0', '#ffd45a', (((P[:, 2] * 2.6 + np.arctan2(P[:, 1], P[:, 0]) / TAU) % 1) > .5) * 1.)); o.append(q); o += curls('pp', (0, .04, 2.28), .15, 50, .05, mat('pom', '#ff7fb0', .7), 2); o += [put(ball('b', .085, mat('pom2', '#ffffff', .7), 14, 10), (.62 * math.cos(a), .04 + .62 * math.sin(a), .92)) for a in np.linspace(0, TAU, 22, endpoint=False)]
    elif kind == 'santa': f = Field((-1.2, -1.2, .6), (1.6, 1.3, 2.3), .035); f.d = f.path([(0, .06, 1.0), (.1, .08, 1.45), (.42, .08, 1.82), (.86, .02, 1.7), (1.12, -.06, 1.3)], [.78, .6, .36, .2, .1], .06).astype(np.float32); f.d = np.maximum(f.d, .9 - f.z + 0 * f.x).astype(np.float32); f.d = np.where(f.z < .9, 1, f.d).astype(np.float32); o.append(f.mesh('s', m, smooth=3)); w = mat('fur', '#ffffff', .95, .3, '#fff', .08, bump=[(18, .9, 4)]); o.append(tube('fr', [(.8 * math.cos(a), .06 + .8 * math.sin(a), .94) for a in np.linspace(0, TAU, 30, endpoint=False)], .17, w, 16, 5, closed=True)); o.append(put(ball('pm', .2, w), (1.15, -.08, 1.18)))
    if kind == 'chef':
        for q in o: bpy.context.view_layer.update(); q.matrix_world = Matrix.Translation((0, 0, .9)) @ Matrix.Scale(.91, 4) @ Matrix.Translation((0, 0, -.9)) @ q.matrix_world
    drop_head(o); return o


# ------------------------------------------------------------------ hands, arms, clothes
def handmesh(kind, L, th=1):
    """wrist at 0, fingers along +z, palm toward -y, thumb on the th side"""
    f = Field((-.5, -.42, -.14), (.5, .36, .82), .018)
    if kind == 'open':
        f.d = f.ell((0, 0, .2), (.185, .095, .2)).astype(np.float32)
        for i, (x, l) in enumerate(((-.135, .2), (-.045, .26), (.045, .26), (.135, .2))): x *= -th * -1; f.add(f.path([(x, 0, .3), (x * 1.5, -.02, .38 + l * .5), (x * 1.85, -.05, .38 + l)], [.062, .06, .052]), .04)
        f.add(f.path([(th * .1, -.02, .1), (th * .26, -.05, .22), (th * .33, -.07, .36)], [.075, .066, .055]), .06)
    else:
        f.d = f.ell((0, 0, .19), (.19, .17, .19)).astype(np.float32)
        for i in range(4): z = .07 + i * .078; f.add(f.path([(-th * .15, -.03, z), (-th * .05, -.17, z), (th * .1, -.17, z)], [.052, .058, .05]), .025)
        if kind == 'thumb': f.add(f.path([(th * .02, -.05, .32), (th * .0, -.06, .48), (-th * .03, -.03, .6)], [.085, .072, .062]), .05)
        elif kind == 'point': f.add(f.path([(-th * .02, -.12, .32), (-th * .0, -.13, .5), (0, -.12, .66)], [.062, .058, .05]), .03)
        else: f.add(f.path([(th * .13, -.05, .16), (th * .1, -.2, .24), (0, -.22, .27)], [.07, .062, .052]), .03)
    f.add(f.path([(0, 0, -.12), (0, 0, .1)], [.105, .12]), .06); o = f.mesh('hand', vm('skin', .42, .4, .07, .22, .3), smooth=2); paint(o, lambda P: cmix(L['skin'], mixh(L['skin'], L['dark'], .5), .35 * sstep(.0, .12, P[:, 1]) + .1)); return o
def zto(d, roll=0.):
    d = Vector(d).normalized(); return (Vector((0, 0, 1)).rotation_difference(d).to_matrix().to_4x4()) @ Matrix.Rotation(roll, 4, 'Z')
def arm(L, side, E, W_, hand='fist', roll=0., hdir=None, sleeve='long'):
    S = (side * .47, .02, -1.5); top = vm('topc' + L['top'], .85, .15, .05, 0, bump=[(5, .2), (70, .1)]); o = []
    def tc(P): return topcol(L, P)
    E, W_ = Vector(E), Vector(W_)
    if sleeve == 'long': t = tube('slv', [S, E, tuple(W_)], [.215, .185, .15], top, 28, 14); o.append(t); d = (W_ - E).normalized(); c = tube('cuff', [tuple(W_ - d * .06), tuple(W_ + d * .05)], .165, vm('topd' + L['top'], .85, .1, .05, 0), 28, 4); paint(c, lambda P: hexl(mixh(L['top'], '#8a5a50' if L['top'] < '#c' else L['trim'], .16))); o.append(c)
    else: m = Vector(S).lerp(E, .72); t = tube('slv', [S, tuple(Vector(S).lerp(E, .4)), tuple(m)], [.215, .225, .23], top, 28, 10); o.append(t); a = tube('fa', [tuple(Vector(S).lerp(E, .4)), tuple(E), tuple(W_)], [.15, .14, .11], vm('skin', .42, .4, .07, .22, .3), 26, 14); paint(a, lambda P: hexl(mixh(L['skin'], L['dark'], .18))); o.append(a)
    paint(o[0], tc); h = handmesh(hand, L, -side); h.matrix_world = Matrix.Translation(W_) @ zto(hdir if hdir else (W_ - E), roll) @ Matrix.Scale(1.12, 4); o.append(h); return o
def topcol(L, P):
    c = np.tile(hexl(L['top']), (len(P), 1)); n = fbm(P, 3, 2)[:, None]; c = c * (1 + .04 * n)
    if L.get('stripes'): q = (np.sin(P[:, 2] * 19 + 1) > .1)[:, None]; c = np.where(q, hexl(L['stripes']), c)
    return c
def legs(L):
    o = []; jm = mat('jean' + L['legs'], L['legs'], .85, .1, L['legs'], .04, bump=[(50, .25), (5, .15)]); f = Field((-.75, -.55, -3.95), (.75, .55, -2.2), .035); f.d = f.ell((0, .02, -2.6), (.5, .37, .36)).astype(np.float32); [f.add(f.path([(s * .25, .02, -2.7), (s * .27, .0, -3.25), (s * .28, .03, -3.72)], [.25, .215, .19]), .08) for s in (-1, 1)]; o.append(f.mesh('leg', jm, smooth=3)); cf = mat('cuff' + L['legs'], mixh(L['legs'], '#ffffff', .45), .85)
    for s in (-1, 1):
        o.append(tube('cf', [(s * .28, .03, -3.7), (s * .28, .03, -3.6)], .205, cf, 28, 3)); g = Field((s * .3 - .36, -.72, -4.1), (s * .3 + .36, .4, -3.55), .022); g.d = g.ell((s * .3, -.12, -3.86), (.225, .4, .17)).astype(np.float32); g.add(g.ell((s * .29, .07, -3.76), (.19, .2, .16)), .08); g.d = np.maximum(g.d, -3.98 - g.z).astype(np.float32); sh = g.mesh('shoe', vm('shoe', .4, .2, .05, .4, .15), smooth=2); paint(sh, lambda P: np.where((P[:, 1] < -.36)[:, None], hexl(mixh(L['shoe'], '#ffffff', .6)), np.where((np.abs(P[:, 2] + 3.86) < .035)[:, None], hexl(L.get('apron') or L['top']), hexl(L['shoe']))))
        o.append(sh); b = slab('sole', lambda t: .235 + .17 * np.abs(np.sin(t)) ** 1.6, .1, .045, None, None, mat('sole', '#ffffff', .5, .2)); b.location = (s * .3, -.12, -4.05); o.append(b); o += [tube('lc', [(s * .3 - .09, -.3 - i * .075, -3.69 - i * .03), (s * .3, -.31 - i * .075, -3.675 - i * .03), (s * .3 + .09, -.3 - i * .075, -3.69 - i * .03)], .02, mat('lace', '#ffffff', .6), 8, 3) for i in range(3)]
    return o
def torso(L):
    f = Field((-.85, -.6, -2.75), (.85, .6, -.75), .032); f.d = f.ell((0, .0, -1.95), (.5, .37, .74)).astype(np.float32); f.add(f.path([(-.4, .02, -1.5), (.4, .02, -1.5)], .215), .16); f.add(f.path([(0, .04, -1.2), (0, .04, -1.5)], [.24, .3]), .12); f.d = np.maximum(f.d, f.z + 1.2 - .1 * f.y).astype(np.float32); o = [f.mesh('top', vm('topc' + L['top'], .85, .15, .05, 0, bump=[(5, .2), (70, .1)]), smooth=3)]; paint(o[0], lambda P: topcol(L, P)); n = tube('neck', [(0, .06, -.7), (0, .04, -1.35)], [.2, .22], vm('skin', .42, .4, .07, .22, .3), 30, 6); paint(n, lambda P: hexl(mixh(L['skin'], L['dark'], .45))); o.append(n)
    cl = mat('collar' + L['top'], mixh(L['top'], '#ffffff', .3) if not L.get('stripes') else L['stripes'], .85, .1)
    if L.get('hood'): h = Field((-.8, -.6, -1.75), (.8, .75, -.75), .03); h.d = h.path([(-.12, -.36, -1.5), (-.42, -.18, -1.25), (-.4, .3, -1.12), (0, .48, -1.12), (.4, .3, -1.12), (.42, -.18, -1.25), (.12, -.36, -1.5)], .15).astype(np.float32); q = h.mesh('hood', vm('topc' + L['top'], .85, .15, .05, 0), smooth=3); paint(q, lambda P: topcol(L, P)); o.append(q); o += [tube('dsx', [(s * .13, -.45, -1.5), (s * .15, -.5, -1.75), (s * .14, -.47, -1.98)], .022, mat('lace', '#ffffff', .6), 10, 4) for s in (-1, 1)]
    else: o.append(tube('col', [(.29 * math.cos(a), .04 + .27 * math.sin(a), -1.2 - .05 * math.sin(-a)) for a in np.linspace(0, TAU, 24, endpoint=False)], .055, cl, 14, 4, closed=True))
    if L.get('trim') and not L.get('apron') and not L.get('hood'): o += [put(ball('bt', .045, cer(L['trim']), 16, 10), (0, -.37 - .02 * i, -1.55 - i * .24)) for i in range(4)]
    return o
def apron(L):
    """cloth (tinted later) and its trimmings"""
    girl = L.get('girl'); f = Field((-1.0, -.85, -3.2), (1.0, .85, -1.3), .03); k = np.clip((-1.98 - f.z) / 1.0, 0, 1.2); fl = .30 if girl else .13; a = np.arctan2(f.x, -f.y); rad = 1 + fl * k + (.05 * np.sin(a * 13) * k ** 1.5 if girl else .012 * np.sin(a * 7) * k); R = np.sqrt((f.x / .54) ** 2 + (f.y / .42) ** 2) ; top = f.ell((0, .0, -1.95), (.5, .37, .74)); body = np.where(f.z < -1.98, (R - rad) * .42, top - .035); sh = np.abs(body) - .02; sh = np.maximum(sh, (f.y - .16) if girl else (f.y - .05)); w = np.where(f.z > -1.98, .33 - .06 * np.clip((f.z + 1.98) / .5, 0, 1), 9); sh = np.maximum(sh, np.abs(f.x) - w); sh = np.maximum(sh, np.maximum(f.z + 1.5, (-2.98 if girl else -2.95) - f.z)); f.d = sh.astype(np.float32); ap = f.mesh('APRON', mat('apr' + L['apron'], L['apron'], .8, .15, L['apron'], .05, sheen=.15, bump=[(4, .15), (70, .1)]), smooth=2)
    tr = mat('trim' + L['trim'], L['trim'], .8, .1); o = [tube('band', [(.54 * 1.02 * math.sin(q), -.42 * 1.05 * math.cos(q), -1.98) for q in np.linspace(-2.6, 2.6, 26)], .06, tr, 14, 4, flat=1)]; o += [tube('strap', [(s * .25, -.36, -1.52), (s * .3, -.22, -1.27), (s * .24, .1, -1.16)], .045, tr, 12, 6) for s in (-1, 1)]; o += [bowtie((0, .5, -1.98), .42, L['apron'], (0, 0, pi))]
    pk = rbox('pkt', .54, .06, .36, .1, mat('pk' + L['trim'], mixh(L['trim'], '#ffffff', .35), .8, .1), 5); pk.location = (0, -.56 if girl else -.5, -2.42); pk.rotation_euler = (-.12 if girl else -.05, 0, 0); o.append(pk)
    if L.get('badge') == 'berry': e = group(strawberry()); e.scale = (.155,) * 3; e.location = (0, -.62, -2.4); e.rotation_euler = (-.1, .12, 0); bpy.context.view_layer.update(); o += [q for q in e.children]
    elif L.get('badge'): fb = prism('fsh', curve2([(-.16, 0), (-.06, .1), (.08, .06), (.17, .1), (.14, 0), (.17, -.1), (.08, -.06), (-.06, -.1)], 6), .05, .02, cer('#ff9a4a')); fb.rotation_euler = (pi / 2, 0, 0); fb.location = (0, -.53, -2.4); ey = ball('fe', .018, mat('ink', '#23110c'), 10, 8); ey.location = (-.08, -.59, -2.37); o += [fb, ey]
    return ap, o
HIP = lambda s: dict(E=(s * 1.02, .14, -1.98), W_=(s * .66, -.2, -2.24), hand='fist', roll=s * 1.2)
HANG = lambda s: dict(E=(s * .74, .04, -2.0), W_=(s * .82, -.12, -2.42), hand='fist', roll=s * .6)
POSE = {
 'hello': (dict(E=(-1.0, -.05, -1.68), W_=(-1.3, -.25, -1.12), hand='open', roll=0, hdir=(-.25, -.1, 1)), HIP(1), None),
 'cheer': (dict(E=(-1.0, -.0, -1.42), W_=(-1.22, -.15, -.86), hand='open', roll=0, hdir=(-.2, -.05, 1)), dict(E=(1.0, -.0, -1.42), W_=(1.22, -.15, -.86), hand='open', roll=0, hdir=(.2, -.05, 1)), None),
 'think': (dict(E=(-.78, -.2, -2.02), W_=(-.02, -.62, -2.02), hand='fist', roll=1.2), dict(E=(.78, -.35, -2.0), W_=(.5, -.86, -1.42), hand='point', roll=-.3, hdir=(-.12, -.05, 1)), 'R'),
 'taste': (HIP(-1), dict(E=(1.0, -.35, -1.85), W_=(.86, -.95, -1.28), hand='fist', roll=-.6, hdir=(-.5, -.1, .8)), 'R'),
 'encourage': (HIP(-1), dict(E=(.95, -.25, -1.95), W_=(1.05, -.72, -1.55), hand='thumb', roll=.5, hdir=(.05, -.1, 1)), None),
 'proud': (HIP(-1), dict(E=(1.0, -.15, -1.88), W_=(1.25, -.5, -1.52), hand='open', roll=0, hdir=(.35, -.75, .15)), None),
 'spoon': (dict(E=(-.98, -.1, -1.86), W_=(-1.18, -.5, -1.42), hand='fist', roll=.4, hdir=(-.1, -.2, 1)), HIP(1), None),
 'give': (dict(E=(-.85, -.2, -2.0), W_=(-.5, -.85, -1.98), hand='open', roll=0, hdir=(.45, -.8, .1)), dict(E=(.85, -.2, -2.0), W_=(.5, -.85, -1.98), hand='open', roll=0, hdir=(-.45, -.8, .1)), None),
 'pray': (dict(E=(-.76, -.2, -2.0), W_=(-.14, -.72, -1.84), hand='open', roll=-pi / 2, hdir=(.14, -.12, 1)), dict(E=(.76, -.2, -2.0), W_=(.14, -.72, -1.84), hand='open', roll=pi / 2, hdir=(-.14, -.12, 1)), None),
 'stand': (HANG(-1), HANG(1), None)}
PLATE = {'proud': (1.42, -.95, -1.38), 'give': (0, -1.3, -1.8)}
def props(pose, name):
    from dishes import plate, pancake
    if pose == 'taste': o = wspoon(); g = group(o); g.scale = (.36,) * 3; d = Vector((.92, -1.1, -1.12)) - Vector((.12, -1.16, -.62)); g.matrix_world = Matrix.Translation((.10, -1.16, -.6 + HZ)) @ d.to_track_quat('X', 'Z').to_matrix().to_4x4() @ Matrix.Scale(.38, 4); return o
    if pose == 'spoon': o = wspoon(); g = group(o); d = Vector((.12, .05, -1)); g.matrix_world = Matrix.Translation((-1.3, -.72, -.32)) @ d.to_track_quat('X', 'Y').to_matrix().to_4x4() @ Matrix.Scale(.44, 4); return o
    if pose in PLATE:
        b = set(o.name for o in bpy.context.scene.objects); plate(.62 if pose == 'give' else .5, rim=LOOK[name].get('apron') or '#ff8fb1'); o = [q for q in bpy.context.scene.objects if q.name not in b]; e = group(o); e.location = PLATE[pose]; return o
    return []
FR = ((0, 0, -.95), 4.3, 6.9); PV = 5
def psun(): pstudio(2.6, (0, 0, -1.0))
def shootp(name, objs, px=900, pts=None, feather=False, anchor=None):
    """one layer: only objs are seen, everything else still lights and shades it"""
    al = meshes(); vis = {o: o.visible_camera for o in al}
    for o in al: o.visible_camera = o in objs
    if pts is not None: h = mesh('cp', pts, [(0, 1, 2, 3)]); h.visible_camera = True; h.hide_render = False
    kit_shoot_crop(name, objs, px, h if pts is not None else None, anchor); 
    if pts is not None: bpy.data.objects.remove(h)
    for o in al: o.visible_camera = vis[o]
    j = json.load(open(f'{kit.OUT}/{name}.json')); j['feather'] = int(feather); json.dump(j, open(f'{kit.OUT}/{name}.json', 'w'))
def kit_shoot_crop(name, objs, px, rect, anchor):
    if rect is None: shoot(name, objs, view=PV, px=px, frame=FR, shadow=False, crop=True, quality=86, anchor=anchor); return
    P = pts_of([rect]); rect.hide_render = True; old = kit.pts_of; kit.pts_of = lambda o: P
    try: shoot(name, objs, view=PV, px=px, frame=FR, shadow=False, crop=True, quality=86)
    finally: kit.pts_of = old
EYES = {'shut': ('shut', 'shut', (0, 0), .02, 0), 'smile': ('smile', 'smile', (0, 0), .06, 0), 'wide': ('wide', 'wide', (0, .02), .11, 0), 'think': ('open', 'open', (.22, .3), .06, -.03), 'oops': ('open', 'open', (0, -.08), .05, .1), 'wink': ('open', 'smile', (0, 0), .04, 0)}
MOUTHS = ['open', 'oh', 'side', 'yum', 'wobble', 'smirk', 'talk', 'smile']
def zrect(x, z0, z1, y=-.95): return [(-x, y, z0), (x, y, z0), (x, y, z1), (-x, y, z1)]
def headpack(name, px=620, eyes=None, mouths=None, hats=()):
    psun(); L = LOOK[name]; o, f = head(name); shootp(f'p.{name}.head', o, px)
    keep = ('head', 'glasses')
    for h in hats:
        h_ = hat(h, L); al = [q for q in meshes() if q not in h_]; 
        for q in al: q.is_holdout = True
        shootp(f'p.{name}.h.{h}', h_ + al, px)
        for q in al: q.is_holdout = False
        for q in h_: bpy.data.objects.remove(q)
    f0 = head_field(L); part = lambda q: q.name.split('.')[0] in ('eye', 'lash', 'ls', 'lid', 'brow'); mp = lambda q: q.name.split('.')[0] in ('teeth', 'tongue', 'mline', 'dimple')
    for e in (eyes or EYES):
        for q in [q for q in meshes() if part(q)]: bpy.data.objects.remove(q)
        a, b, gz, bl, bt = EYES[e]; new_ = [brow(f0, s, L, bl, bt) for s in (-1, 1)] + eye(-1, L, a, gz) + eye(1, L, b, gz); drop_head(new_); lm = kit._mats['lid' + name]
        for q in new_:
            if q.name.startswith('lid'): q.data.materials.clear(); q.data.materials.append(lm)
        shootp(f'p.{name}.e.{e}', meshes(), px, zrect(.82, -.245 + HZ, .66 + HZ), True)
    clear(); [bpy.data.objects.remove(e) for e in list(bpy.context.scene.objects) if e.type == 'EMPTY']
    for m in (mouths or MOUTHS):
        FACE['tmp'] = ('open', 'open', (0, 0), .02, 0, m); o, f = head(name, 'tmp'); shootp(f'p.{name}.m.{m}', o, px, zrect(.62, -.9 + HZ, -.3 + HZ), True); clear(); [bpy.data.objects.remove(e) for e in list(bpy.context.scene.objects) if e.type == 'EMPTY']
def bodypack(name, poses, px=620):
    L = LOOK[name]; psun(); hd, f = head(name); base = torso(L) + legs(L); ap = None; ao = []
    if L.get('apron'): ap, ao = apron(L)
    for p in poses:
        l, r, over = POSE[p]; sl = 'short' if L.get('stripes') else 'long'; A = arm(L, -1, sleeve=sl, **l); B = arm(L, 1, sleeve=sl, **r); pr = props(p, name); front = []
        if over: front = B + (pr if p == 'taste' else [])
        body = [q for q in base + ([ap] if ap else []) + ao + A + B + pr if q not in front]; anc = (PLATE[p][0], PLATE[p][1], PLATE[p][2] + .1) if p in PLATE else None
        shootp(f'p.{name}.{p}', body, px, anchor=anc)
        if ap and name in ('chloe', 'micah'):
            m0 = ap.data.materials[0]; ap.data.materials[0] = mat('aprW', '#ffffff', .8, .1, '#ffffff', .05, bump=[(4, .15), (70, .1)]); al = [q for q in meshes() if q is not ap and q not in front and q not in hd]
            for q in al: q.is_holdout = True
            shootp(f'p.{name}.{p}.a', [ap] + al, px)
            for q in al: q.is_holdout = False
            ap.data.materials[0] = m0
        if front: shootp(f'p.{name}.{p}.o', front, px)
        for q in A + B + pr: bpy.data.objects.remove(q)
HATS = ['chef', 'beret', 'bandana', 'cap', 'berryhat', 'party', 'santa']
for _n in ('chloe', 'micah'):
    pic(f'head.{_n}')(lambda n=_n: headpack(n, hats=()))
    pic(f'hats.{_n}')(lambda n=_n: hatpack(n))
    pic(f'body1.{_n}')(lambda n=_n: bodypack(n, ['hello', 'cheer', 'think', 'encourage']))
    pic(f'body2.{_n}')(lambda n=_n: bodypack(n, ['taste', 'proud', 'spoon', 'give', 'pray']))
def hatpack(name):
    psun(); L = LOOK[name]; o, f = head(name)
    for h in HATS:
        h_ = hat(h, L); al = [q for q in meshes() if q not in h_]
        for q in al: q.is_holdout = True
        shootp(f'p.{name}.h.{h}', h_ + al, 620)
        for q in al: q.is_holdout = False
        for q in h_: bpy.data.objects.remove(q)
for _n in ('claire', 'grandma', 'grandad', 'rose', 'sam', 'mia', 'ben'):
    pic(f'guest.{_n}')(lambda n=_n: (headpack(n, 430, ['shut', 'smile', 'wide', 'oops', 'think'], ['open', 'oh', 'yum', 'wobble', 'talk', 'side']), clear(), bodypack(n, ['stand', 'cheer'], 430)))

def look(name, pose='hello', face='happy', hatk='chef', x=0.):
    L = LOOK[name]; hd, f = head(name, face); o = hd + torso(L) + legs(L)
    if L.get('apron'): ap, ao = apron(L); o += [ap] + ao
    l, r, ov = POSE[pose]; sl = 'short' if L.get('stripes') else 'long'; o += arm(L, -1, sleeve=sl, **l) + arm(L, 1, sleeve=sl, **r) + props(pose, name)
    if hatk != 'none': o += hat(hatk, L)
    bpy.context.view_layer.update(); g = group(o); g.location = (x, 0, 0); return o
@pic('test.body')
def _():
    T = os.environ.get('LOOKS', 'chloe:hello:happy:chef,micah:encourage:happy:chef,chloe:think:think:none,micah:proud:joy:cap').split(',')
    for i, t in enumerate(T): look(*t.split(':'), x=i * 4.0)
    n = len(T); [bpy.data.objects.remove(q) for q in list(bpy.context.scene.objects) if q.type == 'LIGHT']; pstudio(2.6 + .9 * (n - 1), ((n - 1) * 2.0, 0, -.9)); shoot('test.body', view=PV, px=int(os.environ.get('PX', 1500)), shadow=False)
@pic('test.heads')
def _():
    n = 0; who = os.environ.get('WHO', 'chloe,micah').split(','); faces = os.environ.get('FACES', 'happy').split(','); hats = os.environ.get('HATS', 'none').split(',')
    for w in who:
        for fc in faces:
            for h in hats:
                o, f = head(w, fc)
                if h != 'none': o += hat(h, LOOK[w])
                g = group(o); g.location = ((n % 4) * 3.5, 0, -(n // 4) * 3.8); n += 1
    cs = min(n, 4); pstudio(2.4, ((cs - 1) * 1.75, 0, -(n // 4.01) * 1.9)); shoot('test.heads', view=6, px=int(os.environ.get('PX', 1100)), shadow=False)
