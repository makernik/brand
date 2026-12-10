import sys, math
import paths
from build_screens import gal
import screens as S4
from r5geo import *
from shapely.ops import unary_union
def norm_shape(g):
    g = g.simplify(1e-6); c = g.centroid
    pts = [(round(x - c.x, 2), round(y - c.y, 2)) for x, y in list(g.exterior.coords)[:-1]]
    return frozenset(pts)
def find_align(polys, target):
    """find (theta, mirror) so that some screen piece equals target polygon shape."""
    T = norm_shape(target)
    for mir in (False, True):
        for k in range(12):
            for g, pc in polys:
                h = affinity.scale(g, -1, 1, origin=(0, 0)) if mir else g
                h = affinity.rotate(h, 30*k, origin=(0, 0))
                if norm_shape(h) == T: return 30*k, mir
    return None
def layout(key, target, radius=14):
    polys, w1, w2 = gal(*key)
    th, mir = find_align(polys, target)
    pl = S4.placed(polys, w1, w2, radius)
    out = []
    for g, pc, t in pl:
        h = affinity.scale(g, -1, 1, origin=(0, 0)) if mir else g
        h = affinity.rotate(h, th, origin=(0, 0)); out.append((h, pc))
    T = norm_shape(target)
    cands = [h for h, pc in out if norm_shape(h) == T]
    ctr = min(cands, key=lambda h: math.hypot(h.centroid.x, h.centroid.y)).centroid
    # target piece moved to centre, placed so that it coincides with the master position
    tc = target.centroid
    dx, dy = tc.x - ctr.x, tc.y - ctr.y
    def tf(g, t=(0, 0)):
        h = affinity.translate(g, *t)
        h = affinity.scale(h, -1, 1, origin=(0, 0)) if mir else h
        return affinity.translate(affinity.rotate(h, th, origin=(0, 0)), dx, dy)
    out2 = []
    for (h, pc), (g, _, t) in zip(out, pl): out2.append((affinity.translate(h, dx, dy), pc, t))
    return [(h, pc) for h, pc, t in out2], (th, mir, tf, [t for _, _, t in out2])
def carve(g, joint, trim=0.04, rnd=0.03):
    pts = list(g.simplify(1e-6).exterior.coords)[:-1]
    if Polygon(pts).exterior.is_ccw is False: pass
    t = Polygon(trim_acute(pts, trim)) if trim else Polygon(pts)
    s = t.buffer(-joint/2, join_style=2)
    return s.buffer(-rnd, join_style=1).buffer(rnd, join_style=1) if rnd else s
def open_ratio(pieces, joint, box=4.0):
    from shapely.geometry import box as B
    win = B(-box, -box, box, box)
    stone = unary_union([carve(g, joint) for g, _ in pieces if g.intersects(win)]).intersection(win)
    return 1 - stone.area/win.area
def svg_scene(items, W, H, sc, bg, cx=0, cy=0):
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}"><rect width="{W}" height="{H}" fill="{bg}"/><g transform="translate({W/2},{H/2}) scale({sc}) translate({-cx},{-cy})">']
    for g, attrs in items: o.append(f'<path d="{poly_d(g)}" {attrs}/>')
    o.append('</g></svg>'); return ''.join(o)
