from pat import *
from common import titled, hstack, vstack, svg2im
from shapely import affinity
from shapely.geometry import Polygon as SP
JOINT = IVORY
def colour(nm, g, n, oi, k, mode='duo', centre_star=False):
    if mode == 'mono':
        return None if n in 'HRT' else NAVY
    if n == 'H': return IVORY
    if n == 'R':
        if centre_star and math.hypot(g.centroid.x, g.centroid.y) < 2.4: return COPPER
        return IVORY
    if nm in ('weave', 'weave2'): return [NAVY, GRAPHITE][oi % 2] if nm == 'weave' else [NAVY, GRAPHITE][oi % 2]
    if nm == 'rings': return [NAVY, GRAPHITE][oi % 2]
    return NAVY
def render(nm, idx, win, W, mode='duo', centre_star=False, joint=1.0, bg=IVORY, carve=0.0):
    T, sol, Y, ng = tiling(nm, idx); it = expand(T, sol, Y, win)
    items = []
    for g, n, oi, k, t in it:
        c = colour(nm, g, n, oi, k, mode, centre_star)
        if c is None: continue
        gg = g.buffer(-carve, join_style=2) if carve else g
        items.append((gg.intersection(win), c, None if carve else JOINT, joint))
    im, _ = svg_png(items, win, W, bg=bg); return im
def family():
    W, H = 316, 236
    def cell(nm, idx, span, mode='duo', carve=0.0, title=''):
        hw = span/2; win = box(-hw, -hw*H/W, hw, hw*H/W)
        return titled(render(nm, idx, win, W, mode, carve=carve, joint=0.8 if span > 14 else 1.2), title, bar=GRAPHITE, h=22)
    rows = [
      [cell('weave2', 0, 26, title='weave · dense · 0% open'), cell('weave', 0, 14, title='weave · medium · two tone'), cell('weave2', 0, 8, title='weave · large · two tone'), cell('weave', 0, 14, carve=0.06, mode='mono', title='weave · one colour, carved')],
      [cell('jaali', 0, 26, title='jaali · dense · 25% open'), cell('hexring', 0, 14, title='jaali rings · medium · 14% open'), cell('rings', 0, 14, title='jaali knots · sparse · 50% open'), cell('jaali', 0, 14, carve=0.06, mode='mono', title='jaali · one colour, carved')],
      [cell('star', 0, 26, title='star · dense · 50% open'), cell('star', 0, 14, title='star · medium'), cell('star', 1, 14, title='star rosette · large'), cell('star', 1, 14, carve=0.06, mode='mono', title='star · one colour, carved')],
    ]
    labs = ['A · WEAVE: the mark alone, p6', 'B · JAALI: mark + hexagon void', 'C · STAR: mark + rhombus, p6']
    out = []
    for lab, r in zip(labs, rows): out.append(titled(hstack(r, 8, 'white'), lab, h=24))
    return vstack(out, 10, 'white')
def composition():
    # (a) star reveal at architectural scale
    win = box(-13, -5.2, 13, 5.2); a = titled(render('star', 1, win, 1300, centre_star=True, joint=1.4), 'star reveal: the ivory rosettes are negative space between marks; copper fills one of them', h=24)
    # (b) azulejo logic: one rhombic tile, then 3 x 3 tiles with grout
    T, sol, Y, ng = tiling('star', 1)
    A, B = xy(*T.A), xy(*T.B)
    tile = SP([(0, 0), A, (A[0] + B[0], A[1] + B[1]), B])
    it = expand(T, sol, Y, box(-12, -12, 18, 18))
    def tile_items(dx, dy, inset):
        t = affinity.translate(tile, dx, dy).buffer(-inset, join_style=2); out = []
        for g, n, oi, k, tt in it:
            c = '#A9A7A1' if n == 'R' else NAVY
            gg = g.intersection(t)
            if gg.is_empty: continue
            out.append((gg, c, IVORY, 0.8))
        return out, t
    one, t0 = tile_items(0, 0, 0)
    w1 = box(-0.6, -0.6, A[0] + B[0] + 0.6, B[1] + 0.6)
    im1, _ = svg_png(one + [(t0, None, COPPER, 2.0)], w1, 380)
    items = []
    for m in range(-2, 2):
        for n in range(-2, 2):
            dx = m*A[0] + n*B[0]; dy = m*A[1] + n*B[1]
            ii, tt = tile_items(dx, dy, 0.09); items += ii
    w2 = box(-7.2, -2.9, 7.2, 2.9)
    im2, _ = svg_png([(g.intersection(w2), c, s, sw) for g, c, s, sw in items], w2, 910, bg=IVORY)
    b = titled(hstack([im1, im2], 10, IVORY), 'tile logic: one rhombic tile, 6u a side (left), holds no whole rosette; the rosette (grey) forms only where four tiles meet (right)', h=24)
    return vstack([a, b], 10, 'white')
def verification():
    out = {}
    for nm, idx in [('weave', 0), ('weave2', 0), ('jaali', 0), ('rings', 0), ('hexring', 0), ('star', 0), ('star', 1)]:
        v = verify(nm, idx); out[f'{nm}-{idx}'] = v
    return out
if __name__ == '__main__':
    pass
