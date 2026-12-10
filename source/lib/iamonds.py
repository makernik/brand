import math, json, sys
S3 = math.sqrt(3)/2
def P(x, y): return (x + 0.5*y, S3*y)
def tri(c):
    x, y, o = c
    return [P(x, y), P(x+1, y), P(x, y+1)] if o == 0 else [P(x+1, y), P(x+1, y+1), P(x, y+1)]
def nbrs(c):
    x, y, o = c
    return [(x, y, 1), (x-1, y, 1), (x, y-1, 1)] if o == 0 else [(x, y, 0), (x+1, y, 0), (x, y+1, 0)]
def norm(cells):
    mx = min(x for x, y, o in cells); my = min(y for x, y, o in cells)
    return tuple(sorted((x-mx, y-my, o) for x, y, o in cells))
# rotation by 60deg about origin on triangle lattice: map via vertex coords
def transform(cells, f):
    out = []
    for c in cells:
        vs = [f(*vv) for vv in tri_lat(c)]
        out.append(cell_from_vertices(vs))
    return norm(out)
def tri_lat(c):
    x, y, o = c
    return [(x, y), (x+1, y), (x, y+1)] if o == 0 else [(x+1, y), (x+1, y+1), (x, y+1)]
def cell_from_vertices(vs):
    xs = sorted(vs)
    mx = min(v[0] for v in vs); my = min(v[1] for v in vs)
    s = set(vs)
    if s == {(mx, my), (mx+1, my), (mx, my+1)}: return (mx, my, 0)
    # down triangle: (x+1,y),(x+1,y+1),(x,y+1): min x = x, min y = y
    if s == {(mx+1, my), (mx+1, my+1), (mx, my+1)}: return (mx, my, 1)
    raise ValueError(vs)
rot60 = lambda x, y: (-y, x + y)   # lattice coords: rotate 60deg
refl = lambda x, y: (y, x)
def free_key(cells):
    forms = []
    cur = cells
    for r in range(6):
        cur = transform(cur, rot60); forms.append(cur); forms.append(transform(cur, refl))
    return min(forms)
def enumerate_free(nmax):
    level = {norm([(0, 0, 0)])}
    allf = {1: level}
    for n in range(2, nmax+1):
        new = set()
        for p in level:
            ps = set(p)
            for c in p:
                for nb in nbrs(c):
                    if nb not in ps: new.add(norm(list(ps | {nb})))
        level = new; allf[n] = level
    free = {}
    for n, fs in allf.items():
        keys = {}
        for f in fs: keys.setdefault(free_key(f), f)
        free[n] = list(keys.values())
    return free
def residues_ok(cells, a, b, d):
    seen = set()
    for x, y, o in cells:
        j = y // d; yy = y - j*d; xx = (x - j*b) % a
        k = (xx, yy, o)
        if k in seen: return False
        seen.add(k)
    return True
def lattice_tilings(cells):
    n = len(cells); ups = sum(1 for c in cells if c[2] == 0)
    if 2*ups != n: return []
    k = n // 2; out = []
    for a in range(1, k+1):
        if k % a: continue
        d = k // a
        for b in range(a):
            if residues_ok(cells, a, b, d): out.append((a, b, d))
    return out
def has_hole(cells):
    from shapely.geometry import Polygon
    from shapely.ops import unary_union
    U = unary_union([Polygon(tri(c)) for c in cells]).buffer(1e-9).buffer(-1e-9)
    return U.geom_type != 'Polygon' or len(U.interiors) > 0
if __name__ == '__main__':
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 8
    free = enumerate_free(nmax); res = []
    for n in range(2, nmax+1):
        cnt = 0
        for f in free[n]:
            L = lattice_tilings(f)
            if L and not has_hole(f): res.append(dict(n=n, cells=f, lat=L[0])); cnt += 1
        print(n, len(free[n]), 'translational:', cnt)
    json.dump(res, open('iamonds.json', 'w'))
