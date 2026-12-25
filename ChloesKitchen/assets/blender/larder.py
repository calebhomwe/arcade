"""Dairy, eggs, larder, bread, dough, meat."""
from kit import *
import kit
from food import W, PK, group, leaf, M_leaf, M_stem, shred_heap, chunks, strawberry, turn, lie
pic = kit.pic

def glass(key='glass', tint='#e4f6fa', a0=.07, a1=.8, rough=.03, power=2.2, back='#e3f1f4', clear=.55):
    """cheap clean glass: clear in the middle, bright at the edges; its far side is a pale solid so the cut-out has clean edges"""
    if key in kit._mats: return kit._mats[key]
    m = bpy.data.materials.new(key); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); N = nt.nodes.new; L = nt.links.new
    o = N('ShaderNodeOutputMaterial'); mx = N('ShaderNodeMixShader'); t = N('ShaderNodeBsdfTransparent'); t.inputs[0].default_value = lin(mixh(tint, '#ffffff', clear)); p = N('ShaderNodeBsdfPrincipled'); p.inputs['Base Color'].default_value = lin(tint); p.inputs['Roughness'].default_value = rough; p.inputs['Coat Weight'].default_value = 1; p.inputs['Coat Roughness'].default_value = .02
    w = N('ShaderNodeLayerWeight'); w.inputs[0].default_value = .5; pw = N('ShaderNodeMath'); pw.operation = 'POWER'; pw.inputs[1].default_value = power; mr = N('ShaderNodeMapRange'); mr.inputs[3].default_value = a0; mr.inputs[4].default_value = a1
    L(w.outputs['Facing'], pw.inputs[0]); L(pw.outputs[0], mr.inputs[0]); L(mr.outputs[0], mx.inputs[0]); L(t.outputs[0], mx.inputs[1]); L(p.outputs[0], mx.inputs[2])
    if back:
        ge = N('ShaderNodeNewGeometry'); m2 = N('ShaderNodeMixShader'); d = N('ShaderNodeBsdfPrincipled'); d.inputs['Base Color'].default_value = lin(back); d.inputs['Roughness'].default_value = .3; d.inputs['Emission Color'].default_value = lin(back); d.inputs['Emission Strength'].default_value = .25; L(ge.outputs['Backfacing'], m2.inputs[0]); L(mx.outputs[0], m2.inputs[1]); L(d.outputs[0], m2.inputs[2]); L(m2.outputs[0], o.inputs[0])
    else: L(mx.outputs[0], o.inputs[0])
    kit._mats[key] = m; return m
def steel(key='steel', col='#ffffff', rough=.24): return mat(key, col, rough, metal=.38, coat=.8, coat_r=.07, spec=.9)
def cer(col, key=None, rough=.24): return mat(key or 'cer' + col, col, rough, .15, col, .05, .8, .06)
def ring_band(name, r, z0, z1, m, t=.012, seg=72): return lathe(name, [(r, z0), (r + t, z0 + .01), (r + t, z1 - .01), (r, z1)], m, seg)
def label(r, z0, z1, a, m, t=.016, n=26, fn=None):
    """a paper label wrapped round a jar, centred on the front (-y)"""
    V = []; q = 9
    for i in range(n): 
        f = -pi / 2 + (i / (n - 1) - .5) * 2 * a
        for j in range(q): z = z0 + (z1 - z0) * j / (q - 1); k = (fn(z) if fn else r) + t; V.append((k * math.cos(f), k * math.sin(f), z))
    return mesh('label', V, [(i * q + j, (i + 1) * q + j, (i + 1) * q + j + 1, i * q + j + 1) for i in range(n - 1) for j in range(q - 1)], m)
def heart_out(s=1, n=46): 
    P = []
    for i in range(n): t = TAU * i / n; P.append((s * .062 * 16 * math.sin(t) ** 3, s * .062 * (13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t))))
    return P[::-1]
def star_out(s=1, k=.52, n=5, rnd=.0, a0=pi / 2): return [(s * (1 if i % 2 == 0 else k) * math.cos(a0 + i * pi / n), s * (1 if i % 2 == 0 else k) * math.sin(a0 + i * pi / n)) for i in range(2 * n)]
def soft_out(P, n=6, k=.35):
    """rounds the corners of an outline"""
    Q = []; m = len(P)
    for i in range(m):
        a = np.array(P[i - 1]); b = np.array(P[i]); c = np.array(P[(i + 1) % m]); p = b + (a - b) * k; q = b + (c - b) * k
        for j in range(n + 1): t = j / n; Q.append(tuple((1 - t) ** 2 * p + 2 * t * (1 - t) * b + t * t * q))
    return Q
def emblem(o, r, z, s=1., up=.02):
    """stands a flat thing up on the front of a jar"""
    return put(o, (0, -r - up, z), (pi / 2, 0, 0), s)
def spoonful(col, r=.3, key='sp'): pass
def bowlful(R, H, m, z=.0, seg=80, inside=None, foot=.45, lip=.05):
    """a simple round bowl, open on top. returns object; rim height = H"""
    p = [(0, 0), (R * foot, 0), (R * foot, .05 * H), (R * .78, H * .34), (R * .95, H * .72), (R, H - .02), (R - lip * .4, H + .012), (R - lip, H - .02), (R * .9 - lip, H * .7), (R * .72 - lip, H * .36), (R * .3, H * .13), (0, H * .12)]
    return put(lathe('bowl', [tuple(q) for q in spline(p, 5)], m, seg), (0, 0, z))

# ------------------------------------------------------------------ cheese and butter
def M_cheese(): return mat('chs', '#ffbf35', .34, .5, '#ffd86a', .14, .4, .15, mottle=[('#ffd158', 1.8, .6)])
def cheese_block(w, d, h, holes, res=.028, r=.07, wedge=False):
    f = Field((-w / 2 - .1, -d / 2 - .1, -.1), (w / 2 + .1, d / 2 + .1, h + .1), res); b = f.box((0, 0, h / 2), (w / 2, d / 2, h / 2), r)
    if wedge:
        n = np.array((d, w)) / math.hypot(w, d); cut = (f.x * n[0] * -1 + f.y * n[1]) - .02 ; b = -smin(-b, -cut, .1)
    f.d = b.astype(np.float32)
    for c, q in holes: f.cut(f.ell(c, (q, q, q * .92)), .045)
    return f.mesh('chs', M_cheese(), smooth=4)
@pic('cheese')
def _():
    studio(1.4); rn = random.Random(5); H = [((-.2, -.95, .6), .24), ((.62, -.95, .34), .17), ((-.85, -.9, .3), .15), ((.35, -.95, .86), .13), ((.1, -.98, .2), .11), ((-.55, -.2, 1.12), .2), ((.5, -.5, 1.14), .24), ((.1, .12, 1.14), .14), ((1.0, -.8, .8), .12), ((-1.0, -.7, .85), .12)]
    o = cheese_block(2.6, 1.9, 1.12, H, wedge=True); put(o, rot=(0, 0, .25)); shoot('cheese', **PK(360))
@pic('cheese.whole')
def _():
    studio(1.8); rn = random.Random(8); H = []
    for i in range(16): H.append(((rn.uniform(-1.75, 1.75), rn.uniform(-.75, .75), .98 + rn.uniform(-.05, .1)), rn.uniform(.1, .24)))
    for i in range(9): H.append(((rn.uniform(-1.8, 1.8), -.98, rn.uniform(.2, .8)), rn.uniform(.08, .18)))
    cheese_block(3.9, 1.9, .96, H, .034, .1); shoot('cheese.whole', **W(760))
@pic('cheese.slice')
def _():
    studio(1.1); f = Field((-1.2, -1.2, -.1), (1.2, 1.2, .3), .02); f.d = f.box((0, 0, .09), (1.02, 1.02, .085), .05).astype(np.float32)
    for x, y, r in ((-.5, .45, .2), (.35, .55, .12), (.55, -.3, .24), (-.25, -.4, .15), (.05, .1, .1), (-.75, -.7, .12)): f.cut(f.cap((x, y, -1), (x, y, 1), r), .03)
    f.mesh('c', M_cheese(), smooth=3); shoot('cheese.slice', **W(380))
@pic('cheese.grated')
def _(): studio(1.1); shred_heap('chg', '#ffc23a', '#ffe07a', 210, w=.055, seed=3); shoot('cheese.grated', **W(480))
def M_butter(): return mat('but', '#ffe07a', .32, .6, '#fff0a8', .16, .5, .12, mottle=[('#ffeb9e', 1.5, .6)])
@pic('butter')
def _():
    studio(1.5); c = cer('#ff9dbb'); d = rbox('dish', 3.2, 2.0, .16, .08, c, 5, 0); r = rbox('rim', 3.0, 1.8, .06, .03, cer('#fff4f6'), 3, .14); rbox('b', 1.7, 1.05, .78, .07, M_butter(), 5, .2); a = rbox('b2', .22, 1.05, .78, .05, M_butter(), 4, .2); put(a, (-1.12, .03, .02), (0, -.3, .06)); shoot('butter', **PK(380))
@pic('butter.pat')
def _():
    studio(.8); m = M_butter(); f = Field((-1, -1, -.05), (1, 1, .6), .022); f.d = f.box((0, 0, .2), (.62, .56, .19), .09).astype(np.float32); f.add(f.ell((.1, -.1, .02), (.95, .82, .07)), .16); f.mesh('p', m, smooth=5); shoot('butter.pat', **W(260))

# ------------------------------------------------------------------ milk, cream, yogurt
@pic('milk')
def _():
    studio(1.6); g = glass(); p = spline([(0, 0), (.6, 0), (.74, .1), (.76, .5), (.76, 1.5), (.66, 1.95), (.4, 2.35), (.36, 2.62), (.36, 2.9)], 8); lathe('g', [(max(0, a), b) for a, b in p], g, 72); q = spline([(0, .06), (.56, .06), (.69, .15), (.71, .5), (.71, 1.5), (.61, 1.92), (.38, 2.26), (0, 2.27)], 8); lathe('m', [(max(0, a), b) for a, b in q], mat('milk', '#fffdf7', .3, .5, '#fff6e8', .2, .5), 72)
    lathe('cap', spline([(.41, 2.72), (.43, 2.78), (.43, 2.98), (.38, 3.04), (0, 3.05)], 4), cer('#ff6f9c'), 48); lathe('neck', [(.36, 2.66), (.42, 2.68), (.42, 2.74), (.36, 2.76)], g, 48); emblem(prism('h', soft_out(heart_out(.44), 3, .2), .05, .02, cer('#ff6f9c')), .74, .98); shoot('milk', **PK(220))
@pic('cream')
def _():
    studio(1.2); c = cer('#fff1d8'); b = lathe('j', spline([(0, 0), (.6, 0), (.78, .12), (.92, .55), (.84, 1.05), (.7, 1.32), (.78, 1.6), (.74, 1.62), (.64, 1.34), (0, 1.3)], 7), c, 72, wob=lambda a, r, z: 1 + (.26 * math.exp(-((a - pi) / .3) ** 2) * max(0, (z - 1.25) / .37))); lathe('m', [(0, 1.5), (.5, 1.5), (.69, 1.47)], mat('crm', '#fffaf0', .35, .5, '#fff3df', .2, .4), 60); tube('h', [(.74, 0, 1.4), (1.2, 0, 1.36), (1.28, 0, .9), (.86, 0, .5)], .09, c); ring_band('s', .905, .52, .68, cer('#ff9dbb'), .02); shoot('cream', **PK(300))
@pic('yogurt')
def _():
    studio(1.1); lathe('p', spline([(0, 0), (.62, 0), (.68, .05), (.88, 1.2), (.94, 1.24), (.94, 1.32), (.86, 1.34), (.8, 1.2), (0, 1.1)], 5), cer('#ffffff'), 72); ring_band('s', .74, .3, .95, cer('#8fd6b4'), .06)
    s = orb('y', .8, lambda N: .07 * np.sin(np.arctan2(N[:, 1], N[:, 0]) * 1 + 14 * np.hypot(N[:, 0], N[:, 1])) * (N[:, 2] > 0), lambda N: cmix('#fff7f2', '#ffe9ef', .3), vm('yog', .3, .5, .15, .5, .1), sc=(1, 1, .42)); put(s, (0, 0, 1.18)); b = group(strawberry()); b.scale = (.3,) * 3; b.location = (.12, -.1, 1.72); b.rotation_euler = (-.5, .5, 0); shoot('yogurt', **PK(290))

# ------------------------------------------------------------------ eggs
EGG = [(0, -1.0), (.3, -.95), (.62, -.72), (.8, -.3), (.81, .05), (.7, .52), (.47, .92), (.22, 1.14), (0, 1.2)]
def M_egg(): return mat('eggs', '#f3c79a', .46, .4, '#ffd9b4', .12, .25, .25, mottle=[('#ffdcb8', 1.2, .6), ('#dba06c', 30, .28, 2)], bump=[(60, .06)])
def egg1(): return lathe('egg', [(max(0, a), b) for a, b in spline(EGG, 9)], M_egg(), 84)
@pic('egg')
def _():
    studio(1.9); c = mat('carton', '#a9cbb8', .85, .1, '#c4e0d0', .05, bump=[(26, .5)]); 
    f = Field((-2.4, -1.5, -.1), (2.4, 1.5, 1.0), .045); f.d = f.box((0, 0, .32), (2.2, 1.28, .34), .16).astype(np.float32)
    for i in range(3):
        for j in range(2): f.cut(f.ell(((i - 1) * 1.38, (j - .5) * 1.18, .92), (.66, .56, .72)), .08)
    f.mesh('c', c, smooth=6)
    for i in range(3):
        for j in range(2):
            if (i, j) == (2, 0): continue
            e = egg1(); put(e, ((i - 1) * 1.38, (j - .5) * 1.18, .95), (.1 * math.sin(i * 3 + j), .12 * math.cos(i + j * 2), i), .66)
    shoot('egg', **PK(400))
CR1 = [[(-.02, .16), (-.16, .3), (-.13, .46), (-.27, .58)], [(-.02, .16), (.13, .27), (.27, .23)], [(-.02, .16), (.05, -.02), (-.02, -.16)], [(-.02, .16), (-.2, .1), (-.33, .17)]]
def crack_curve(pts, r=.014): 
    """dark line lying on the egg's front, pts in x,z"""
    P = []
    for x, z in pts: R = np.interp(z, [q[1] for q in EGG], [q[0] for q in EGG]); y = -math.sqrt(max(0, R * R - x * x)); P.append((x * 1.002, y * 1.004, z))
    Q = []
    for a, b in zip(P[:-1], P[1:]): Q += [tuple(np.array(a) + (np.array(b) - np.array(a)) * k / 6) for k in range(6)]
    Q.append(P[-1]); Q = [(x, -math.sqrt(max(0, np.interp(z, [q[1] for q in EGG], [q[0] for q in EGG]) ** 2 - x * x)) * 1.004, z) for x, y, z in Q]; return tube('cr', Q, r, mat('crack', '#6d3d1c', .8), 8, 2)
EV = dict(view='flat', px=420)
@pic('egg.whole')
def _():
    studio(1.2); egg1(); f = shoot('egg.whole', **EV); [crack_curve(c) for c in CR1]; shoot('egg.crack1', frame=f, **EV); zz = [(-.8, .05), (-.6, -.08), (-.45, .1), (-.28, -.06), (-.12, .1), (.05, -.05), (.22, .1), (.4, -.06), (.56, .1), (.78, 0)]; crack_curve(zz, .02); crack_curve([(.22, .1), (.36, .34), (.3, .52), (.44, .68)], .013); crack_curve([(-.45, .1), (-.5, -.2), (-.38, -.36)], .013); shoot('egg.crack2', frame=f, **EV)
def half_shell(side):
    """broken half, open toward +x (left half) or -x"""
    rn = random.Random(3 if side < 0 else 4); n = 84; th = np.linspace(0, TAU, n, endpoint=False); jag = np.array([.07 * ((i % 7) / 3.5 - 1) * (1 if (i // 7) % 2 else -1) for i in range(n)]); prof = np.array(EGG) if side < 0 else np.array([(a, -b) for a, b in EGG[::-1]]); prof = np.array(spline(prof, 10)); prof = prof[prof[:, 1] <= .02]; rows = 40; P = []
    for i in range(rows + 1): 
        t = i / rows; row = []
        for j in range(n): zt = .0 + jag[j]; z = prof[0, 1] + (zt - prof[0, 1]) * t; r = np.interp(z, prof[:, 1], prof[:, 0]); row.append((max(1e-4, r) * math.cos(th[j]), max(1e-4, r) * math.sin(th[j]), z))
        P.append(row)
    o = grid_mesh('sh', np.array(P), m=M_egg()); solid(o, .045, -1); s = o.modifiers['t']; o.data.materials.append(mat('eggin', '#fffaf1', .4, .5, '#fff', .1, .3)); s.material_offset = 1; s.material_offset_rim = 1; return o
@pic('shell.left')
def _():
    for s, n in ((-1, 'shell.left'), (1, 'shell.right')): 
        if s > 0: clear()
        else: studio(1.1)
        o = half_shell(s); put(o, (0, 0, 1), (0, s * -1.0 if s < 0 else -1.0 * s, 0)) ; o.rotation_euler = (.0, (pi / 2 - .35) * (1 if s < 0 else -1), 0); shoot(n, view=16, px=260, shadow=False)
def yolk(r=.62): return orb('yolk', r, None, lambda N: cmix('#ff9d0a', '#ffc12a', .5 + .5 * N[:, 2]), vm('yolk', .12, .7, .3, 1., .02), sc=(1, 1, .62))
def M_white(a=1): return mat('ewhite', '#fff9e2', .1, .75, '#fff3cf', .35, 1., .02)
@pic('egg.yolk')
def _(): studio(.8); put(yolk(.62), (0, 0, .2)); shoot('egg.yolk', shadow=False, **W(220))
@pic('egg.open')
def _():
    studio(1.4); f = Field((-1.6, -1.6, -.2), (1.6, 1.6, .5), .035); f.d = f.ell((0, 0, 0), (1.3, 1.15, .12)).astype(np.float32); [f.add(f.ell(c, r), .2) for c, r in (((-.7, .4, 0), (.7, .6, .1)), ((.7, -.5, 0), (.7, .5, .1)), ((.1, 0, .02), (.85, .8, .24)))]; f.mesh('w', M_white(), smooth=4); put(yolk(), (.05, 0, .3)); shoot('egg.open', **W(400))
@pic('egg.fried')
def _():
    studio(1.4); f = Field((-1.7, -1.6, -.1), (1.7, 1.6, .5), .03); f.d = f.ell((0, 0, .03), (1.2, 1.1, .13)).astype(np.float32); [f.add(f.ell(c, r), .18) for c, r in (((-.8, .45, .02), (.66, .56, .11)), ((.75, -.55, .02), (.7, .5, .11)), ((.6, .7, .02), (.5, .42, .1)), ((-.6, -.75, .02), (.5, .36, .1)), ((0, 0, .06), (.86, .82, .22)))]
    o = f.mesh('w', vm('friedw', .3, .55, .2, .6, .1), smooth=4); paint(o, lambda P: cmix('#ffffff', '#e2a251', sstep(.1, .02, P[:, 2]) * sstep(.86, 1.2, np.hypot(P[:, 0], P[:, 1]) + .1 * fbm(P, 5, 1)) * .8)); put(yolk(.56), (.05, 0, .26)); shoot('egg.fried', **W(420))

# ------------------------------------------------------------------ bags, jars, bottles
def bag(col, w=1.5, d=.95, h=2.2, top=.35):
    f = Field((-1.2, -.95, -.1), (1.2, .95, h + .3), .04); k = np.clip(f.z / h, 0, 1); f.d = f.box((0, 0, h / 2), (w / 2, d / 2, h / 2), .16).astype(np.float32); f.d += (.05 * np.sin(f.x * 5 + f.z * 2.2) * np.sin(f.z * 3.1 + 1) * (.4 + k)).astype(np.float32); f.d += (.22 * np.clip((k - .72) / .28, 0, 1) ** 1.4 * np.minimum(1, np.abs(f.y) * 2.2)).astype(np.float32); return f.mesh('bag', mat('bag' + col, col, .8, .15, col, .06, bump=[(8, .25), (70, .12)]), smooth=5)
def powder(m, R=.8, H=.4, seed=1, at=(0, 0, 0)): o = orb('pw', 1, lambda N: .05 * fbm(N, 4, seed) + .02 * fbm(N, 13, seed), None, m, sc=(R, R, H)); return put(o, at)
def M_flour(): return mat('flour', '#fff9ec', .95, .3, '#fff6e2', .1, bump=[(16, .35, 4)])
@pic('flour')
def _():
    studio(1.7); bag('#f3dfbd'); r = tube('roll', [(-.74, -.1, 2.12), (0, -.14, 2.16), (.74, -.1, 2.12)], .15, mat('bag#f3dfbd', '#f3dfbd', .8)); g = mat('wheat', '#e2a53a', .5, .2, '#ffd070', .05, .3); L = []
    for s in (-1, 1):
        for i in range(4): q = ball('w', .1, g, 16, 12, (.62, .4, 1.25)); L.append(put(q, (s * .1, -.52, .95 + i * .17), (0, s * .55, 0)))
    tube('wst', [(0, -.52, .55), (0, -.53, 1.7)], .025, g); prism_ = put(prism('pl', [( .52 * math.cos(a), .66 * math.sin(a)) for a in np.linspace(0, TAU, 40, endpoint=False)], .03, .01, cer('#ff8fb1')), (0, -.475, 1.15), (pi / 2, 0, 0)); powder(M_flour(), .62, .3, at=(.98, -.72, 0)); powder(M_flour(), .3, .13, 3, (.35, -.95, 0)); shoot('flour', **PK(300))
def jar(R, H, content, lid='#ff8fb1', fill=.86, gkey='glass', lidh=.24, square=False, top=None, tint='#e4f6fa'):
    g = glass(gkey, tint); p = [(0, 0), (R * .86, 0), (R, .1), (R, H - .28), (R * .93, H - .12), (R * .84, H)]; lathe('g', [(max(0, a), b) for a, b in spline(p, 6)], g, 72)
    if content: c = [(0, .05), (R * .8, .05), (R * .93, .13), (R * .93, H * fill - .02), (R * .9, H * fill), (0, H * fill + (top or 0))]; lathe('c', [(max(0, a), b) for a, b in spline(c, 6)], content, 72)
    if lid: lathe('l', spline([(R * .8, H - .06), (R * .95, H - .06), (R * .97, H), (R * .97, H + lidh - .05), (R * .9, H + lidh), (0, H + lidh + .02)], 4), cer(lid) if isinstance(lid, str) else lid, 72)
@pic('sugar')
def _():
    studio(1.3); jar(.86, 1.5, mat('sug', '#ffffff', .8, .4, '#fff', .1, bump=[(60, .6)]), '#8fd6b4', .8); m = mat('cube', '#fffdfa', .7, .5, '#ffffff', .1, bump=[(46, .7)]); [put(rbox('c', .42, .42, .42, .04, m, 3, 0), p, (0, 0, r)) for p, r in (((1.12, -.5, 0), .3), ((.72, -.98, 0), -.2), ((.98, -.72, .42), .7))]; emblem(prism('h', heart_out(.3), .04, .02, cer('#ff8fb1')), .86, .72); shoot('sugar', **PK(300))
def pot_shaker(body, cap, grain, holes=7):
    lathe('b', spline([(0, 0), (.56, 0), (.66, .08), (.62, .5), (.5, 1.1), (.46, 1.32), (0, 1.33)], 7), body, 64); lathe('c', spline([(.49, 1.3), (.53, 1.34), (.52, 1.52), (.42, 1.72), (.2, 1.82), (0, 1.84)], 6), cap, 64); h = mat('hole', '#5a4a48', .8)
    for i in range(holes): a = i * TAU / (holes - 1); r = 0 if i == holes - 1 else .22; put(ball('h', .04, h, 12, 8, (1, 1, .5)), (r * math.cos(a), r * math.sin(a), 1.835 if r == 0 else 1.795))
@pic('salt')
def _(): studio(1.1); pot_shaker(cer('#ffffff'), steel(), None); emblem(prism('h', heart_out(.3), .04, .02, cer('#7cc6e8')), .58, .62, .0, ).rotation_euler = (pi / 2 - .08, 0, 0); [put(ball('g', .03, mat('gr', '#ffffff', .4), 8, 6), (.75 + .16 * math.sin(i * 2.4) * (i % 5) / 3, -.5 + .14 * math.cos(i * 2.4) * (i % 7) / 4, .02)) for i in range(26)]; shoot('salt', **PK(210))
@pic('pepperpot')
def _(): studio(1.1); w = mat('walnut', '#9a5a30', .4, .1, '#c07a48', .05, .5, .15, mottle=[('#7a4220', 3, .7)]); pot_shaker(w, steel(), None); [put(ball('g', .055 + .012 * math.sin(i * 3), mat('pc', '#3d2c26', .7, bump=[(20, .8)]), 14, 10), (.8 + .2 * math.sin(i * 2.4) * (i % 5) / 3, -.5 + .2 * math.cos(i * 2.4) * (i % 7) / 4, .05)) for i in range(16)]; shoot('pepperpot', **PK(220))
@pic('cinnamon')
def _():
    studio(1.4); m = mat('cin', '#a5602c', .6, .2, '#c98046', .05, .1, mottle=[('#7e431b', 5, .7)], bump=[(9, .4)]); 
    for i, (y, z, r) in enumerate(((-.36, .2, .05), (.12, .2, -.04), (.58, .2, .03), (-.12, .55, .02), (.35, .55, -.05))):
        P = []; n = 60
        for k in range(n): t = k / (n - 1); a = t * TAU * 1.7; q = .2 * (.35 + .65 * t); P.append((q * math.cos(a), q * math.sin(a)))
        V = np.array([[(x, p[0], p[1]) for p in P] for x in np.linspace(-1.35, 1.35, 14)]); o = grid_mesh('c', V, wrap_v=False, m=m); solid(o, .035); put(o, (.1 * math.sin(i * 3), y, z), (0, 0, r))
    b = mat('twine', '#ff8fb1', .7); tube('t', [(.12, .78 * math.cos(a) * .75 + .1, .38 + .42 * math.sin(a)) for a in np.linspace(0, TAU, 12, endpoint=False)], .05, b, closed=True); [tube('bow', [(.12, .1, .82), (.12 + s * .36, -.05, 1.0), (.12 + s * .5, -.15, .84), (.12 + s * .3, -.1, .76), (.12, .1, .82)], .045, b) for s in (-1, 1)]; shoot('cinnamon', **PK(330))
def bottle(prof, liq, cap, g=None, liqto=.8):
    P = [(max(0, a), b) for a, b in spline(prof, 7)]; lathe('g', P, g or glass(), 72); top = max(b for a, b in P); Q = [(a * .93, b + .05) for a, b in P if b < top * liqto]; Q.append((0, top * liqto)); lathe('l', Q, liq, 72); r, z = P[-1]; lathe('cap', spline([(r + .01, z - .08), (r + .05, z - .05), (r + .05, z + .18), (r * .8, z + .26), (0, z + .27)], 4), cap, 48)
def M_liq(key, c, c2, r=.12): return mat(key, c, r, .6, c2, .3, 1., .03, mottle=[(c2, 1.1, .5)])
@pic('oil')
def _(): studio(1.7); bottle([(0, 0), (.52, 0), (.64, .1), (.64, 1.4), (.5, 1.8), (.24, 2.15), (.2, 2.55)], M_liq('oil', '#f2bb2e', '#ffe07a'), mat('cork', '#c89058', .8, bump=[(20, .5)]), liqto=.66); label(.64, .4, 1.2, .95, cer('#fff6e4')); g = M_leaf(); [put(leaf('l', .34, .1, g, .1, .05), (s * .06, -.66, .74 + i * .15), (pi / 2, 0, (.6 if s > 0 else pi - .6))) for i in range(3) for s in (-1, 1)]; put(ball('ol', .13, mat('olive', '#7f9a2e', .3, .3, coat=.8), sc=(.85, .8, 1.15)), (.02, -.68, .6)); shoot('oil', **PK(190))
@pic('syrup')
def _(): studio(1.4); bottle([(0, 0), (.66, 0), (.8, .12), (.82, .6), (.66, 1.05), (.34, 1.42), (.28, 1.75)], M_liq('syr', '#a8540f', '#e08a2a'), cer('#d8343c'), liqto=.72); tube('h', [(.3, 0, 1.62), (.62, 0, 1.6), (.66, 0, 1.3), (.42, 0, 1.24)], .055, glass()); label(.83, .3, .82, .8, cer('#fff6e4'), fn=lambda z: float(np.interp(z, [.12, .6, 1.05], [.8, .82, .66]))); shoot('syrup', **PK(250))
@pic('honey')
def _():
    studio(1.4); jar(.95, 1.45, M_liq('hon', '#f0a01a', '#ffd056'), None, .84); w = mat('dip', '#d9a261', .5, .1, bump=[(8, .2)]); lathe('d', [(0, -.4)] + [(.2 + .07 * (i % 2), -.36 + i * .07) for i in range(8)] + [(.06, .24), (.055, 1.5), (.08, 1.56), (0, 1.62)], w, 40).rotation_euler = (0, .42, 0); [put(o, (.02, 0, 1.3)) for o in [bpy.context.scene.objects['d']]]; lathe('rim', spline([(.8, 1.4), (.86, 1.42), (.86, 1.5), (.8, 1.52), (.77, 1.46), (.8, 1.4)], 3), glass(), 64); h = [(.3 * math.cos(a), .3 * math.sin(a)) for a in np.linspace(0, TAU, 6, endpoint=False)]; emblem(prism('hx', h, .05, .02, cer('#ffd24a')), .96, .66); shoot('honey', **PK(300))
@pic('jam')
def _():
    studio(1.3); c = vm('ging', .75, .1, .05, bump=[(40, .3)]); jar(.9, 1.4, M_liq('jam', '#b8102c', '#f03a50'), None, .9); f = Field((-1.3, -1.3, 1.1), (1.3, 1.3, 1.9), .035); r = np.hypot(f.x, f.y); a = np.arctan2(f.y, f.x); top = 1.56 - .02 * r; f.d = np.where(r < .8, np.abs(f.z - top) - .03, np.sqrt(np.maximum(0, (r - (.86 + .07 * np.sin(a * 13) * np.clip((1.5 - f.z) * 4, 0, 1) + .45 * np.clip(1.32 - f.z, 0, 1)))) ** 2 * 0 + (r - (.86 + .07 * np.sin(a * 13) * np.clip((1.5 - f.z) * 4, 0, 1) + .9 * np.clip(1.34 - f.z, 0, 1))) ** 2) - .03).astype(np.float32); f.d = np.maximum(f.d, np.maximum(f.z - 1.6, 1.16 - f.z + .05 * np.sin(a * 13))).astype(np.float32); o = f.mesh('cl', c, smooth=3)
    def gc(P): k = 7.5; u = (np.sin(P[:, 0] * k) > 0) * .5 + (np.sin(P[:, 1] * k + (P[:, 2] < 1.5) * P[:, 2] * k) > 0) * .5; return cmix('#ffffff', '#ff5f8c', u)
    paint(o, gc); tube('st', [(.89 * math.cos(q), .89 * math.sin(q), 1.36) for q in np.linspace(0, TAU, 16, endpoint=False)], .035, cer('#ffffff'), closed=True); label(.9, .3, .95, .72, cer('#fff6e4')); b = group(strawberry()); b.scale = (.24,) * 3; b.location = (0, -1.0, .64); b.rotation_euler = (-.1, .1, 0); shoot('jam', **PK(290))
@pic('chocolate')
def _():
    studio(1.7); m = mat('choc', '#5b2c14', .28, .25, '#8a4a28', .06, .5, .12); rbox('base', 3.0, 1.9, .16, .06, m, 4, 0)
    for i in range(5):
        for j in range(3):
            if (i, j) == (4, 0): continue
            f = rbox('sq', .5, .54, .2, .07, m, 4, .1); put(f, ((i - 2) * .58, (j - 1) * .6, 0))
    w = mat('foil', '#f2c659', .3, metal=1, bump=[(7, .8)]); a = rbox('w', 1.25, 2.02, .3, .05, cer('#ff6f9c'), 3, -.03); put(a, (-1.2, 0, 0)); b = rbox('fo', .3, 1.99, .27, .03, w, 3, -.02); put(b, (-.5, 0, 0)); g = group([o for o in meshes()]); g.rotation_euler = (0, 0, .35); shoot('chocolate', **PK(380))
def small_bowl(col='#ffffff', R=1.05, H=.72): return bowlful(R, H, cer(col))
def bowl_of(name, col, proto, n, R=.86, H=.3, seed=3, base=None, flat=.8, sc=(.85, 1.15), px=300, z=.42):
    studio(1.25); small_bowl(col); 
    if base: powder(base, .9, .32, 2, (0, 0, z))
    heap(proto, n, R, H, seed, sc, flat, z + .12); shoot(name, **PK(px))
def M_choc(): return mat('choc', '#552811', .24, .25, '#8a4a28', .06, .6, .1)
def chip(): return lathe('chip', spline([(0, 0), (.13, 0), (.16, .04), (.12, .12), (.05, .2), (.012, .25), (0, .26)], 5), M_choc(), 28)
@pic('chips')
def _(): bowl_of('chips', '#ffd9e4', [chip()], 110, R=.74, base=M_choc(), seed=2, flat=.75)
@pic('raisins')
def _(): m = mat('rais', '#4b2136', .4, .3, '#7a3a55', .05, .5, .2, mottle=[('#2f1424', 6, .6)]); bowl_of('raisins', '#cfeadc', [orb(f'r{i}', .13, lambda N: .018 * np.sin(N[:, 0] * 9 + i) * np.sin(N[:, 1] * 8) * 1.2, None, m, 24, 34, (1.25, .9, .75)) for i in range(3)], 110, base=m)
@pic('oats')
def _(): m = mat('oat', '#e9cf9e', .75, .3, '#f4dfb4', .06, mottle=[('#cfa869', 6, .5)]); bowl_of('oats', '#fff1d8', [ball(f'o{i}', .13, m, 18, 10, (1.2, .85, .22)) for i in range(2)], 170, base=m, flat=.7)
@pic('seeds')
def _(): m = mat('ses', '#f4dfae', .45, .3, '#fff0c8', .05, .3); bowl_of('seeds', '#ffc9a6', [ball(f'o{i}', .075, m, 14, 10, (1.5, .95, .5)) for i in range(2)], 300, base=m, flat=.8)
@pic('rice')
def _(): m = mat('rice', '#fffdf4', .5, .5, '#fffaf0', .08, .25); bowl_of('rice', '#8fc7ea', [ball(f'o{i}', .055, m, 12, 9, (2.3, .8, .8)) for i in range(2)], 420, H=.34, base=m, flat=.75)
@pic('cocoa')
def _():
    studio(1.3); c = cer('#8a4a2a'); lathe('t', spline([(0, 0), (.84, 0), (.88, .04), (.88, 1.5), (.84, 1.54), (.8, 1.5), (0, 1.36)], 3), c, 72); m = mat('cocp', '#7a4526', .95, .1, bump=[(16, .4, 4)]); powder(m, .8, .26, 2, (0, 0, 1.42)); ring_band('b', .88, .45, 1.1, cer('#ffd9a8'), .02); ring_band('r', .88, 1.44, 1.52, steel('brass', '#f2d79a'), .025); 
    h = put(prism('bean', [(.24 * math.cos(a), .34 * math.sin(a)) for a in np.linspace(0, TAU, 30, endpoint=False)], .09, .04, c), (0, -.89, .78), (pi / 2, .5, 0)); tube('ln', [(-.13, -.99, .55), (.02, -1.0, .78), (.13, -.99, 1.0)], .02, cer('#ffd9a8')); s = mat('spw', '#d9a261', .5); powder(m, .5, .2, 5, (1.12, -.62, 0)); shoot('cocoa', **PK(300))
@pic('pasta')
def _():
    studio(1.8); m = mat('spag', '#f3cf70', .45, .4, '#ffe39a', .08, .2, mottle=[('#ffe08c', 4, .5)]); rn = random.Random(2)
    for i in range(110): r = .36 * math.sqrt(rn.random()); a = rn.random() * TAU; k = 1.0; x0, y0 = r * math.cos(a), r * math.sin(a); f = 1.32; tube('s', [(-1.9, x0 * f + rn.uniform(-.03, .03), .42 + y0 * f), (0, x0, .42 + y0), (1.9, x0 * f + rn.uniform(-.03, .03), .42 + y0 * f)], .032, m, 8, 4)
    b = cer('#ff8fb1'); lathe('band', [(.4, -.16), (.44, -.14), (.44, .14), (.4, .16)], b, 48); put(bpy.context.scene.objects['band'], (0, 0, .42), (0, pi / 2, 0)); g = group(meshes()); g.rotation_euler = (0, 0, .5); shoot('pasta', **PK(380))
@pic('ginger')
def _():
    studio(1.5); f = Field((-2, -1.4, -.2), (2, 1.6, 1.3), .04); f.d = f.ell((0, 0, .4), (1.1, .5, .42)).astype(np.float32)
    for c, r in (((-1.05, .25, .4), (.55, .42, .38)), ((.95, -.3, .42), (.6, .42, .4)), ((.25, .62, .45), (.4, .62, .36)), ((-.45, -.6, .38), (.36, .5, .34)), ((1.35, .2, .5), (.36, .34, .32)), ((-.2, .1, .85), (.34, .3, .34))): f.add(f.ell(c, r), .22)
    f.d += (.014 * np.sin(f.x * 21 + 2 * f.y) + .02 * np.sin(f.x * 5) * np.sin(f.y * 6)).astype(np.float32); o = f.mesh('g', vm('ging1', .6, .35, .1, .15, .3, bump=[(20, .25)]), smooth=2); paint(o, lambda P: cmix('#c99a5c', '#ecca8e', .5 + .45 * fbm(P, 2.4, 3) - .25 * (np.sin(P[:, 0] * 21 + 2 * P[:, 1]) > .8))); shoot('ginger', **PK(330))
@pic('stock')
def _():
    studio(1.3); c = cer('#7cc6a4'); bowlful(1.1, .95, c); lathe('s', [(0, .74), (.7, .74), (1.0, .72)], M_liq('stk', '#d98b2a', '#ffc25a', .06), 64); [put(o, p, r, .3) for o, p, r in ()]; g = M_leaf(); [put(leaf('l', .3, .09, g, .1, .1), (.2 * math.cos(i * 2.1), .2 * math.sin(i * 2.1), .76), (0, 0, i * 2)) for i in range(4)]; shoot('stock', **PK(300))

# ------------------------------------------------------------------ bread
def crumb(P, a='#fff3d6', b='#f2d6a0', s=5): return cmix(a, b, .45 + .4 * fbm(P, s, 2) + .22 * sstep(.4, .9, fbm(P, s * 4, 5)))
def loaf_rho(w=1., h=1.):
    def f(t):
        x, y = np.cos(t), np.sin(t); sq = 1 / np.maximum(np.abs(x) / (.86 * w), np.abs(y) / (.82 * h)) ; sq = (np.abs(x / (.88 * w)) ** 5 + np.abs(y / (.84 * h)) ** 5) ** (-1 / 5); top = 1 / np.sqrt((x / (1.02 * w)) ** 2 + ((y - .0) / (1.0 * h)) ** 2); return np.where(y > .18, np.maximum(sq * .98, top * .99), sq)
    def g(t): v = f(t); q = np.tile(v, 3); n = len(v); return np.convolve(q, np.ones(7) / 7, 'same')[n:2 * n]
    return g
def bread_slice(toasted=0., h=.3, z0=0.):
    def top(x, y, s, th): P = np.stack([x, y, 0 * x], -1).reshape(-1, 3); return (.012 * fbm(P, 9, 1) - .03 * sstep(.62, 1.1, fbm(P, 14, 4))).reshape(x.shape)
    def col(x, y, s, th, z):
        P = np.stack([x, y, 0 * x], -1).reshape(-1, 3); c = crumb(P).reshape(x.shape + (3,)); n = fbm(P, 2.4, 7).reshape(x.shape); hole = sstep(.62, 1.1, fbm(P, 14, 4)).reshape(x.shape)
        if toasted: k = np.clip(toasted * (.72 + .5 * n + .35 * sstep(.3, .95, s)), 0, 1.15)[..., None]; c = c * (1 - np.minimum(1, k * 1.2)) + cmix('#eeb45e', '#9a5418', np.clip(k[..., 0] - .35, 0, 1) * 1.15) * np.minimum(1, k * 1.2)
        c = c * (1 - .28 * hole[..., None]); e = np.maximum(sstep(.93, .98, s), z > 0)[..., None]; return c * (1 - e) + cmix('#c07a30', '#8c4a16', .4 + .4 * n + .3 * toasted) * e
    return slab('bread', loaf_rho(), h, .07, top, col, vm('bread', .75, .35, .12, .05, .3, bump=[(26, .3)]), nr=90, na=240, z0=z0)
@pic('bread')
def _(): studio(1.1); bread_slice(); f = shoot('bread', **W(480)); 
@pic('toast')
def _(): studio(1.1); bread_slice(.78); shoot('toast', **W(480))
@pic('loaf')
def _():
    studio(1.9); g = loaf_rho(); t = np.linspace(0, TAU, 200, endpoint=False); R = g(t); rows = []; n = 60
    for i in range(n): u = i / (n - 1); k = min(1, (1 - abs(2 * u - 1) ** 9) ** .5 * .16 + .86) if 0 < i < n - 1 else .8; x = (u - .5) * 3.3; rows.append(np.stack([np.full(200, x), R * np.cos(t) * k, R * np.sin(t) * k * (1 + .03 * math.sin(u * 15)) + .82], -1))
    P = np.array(rows); o = grid_mesh('l', P, m=vm('crust', .5, .3, .08, .3, .25, bump=[(7, .25)])); paint(o, lambda P: cmix('#f0b868', '#a85a1c', sstep(.4, 1.7, P[:, 2]) * .8 + .28 * fbm(P, 2.2, 3))); s = [bread_slice(h=.24) for _ in range(3)]
    for q in s: bpy.data.objects.remove(q)
    e = bread_slice(h=.05); put(e, (1.64, 0, .82)); e.rotation_euler = Matrix(((0, 0, 1), (1, 0, 0), (0, 1, 0))).to_euler()
    q = group(meshes()); q.rotation_euler = (0, 0, -.95); q.location = (-.5, .5, 0); a = bread_slice(h=.24); put(a, (1.35, -.55, 0), (0, 0, .5)); b = bread_slice(h=.24); put(b, (1.75, -.95, .2), (.12, -.1, .15)); shoot('loaf', **PK(420)); return
    q = group(meshes()); q.rotation_euler = (0, 0, -.45); shoot('loaf', **PK(420))
def sesame(n, R, zf, seed=2, m=None):
    rn = random.Random(seed); p = ball('ss', .045, m or mat('ses', '#fff0c6', .45, .3, '#fff0c8', .05, .3), 12, 9, (1.55, .95, .5)); out = []
    for i in range(n): d = R * math.sqrt((i + .5) / n) * rn.uniform(.92, 1.04); a = i * 2.39996 + rn.uniform(-.2, .2); z = zf(d); s = (zf(d + .02) - zf(d - .02)) / .04; o = copy(p, (d * math.cos(a), d * math.sin(a), z)); o.rotation_euler = (Vector((-s * math.cos(a), -s * math.sin(a), 1)).normalized().to_track_quat('Z', 'Y') @ Euler((0, 0, rn.random() * 6)).to_quaternion()).to_euler(); out.append(o)
    p.hide_render = True; return out
def M_bun(): return vm('bun', .34, .4, .12, .7, .14)
def bun_top(z0=0., seeds=42):
    prof = [(0, 0), (.8, 0), (.97, .06), (1.04, .2), (1.0, .42), (.82, .66), (.52, .82), (.2, .88), (0, .885)]; S = spline(prof, 8); o = lathe('bt', [(max(0, a), b + z0) for a, b in S], M_bun(), 90, wob=lambda a, r, z: 1 + .012 * math.sin(a * 3 + 1)); paint(o, lambda P: cmix(cmix('#f6d79c', '#c9782a', sstep(.05, .42, P[:, 2] - z0)), '#a9581a', .3 * sstep(.6, .95, P[:, 2] - z0) + .16 * fbm(P, 2, 2))); up = [q for q in S if q[1] > .2]; zf = lambda d: z0 + float(np.interp(d, [q[0] for q in up][::-1], [q[1] for q in up][::-1])) + .01; return [o] + (sesame(seeds, .84, zf) if seeds else [])
def bun_bottom(z0=0.):
    def col(x, y, s, th, z): P = np.stack([x, y, 0 * x], -1).reshape(-1, 3); c = crumb(P, '#fff0cc', '#f0cc8c').reshape(x.shape + (3,)); k = np.clip(.16 + .3 * fbm(P, 3, 4).reshape(x.shape) + .5 * sstep(.6, .95, s), 0, 1)[..., None]; c = c * (1 - k) + hexl('#dc9a48') * k; e = np.maximum(sstep(.95, .985, s), z > 0)[..., None]; return c * (1 - e) + cmix('#d08a38', '#b06a22', .5 + .3 * np.sin(th * 3)) * e
    return [slab('bb', lambda t: 1.02 + .01 * np.sin(3 * t), .34, .14, lambda x, y, s, th: .012 * fbm(np.stack([x, y, 0 * x], -1).reshape(-1, 3), 9, 1).reshape(x.shape), col, vm('bread', .7, .35, .12, .05, .3, bump=[(26, .3)]), z0=z0)]
@pic('bun')
def _(): studio(1.2); bun_top(.0); shoot('bun', **PK(330))
@pic('bun.top')
def _(): studio(1.15); bun_top(); shoot('bun.top', **W(460))
@pic('bun.bottom')
def _(): studio(1.15); bun_bottom(); shoot('bun.bottom', **W(460))
@pic('tortilla')
def _():
    studio(1.4)
    def col(x, y, s, th, z): P = np.stack([x, y, 0 * x], -1).reshape(-1, 3); n = fbm(P, 3, 2).reshape(x.shape); c = cmix('#fff0ca', '#f7dba2', .5 + .4 * n); k = (sstep(.5, .85, fbm(P, 5.5, 8).reshape(x.shape)) * .75)[..., None]; return c * (1 - k) + hexl('#bd7c36') * k
    slab('t', lambda t: 1.4 + .02 * np.sin(5 * t) + .015 * np.sin(9 * t), .07, .03, lambda x, y, s, th: .03 * fbm(np.stack([x, y, 0 * x], -1).reshape(-1, 3), 2.4, 1).reshape(x.shape), col, vm('tort', .7, .4, .1, .05, .3)); shoot('tortilla', **W(560))
@pic('crouton')
def _(): studio(1.2); m = vm('crou', .7, .3, .08, .1, .3, bump=[(22, .5)]); P = [paint(rbox(f'c{i}', .5, .46, .42, .06, None, 3), lambda P: cmix('#fbdc9c', '#c07a2c', .45 + .5 * fbm(P + i, 4, i))) for i in range(3)]; [o.data.materials.append(m) for o in P]; heap(P, 20, .95, .5, 3, (.85, 1.1), .72, .24); shoot('crouton', **W(380))

# ------------------------------------------------------------------ dough
def M_dough(k='#f8dfb0', k2='#fff0cc', key='dgh'): return mat(key, k, .55, .5, k2, .2, .12, .3, mottle=[(k2, 1.6, .6)], bump=[(5, .12), (30, .08)])
DG = {'dough': ('#f6daa6', '#ffeec8'), 'ginger': ('#b8713a', '#d99a5e'), 'choc': ('#5e3018', '#8a5030')}
@pic('dough.ball')
def _():
    studio(1.6); fr = None
    for nm, (a, b) in DG.items():
        m = M_dough(a, b, 'd' + nm)
        for st in ('ball', 'disc', 'sheet'):
            if st == 'ball': o = orb('d', 1, lambda N: .04 * fbm(N, 1.3, 2) - .06 * np.exp(-((N[:, 0] - .25) ** 2 + (N[:, 1] + .2) ** 2) / .02) * (N[:, 2] > 0), None, m, sc=(1.05, 1.0, .8)); put(o, (0, 0, .74)); px = 560
            elif st == 'disc': o = slab('d', lambda t: 1.35 + .03 * np.sin(2 * t + 1) + .012 * np.sin(5 * t), .5, .24, lambda x, y, s, th: .025 * fbm(np.stack([x, y, 0 * x], -1).reshape(-1, 3), 1.6, 3).reshape(x.shape), None, m); px = 620
            else: o = slab('d', lambda t: 1.6 + .035 * np.sin(2 * t + 1) + .014 * np.sin(5 * t) + .01 * np.sin(11 * t), .13, .06, lambda x, y, s, th: .012 * fbm(np.stack([x, y, 0 * x], -1).reshape(-1, 3), 2.6, 3).reshape(x.shape), None, m); px = 720
            shoot(f'{nm}.{st}', **W(px)); clear()
@pic('dough.rough')
def _():
    studio(1.6); m = M_dough(*DG['dough'], 'ddough'); f = Field((-1.6, -1.6, -.1), (1.6, 1.6, 1.5), .035); rn = random.Random(3); f.d = f.ell((0, 0, .55), (.95, .9, .55)).astype(np.float32)
    for i in range(34): a = i * 2.4; r = rn.uniform(.5, 1.05); f.add(f.ell((r * math.cos(a), r * math.sin(a), rn.uniform(.1, 1.0) * (1.25 - r * .6)), (rn.uniform(.16, .36),) * 3), .09)
    f.d += (.03 * np.sin(f.x * 13 + 2 * np.sin(f.y * 7)) * np.sin(f.y * 11) * np.sin(f.z * 12)).astype(np.float32); f.mesh('d', m, smooth=1); shoot('dough.rough', **W(560))
@pic('pastry')
def _(): studio(1.6); m = M_dough('#fbe6ba', '#fff4d6', 'pst'); o = tube('r', [(-1.4, .5, .3), (1.4, .5, .3)], .3, m); q = rbox('s', 2.8, 1.7, .08, .035, m, 3, 0); put(q, (0, -.32, 0)); shoot('pastry', **PK(360))

# ------------------------------------------------------------------ meat
def M_meat(): return vm('meat', .36, .5, .14, .6, .15)
@pic('mince')
def _():
    studio(1.5); d = slab('dish', lambda t: 1.62, .12, .05, lambda x, y, s, th: .1 * sstep(.8, 1, s), None, cer('#ffffff')); m = vm('mince', .42, .5, .12, .45, .2)
    def bump(N): return .05 * fbm(N, 3, 2) + .045 * np.abs(np.sin(N[:, 0] * 17 + 3 * np.sin(N[:, 1] * 5)) * np.sin(N[:, 1] * 16 + 3 * np.sin(N[:, 2] * 6))) + .03 * fbm(N, 11, 5)
    o = orb('m', 1.12, bump, lambda N: cmix('#c9493f', '#f09a8c', .4 + .5 * np.abs(np.sin(N[:, 0] * 17 + 3 * np.sin(N[:, 1] * 5)) * np.sin(N[:, 1] * 16 + 3 * np.sin(N[:, 2] * 6))) + .3 * fbm(N, 6, 3)), m, 200, 300, (1.12, 1.0, .66)); put(o, (0, 0, .62)); g = M_leaf(); [put(leaf('l', .5, .17, g, .2, .2), (1.02, -.62, .2), (0, -.15, a)) for a in (-.9, -.1, .6)]; shoot('mince', **PK(340))
def patty(done):
    f = Field((-1.3, -1.3, -.1), (1.3, 1.3, .6), .03); r = np.hypot(f.x, f.y); a = np.arctan2(f.y, f.x); f.d = f.box((0, 0, .2), (9, 9, .19), .02).astype(np.float32); f.d = -smin(-f.d, -(r - (1.05 + .025 * np.sin(a * 5) + .02 * np.sin(a * 9 + 1))).astype(np.float32), .22); f.d += (.022 * np.sin(f.x * 13 + 2 * np.sin(f.y * 9)) * np.sin(f.y * 14 + f.z * 9)).astype(np.float32); o = f.mesh('p', vm('patty' + str(done), .42, .35, .1, .55, .18, bump=[(16, .5, 3)]), smooth=1)
    c = [('#e0685a', '#c94a40'), ('#9c5a36', '#6d3819'), ('#5a2e16', '#3a1c0c')][done]
    def col(P): k = cmix(c[0], c[1], .5 + .5 * fbm(P, 5, 2)); g = (np.abs(((P[:, 0] + P[:, 1] * .35) * 2.3) % 1 - .5) < .14) * (P[:, 2] > .3) * (.75 if done == 1 else .6 if done else 0); return k * (1 - g[:, None]) + hexl('#30170a') * g[:, None]
    paint(o, col); return [o]
@pic('patty.raw')
def _(): studio(1.2); patty(0); f = shoot('patty.raw', **W(500)); clear(); patty(1); shoot('patty.done', frame=f, **W(500))
@pic('sausage')
def _():
    studio(1.7); m = vm('saus', .28, .45, .12, .9, .1)
    for i, (y, z, r) in enumerate(((-.42, .3, .1), (.36, .3, .02), (0, .78, -.05))): o = gourd('s', 3.0, lambda t: .34 * np.sqrt(np.clip(1 - np.abs(2 * t - 1) ** 6, 0, 1)), lambda t: (.3 * (2 * t - 1) ** 2, 0 * t), None, lambda t, h, P: cmix('#c0593a', '#e08a5e', .4 + .4 * fbm(P.reshape(-1, 3), 2.4, 3 + i).reshape(t.shape)), m); put(o, (0, y, z), (0, 0, r))
    shoot('sausage', **PK(340))
def drumstick(done=1, z=0.):
    c = [('#ffd9c0', '#f7b79a'), ('#f0a844', '#b8661c'), ('#a8581c', '#6d3410')][done]; o = gourd('dr', 2.9, lambda t: np.interp(t, [0, .06, .2, .42, .6, .72, .9, 1], [.1, .42, .74, .78, .55, .32, .22, .16]) * np.minimum(1, np.sqrt(np.clip(t * 26, 0, 1))), lambda t: (0 * t, .1 * t), lambda t, h: .03 * np.sin(h * 3 + t * 7) + .012 * np.sin(h * 9 + t * 31), lambda t, h, P: cmix(c[0], c[1], .45 + .5 * fbm(P.reshape(-1, 3), 2.2, 3).reshape(t.shape) + .2 * np.sin(h)), vm(f'chk{done}', .3, .45, .14, .85, .12, bump=[(24, .22)]))
    b = mat('bone', '#fff4e0', .4, .5, '#fff', .1, .3); k = [tube('b', [(1.15, 0, .08), (1.75, 0, .12)], [.13, .12], b), ball('b1', .17, b), ball('b2', .17, b)]; k[1].location = (1.84, .11, .13); k[2].location = (1.84, -.11, .13); return [o] + k
@pic('chicken')
def _(): studio(1.7); g = group(drumstick()); g.rotation_euler = (0, -.1, .55); g.location = (-.25, .4, .72); g2 = group(drumstick()); g2.rotation_euler = (0, -.1, -.2); g2.location = (.25, -.75, .7); shoot('chicken', **PK(380))
@pic('chicken.bits')
def _(): 
    studio(1.1); m = vm('ckb', .4, .5, .14, .4, .2); P = [orb(f'c{i}', .3, lambda N: .035 * fbm(N, 1.7, i), lambda N: cmix('#fbd9a6', '#c97f30', .45 + .55 * fbm(N, 2, i + 3)), m, 30, 44, (1.15, .9, .75)) for i in range(4)]; heap(P, 24, 1.0, .45, 2, (.85, 1.15), .75, .22); shoot('chicken.bits', **W(460))
@pic('ham')
def _():
    studio(1.3); m = vm('ham', .3, .6, .16, .7, .1)
    for i in range(3): o = slab('h', lambda t: 1.12 + .05 * np.sin(2 * t) + .03 * np.sin(5 * t + i), .07, .03, lambda x, y, s, th: .05 * np.sin(x * 2.6 + i) * np.sin(y * 2.2), lambda x, y, s, th, z: cmix(cmix('#ffb3b4', '#f58c96', .5 + .4 * fbm(np.stack([x, y, 0 * x], -1).reshape(-1, 3), 2.2, i).reshape(x.shape)), '#fff0e6', np.maximum(sstep(.9, .95, s), .9 * (np.abs(x + .3 * np.sin(y * 3) + .3) < .035) * (s < .7))), m); put(o, (i * .28 - .3, i * .1, i * .1), (0, -.05 * i, i * .3))
    shoot('ham', **PK(340))
