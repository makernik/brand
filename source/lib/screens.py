import sys, math, pickle, json, os
import paths
from gallery import *
from shapely.geometry import Polygon, LineString
from PIL import ImageFont
FONT = paths.SPACE_MONO
GAL = {mk: pickle.load(open(os.path.join(paths.DATA, f'gal_{mk}.pkl'), 'rb')) for mk in ('bar', 'longarm', 'cube')}
REFL = pickle.load(open(os.path.join(paths.DATA, 'refl.pkl'), 'rb'))
def from_sol(sol, w1c, w2c):
    polys = []
    for orbit in sol:
        for tag, pc in orbit:
            if tag == 'mark': polys.append((cells_poly(pc), pc))
    return polys, P(*w1c), P(*w2c)
def rhombi(cells):
    """split a 6-cell cube bar into its 3 rhombi (pairs of adjacent up/down)."""
    S = set(cells); ups = [c for c in cells if c[2] == 0]
    def nbrs(u):
        x, y, _ = u; return [(x, y, 1), (x-1, y, 1), (x, y-1, 1)]
    import itertools
    for choice in itertools.product(*[[d for d in nbrs(u) if d in S] for u in ups]):
        if len(set(choice)) == len(ups):
            types = [nbrs(u).index(d) for u, d in zip(ups, choice)]
            return [[u, d] for u, d in zip(ups, choice)], types
    return None, None
def placed(polys, w1, w2, R, N=60):
    out = []
    for i in range(-N, N+1):
        for j in range(-N, N+1):
            tx, ty = i*w1[0] + j*w2[0], i*w1[1] + j*w2[1]
            if math.hypot(tx, ty) > R + 40: continue
            for g, pc in polys:
                c = g.centroid
                if math.hypot(c.x + tx, c.y + ty) > R: continue
                out.append((affinity.translate(g, tx, ty), pc, (tx, ty)))
    return out
def ring_accent(pl, at=(0, 0), win=6):
    from shapely.geometry import box
    B = box(at[0]-win, at[1]-win, at[0]+win, at[1]+win)
    U = unary_union([g for g, _, _ in pl if g.intersects(B)])
    V = B.difference(U.buffer(1e-6, join_style=2))
    vs = [v for v in getattr(V, 'geoms', [V]) if v.area > 0.3 and v.within(B.buffer(-0.01))]
    if not vs: return set()
    mx = max(v.area for v in vs); vs = [v for v in vs if v.area > 0.7*mx]
    v = min(vs, key=lambda v: math.hypot(v.centroid.x - at[0], v.centroid.y - at[1]))
    return {k for k, (g, _, _) in enumerate(pl) if g.distance(v) < 0.02}
def svg(polys, w1, w2, W, H, sc, gap, stone, void, rot=0, accent=None, acc=None, seams=False, seam_w=0.07):
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}"><rect width="{W}" height="{H}" fill="{void}"/><g transform="translate({W/2},{H/2}) rotate({rot}) scale({sc},{sc})">']
    R = math.hypot(W, H)/2/sc + 3
    pl = placed(polys, w1, w2, R)
    A = set()
    if accent and acc:
        kind = acc[0]
        if kind == 'ring': A = ring_accent(pl, acc[1] if len(acc) > 1 else (0, 0))
        elif kind == 'near': A = {k for k, (g, _, _) in enumerate(pl) if math.hypot(g.centroid.x - acc[2][0], g.centroid.y - acc[2][1]) < acc[1]}
        elif kind == 'vertex':
            from shapely.geometry import Point
            best = None
            for x in range(-3, 4):
                for y in range(-3, 4):
                    v = Point(*P(x, y)); ks = {k for k, (g, _, _) in enumerate(pl) if g.distance(v) < 0.05 and g.centroid.distance(v) < 1.0}
                    sc_ = (len(ks), -math.hypot(v.x, v.y))
                    if best is None or sc_ > best[0]: best = (sc_, ks)
            A = best[1]
        elif kind == 'one':
            A = {min(range(len(pl)), key=lambda k: math.hypot(pl[k][0].centroid.x - acc[1][0], pl[k][0].centroid.y - acc[1][1]))}
    for k, (g, pc, t) in enumerate(pl):
        s = g.buffer(-gap/2, join_style=2)
        o.append(f'<path d="{poly_d(s)}" fill="{accent if k in A else stone}"/>')
        if seams and pc:
            rh, _ = rhombi(pc)
            if rh:
                for r in rh:
                    rp = affinity.translate(cells_poly(r), *t); inter = rp.boundary.intersection(s.buffer(-1e-6, join_style=2))
                    if not inter.is_empty:
                        o.append(f'<path d="{line_d(inter)}" stroke="{void}" stroke-width="{seam_w}" fill="none"/>')
    o.append('</g></svg>'); return ''.join(o)
def line_d(geom):
    parts = getattr(geom, 'geoms', [geom]); out = []
    for gg in parts:
        if gg.geom_type == 'LineString':
            cs = list(gg.coords); out.append('M' + ' L'.join(f'{x:.3f},{y:.3f}' for x, y in cs))
        elif hasattr(gg, 'geoms'): out.append(line_d(gg))
    return ' '.join(out)
def near(r, c=(0, 0)): return lambda x, y, pc: math.hypot(x - c[0], y - c[1]) < r
