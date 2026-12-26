"""The six newer dishes."""
from dishes import *
from dishes import D
from kit import pic

def choc_coat(o, z0):
    paint(o, lambda P: cmix('#5a2a10', '#e8243c', sstep(z0 - .03, z0 + .03, P[:, 2])))

@pic('chocberries')
def _():
    studio(2.0); z = plate(1.95, rim='#c9a4f0'); cm = M_choc(); rn = random.Random(5)
    for i, (p, r) in enumerate((((-.9, .45, z), .2), ((.05, .62, z), -.3), ((.95, .4, z), .5), ((-.55, -.5, z), -.5), ((.5, -.55, z), .25))):
        a = mini(strawberry(), (p[0], p[1], p[2] + .34), (1.2, .15 * math.sin(i), r), .34)
        c = orb('dip', .33, lambda N: .02 * fbm(N, 3, i), None, cm, 30, 44, (1., .9, .82)); put(c, (p[0] + .16 * math.sin(r), p[1] - .26 * math.cos(r), p[2] + .27), (0, 0, r))
        for k in range(3): tube('dz', [(p[0] - .22 + k * .14 + .16 * math.sin(r), p[1] - .42, p[2] + .5), (p[0] - .1 + k * .14 + .16 * math.sin(r), p[1] - .12, p[2] + .56)], .022, mat('wch', '#fff3dc', .25, .5), 8, 3)
    shoot('chocberries', **D(560))

@pic('potatocakes')
def _():
    studio(1.9); z = plate(1.95, rim='#8fd6b4')
    for i, (p, h) in enumerate((((-.72, .35, 0), 0), ((.62, .5, 0), 0), ((0, -.42, 0), .1))):
        o = pancake(.78, .3, z + h, .62, i + 7); o.location = p; o.rotation_euler = (.04 * i, -.03 * i, i)
    s = swirl(.3, .2, 1.4, M_cream('#fffdf6'), z + .42, .16); s.location = (0, -.42, 0)
    chives(30, 1.1, z + .36, 4); mini(tomato_slice(1, .2), (1.3, -.6, z + .06), (.2, -.1, .4), .34); mini(tomato_slice(1, .2), (1.12, -.92, z + .12), (.3, -.1, 1.4), .34); basil((-1.25, -.75, z + .06), .48, .9); shoot('potatocakes', **D(560))

@pic('meatballsoup')
def _():
    studio(1.95); o = bowlful(1.75, .95, cer('#ff8a6a')); liq = mat('brothm', '#e88a24', .1, .5, '#ffc24a', .2, .9, .04, mottle=[('#f2a23c', 2, .6)])
    lathe('br', [(0, .78), (1.62, .78)], liq, 100)
    for i, p in enumerate(((-.62, .28), (.3, .55), (.72, -.2), (-.12, -.42), (-.85, -.38), (.05, .1))): put(meatball(.31, .5, i + 2), (p[0], p[1], .8))
    cm = mat('crt', '#ff8a14', .35, .4, '#ffb04a', .1, .5)
    for i, p in enumerate(((-.2, .75), (1.1, .25), (.45, -.75), (-1.15, .12), (.45, .1), (-.55, -.8))): put(slab('cr', lambda t: .2 + 0 * t, .1, .04, None, lambda x, y, s, th, q: cmix('#ffb347', '#f07a0c', s), vm('crv', .35, .5, .1, .4)), (p[0], p[1], .8), (.1, .12 * math.sin(i), i))
    g = M_leaf(); [put(leaf('l', .34, .13, g, .2, .2), (.2 * math.cos(i * 2), -.12 + .18 * math.sin(i * 2), 1.12), (0, -.2, i * 2.1)) for i in range(3)]; shoot('meatballsoup', **D(560))

@pic('crepes')
def _():
    studio(2.0); z = plate(1.95, rim='#ffb84a')
    def folded(at, r, seed, R=1.75):
        """a crepe folded in four: a thin quarter circle, lacy brown, wavy at the curved edge"""
        h = math.radians(40); arc = [(R * math.sin(a) * (1 + .025 * math.sin(a * 17 + seed)), R * math.cos(a) * (1 + .025 * math.sin(a * 17 + seed)) - R * .55) for a in np.linspace(-h, h, 17)]
        rho = outline_rho(soft_out([(0, -R * .55)] + arc, 5, .16))
        def col(x, y, s_, th, q):
            P = np.stack([x, y, 0 * x], -1).reshape(-1, 3); n = fbm(P, 3.2, seed).reshape(x.shape); f = fbm(P, 9, seed + 4).reshape(x.shape); c = cmix('#ffdf94', '#eeb550', np.clip(.5 + .5 * n, 0, 1)); d = np.clip(sstep(.62, .9, .5 + .55 * f + .3 * n), 0, 1)[..., None]; c = c * (1 - d) + hexl('#c7812a') * d; e = sstep(.93, .99, s_)[..., None]; return c * (1 - e) + hexl('#d99b3e') * e
        o = slab('cr', rho, .11, .055, lambda x, y, s_, th: .09 * np.sin(x * 6.5 + seed + y * 1.5) * sstep(.25, .9, s_) + .07 * (1 - s_ * s_) + .025 * fbm(np.stack([x, y, 0 * x], -1).reshape(-1, 3), 5, seed).reshape(x.shape), col, vm('crm', .55, .3, .08, .2, .25, bump=[(22, .2)]), nr=60, na=200); put(o, at, (0, 0, r))
    folded((-.55, .15, z + .05), .85, 2); folded((.1, .15, z + .2), .1, 5); folded((.68, -.05, z + .36), -.72, 9)
    jm = mat('jm', '#c3142e', .08, .5, '#ff4a66', .2, 1., .03)
    tube('jm', [(-.75 + i * .15, -.05 + .2 * math.sin(i * 1.5), z + .58) for i in range(11)], .045, jm, 12, 6)
    for i, (x, y) in enumerate(((1.15, -.8), (.75, -1.05), (-1.15, -.75))): mini(strawberry(), (x, y, z + .28), (-.9, .3 * i, i), .29)
    mini(sberry_slice(.2), (.15, .1, z + .64), (-.15, .1, .4), .36)
    rn = random.Random(3); sg = mat('sg', '#ffffff', .5, .5)
    for i in range(60): put(ball('sg', .016, sg, 8, 6), (rn.uniform(-.9, .9), rn.uniform(-.4, .6), z + .54))
    shoot('crepes', **D(600))

def banana_coin(x=0, y=0, z=0):
    return slab('bc', lambda t: .27 * (1 + .03 * np.sin(3 * t)), .12, .05, None, lambda x, y, s, th, q: cmix('#fff6c4', '#eccb5e', np.maximum(sstep(.78, .95, s), .5 * (np.abs(np.sin(th * 1.5)) > .93) * (s < .3))), vm('bcm', .35, .5, .12, .5))

@pic('smoothiebowl')
def _():
    studio(1.95); o = bowlful(1.75, .95, cer('#8fc7ea')); m = mat('smo', '#f0628c', .3, .6, '#ff9dbb', .2, .6, .1, mottle=[('#f77fa4', 2.4, .7)])
    lathe('sm', [(0, .84), (.9, .83), (1.62, .78)], m, 100)
    for i in range(7): put(banana_coin(), (-1.05 + .08 * i ** 1.1, .75 - .24 * i, .9 + .01 * i), (.14, .2, i))
    for i, p in enumerate(((.25, .65), (.7, .35), (.95, -.1), (.55, .05), (.2, .3))): put(blueberry(.19), (p[0], p[1], 1.0), (.4, i, 0))
    for i, p in enumerate(((.05, -.55), (.55, -.6), (.95, -.55))): mini(sberry_slice(.2), (p[0], p[1], .9), (-.2, .2, i), .42)
    rn = random.Random(2); seed = mat('sd', '#fff0c6', .45); [put(ball('s', .04, seed, 10, 8, (1.5, .9, .6)), (rn.uniform(-.2, .35), rn.uniform(-.25, .2), .92), (0, 0, rn.random() * 6)) for _ in range(30)]
    g = M_leaf(); [put(leaf('l', .34, .13, g, .2, .2), (-.1, .0, .98), (0, -.3, i * 2.3)) for i in range(2)]; shoot('smoothiebowl', **D(560))

@pic('wraps')
def _():
    studio(2.0); z = plate(1.95, rim='#8fd6b4'); rn = random.Random(7)
    def wrap(at, r, tilt):
        parts = []
        o = lathe('tw', [(.3, 0), (.42, .3), (.56, .9), (.66, 1.5)], vm('torm', .6, .3, .08, .2, .2, bump=[(16, .2)]), 60); paint(o, lambda P: cmix('#fbe4ac', '#c98a34', sstep(.55, .8, fbm(P, 3.4, 3) * .8 + .5))); solid(o, .04); parts.append(o)
        for i in range(12): q = put(ruffle(.62, .2, i, M_let(), '#c9ef86', '#5fae30', cup=.4, n=8, k=8, ruf=.1), (rn.uniform(-.34, .34), rn.uniform(-.34, .34), 1.55 + rn.uniform(-.1, .2)), (rn.uniform(-.8, .8), rn.uniform(-1.5, -.6), rn.random() * 6)); parts.append(q)
        for i in range(9):
            c = ['#ff8a14', '#e8321e', '#ffc23a', '#8a4fb0'][i % 4]; t = tube('st', [(rn.uniform(-.3, .3), rn.uniform(-.3, .3), 1.2), (rn.uniform(-.5, .5), rn.uniform(-.5, .5), 2.05 + rn.uniform(-.2, .15))], .07, mat('w' + c, c, .3, .45, c, .1, .6), 10, 4); parts.append(t)
        g = group(parts); g.location = at; g.rotation_euler = (tilt, 0, r); g.scale = (.95,) * 3
    wrap((-.75, .6, z + .5), .35, 1.35); wrap((.55, -.05, z + .5), -.3, 1.38)
    for i, p in enumerate(((-.8, -.85), (-.4, -1.05))): mini(tomato_slice(1, .2), (p[0], p[1], z + .08), (.25, .1, i), .32)
    shoot('wraps', **D(600))
