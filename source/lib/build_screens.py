import sys
from screens import *
import paths
def gal(mk, k):
    kind, ab, ex, n, s, w1, w2 = GAL[mk][k]; return from_sol(s, w1, w2)
def refl(mk, k):
    kind, ab, ex, n, s, w1, w2 = REFL[mk][k]; return from_sol(s, w1, w2)
def keyed():
    from build_r3 import nbar_keyed
    pts, u, v = nbar_keyed(tw=0.1)
    g = Polygon([(x/100, y/100) for x, y in pts]); return [(g, None)], (u[0]/100, u[1]/100), (v[0]/100, v[1]/100)
def trans(mk, w1, w2, cells):
    return from_sol([[('mark', cells)]], w1, w2)
SPECS = [
 # mark, id, title, symmetry, builder, sc, gap, rot, accent fn, seams
 ('nbar', 'n1', 'Keyed bond', 'translation only', keyed, 54, 0.14, 0, ('one', (0, 0)), False),
 ('nbar', 'n2', 'Hex rosette', '6-fold rotation · hex voids', lambda: gal('bar', 94), 48, 0.16, 0, ('ring',), False),
 ('nbar', 'n3', 'Star lattice', '3-fold rotation · triangle voids', lambda: gal('bar', 63), 48, 0.16, 0, ('ring',), False),
 ('nbar', 'n4', 'Herringbone', 'mirror reflection · triangle voids', lambda: refl('bar', 31), 48, 0.16, 30, ('ring',), False),
 ('nbar', 'n5', 'Woven cubes', '6-fold rotation · solid, seams only', lambda: gal('bar', 96), 48, 0.16, 0, ('near', 2.6, (0, 0)), False),
 ('longarm', 'l1', 'Long Arm bond', 'translation only', lambda: trans('longarm', (2, 1), (-1, 1), [(0, 0, 1), (0, 1, 0), (0, 1, 1), (1, 1, 0), (1, 1, 1), (2, 1, 0)]), 48, 0.16, 0, ('one', (0, 0)), False),
 ('longarm', 'l2', 'Honeycomb jaali', '3-fold rotation · triangle voids', lambda: gal('longarm', 52), 48, 0.16, 0, ('ring',), False),
 ('longarm', 'l3', 'Y labyrinth', '3-fold rotation · solid, seams only', lambda: gal('longarm', 58), 44, 0.16, 0, ('near', 1.7, (0, 0)), False),
 ('longarm', 'l4', 'Pinwheel star', '6-fold rotation · triangle voids', lambda: gal('longarm', 68), 44, 0.16, 0, ('ring',), False),
 ('longarm', 'l5', 'Arrow herringbone', 'mirror reflection', lambda: refl('longarm', 2), 44, 0.16, 30, ('one', (0, 0)), False),
 ('cube', 'c1', 'Tumbling blocks', 'translation only · facet seams', lambda: trans('cube', (1, 1), (-1, 2), [(0, 1, 1), (1, 0, 0), (1, 0, 1), (1, 1, 0), (1, 1, 1), (1, 2, 0)]), 54, 0.16, 0, ('one', (0, 0)), True),
 ('cube', 'c2', 'Hex cloister', 'rotation · hex voids (stars read 6-fold)', lambda: gal('cube', 7), 48, 0.16, 0, ('vertex',), True),
 ('cube', 'c3', 'Trefoil voids', '3-fold rotation · triangle voids', lambda: gal('cube', 28), 48, 0.16, 0, ('ring',), True),
 ('cube', 'c4', 'Cube pinwheel', '6-fold rotation · triangle voids', lambda: gal('cube', 36), 44, 0.16, 0, ('ring',), True),
 ('cube', 'c5', 'Mirrored steps', 'mirror reflection · triangle voids', lambda: refl('cube', 4), 48, 0.16, 30, ('ring',), True),
]
def render_screen(spec, W=900, H=600):
    mk, sid, title, sym, b, sc, gap, rot, acc, seams = spec
    polys, w1, w2 = b()
    outs = []
    for nm, st, vd, ac in [('ivory', IVORY, NAVY, None), ('navy', NAVY, IVORY, None), ('copper', IVORY, NAVY, COPPER)]:
        p = f'screens/{sid}-{nm}.png'
        render_png(svg(polys, w1, w2, W, H, sc, gap, st, vd, rot=rot, accent=ac, acc=acc, seams=seams), p, w=W, h=H); outs.append(p)
    return outs
if __name__ == '__main__':
    only = sys.argv[1:]
    for sp in SPECS:
        if only and sp[1] not in only: continue
        render_screen(sp); print(sp[1])
