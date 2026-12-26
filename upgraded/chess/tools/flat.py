"""Writes the flat SVG set from the same outlines as the 3D set: python3 flat.py OUTDIR"""
import sys, math, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shapes import *
OUT = sys.argv[1]; S = 82.0

def X(x): return 50 + x * S
def Y(z): return 95 - z * S
def path(pts, close=True):
    return 'M' + 'L'.join(f'{X(x):.1f} {Y(z):.1f}' for x, z in pts) + ('Z' if close else '')

def turned(profile):
    pts = smooth(profile, 4)
    return path([(r * 1.1, z) for r, z in pts] + [(-r * 1.1, z) for r, z in pts[::-1]])

for colour, fill, edge, line in (('w', '#f7e8c6', '#3b2615', '#8a6436'), ('b', '#40271a', '#140b06', '#e9cf9f')):
    for name in ['king', 'queen', 'rook', 'bishop', 'knight', 'pawn']:
        body, det = [], []
        hline = lambda z, w: det.append(path([(-w, z), (w, z)], False))
        if name == 'knight':
            body.append(turned(KNIGHT_BASE))
            body.append(path([(x * 1.08, z) for x, z in smooth(HORSE, 4)]))
            det.append(path([(x * 1.08, z) for x, z in smooth(MANE, 4)], False))
            for L in LOCKS: det.append(path([(x * 1.08, z) for x, z in smooth(L, 4)], False))
            det.append(path([(x * 1.08, z) for x, z in smooth(MOUTH, 4)], False))
            c = CHEEK
            det.append(path([(c[0] + c[2] * math.cos(a / 10), c[1] + c[2] * math.sin(a / 10)) for a in range(20, 62, 3)], False))
        else:
            p = LATHE[name]
            if name == 'queen':
                body.append(path([(-.20, .85), (-.25, .955), (-.13, .895), (-.135, 1.01), (-.045, .91), (0, 1.02),
                                  (.045, .91), (.135, 1.01), (.13, .895), (.25, .955), (.20, .85)]))
            if name == 'king':
                c, a = .036, .12
                body.append(path([(-c, .93), (-c, 1.035), (-a, 1.035), (-a, 1.105), (-c, 1.105), (-c, 1.19), (c, 1.19),
                                  (c, 1.105), (a, 1.105), (a, 1.035), (c, 1.035), (c, .93)]))
            if name == 'rook':
                body.append(turned(p[:p.index((.205, .55, 1)) + 1] + [(0, .55, 1)]))
                body.append(path([(-.255, .54), (-.262, .75), (-.165, .75), (-.165, .68), (-.055, .68), (-.055, .75), (.055, .75),
                                  (.055, .68), (.165, .68), (.165, .75), (.262, .75), (.255, .54)]))
                hline(.575, .25)
            else:
                body.append(turned(p))
            if name == 'queen':
                for x, z in ((-.25, .965), (-.135, 1.025), (0, 1.045), (.135, 1.025), (.25, .965)):
                    body.append(f'M{X(x) - 3:.1f} {Y(z):.1f}a3 3 0 1 0 6 0a3 3 0 1 0 -6 0Z')
            if name == 'bishop':
                det.append(path([(.015, .635), (.11, .76)], False))
        hline(.085, .26 if name != 'pawn' else .22); hline(.145, .20 if name != 'pawn' else .17)
        for z, w in dict(king=[(.615, .19), (.875, .19)], queen=[(.605, .18), (.852, .19)], bishop=[(.465, .16)], pawn=[(.392, .14)],
                         rook=[(.47, .15)]).get(name, []):
            hline(z, w)
        o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="256" height="256" viewBox="0 -4 100 104">',
             (f'<g fill="none" stroke="#e6cb98" stroke-width="4.6" stroke-linejoin="round" opacity=".85">' + ''.join(f'<path d="{d}"/>' for d in body) + '</g>') if colour == 'b' else '',
             f'<g fill="{fill}" stroke="{edge}" stroke-width="2.6" stroke-linejoin="round">']
        o += [f'<path d="{d}"/>' for d in body]
        o.append(f'</g><g fill="none" stroke="{line}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">')
        o += [f'<path d="{d}"/>' for d in det]
        o.append('</g>')
        if name == 'knight':
            o.append(f'<circle cx="{X(EYE[0] * 1.08):.1f}" cy="{Y(EYE[1]):.1f}" r="2.3" fill="{line}"/>'
                     f'<circle cx="{X(NOSTRIL[0] * 1.04):.1f}" cy="{Y(NOSTRIL[1]):.1f}" r="1.5" fill="{line}"/>')
        o.append('</svg>')
        open(f'{OUT}/{colour}_{name}.svg', 'w').write(''.join(o))
