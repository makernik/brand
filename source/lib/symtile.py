"""Symmetric tilings of polyiamonds on the triangle grid (rotations allowed) via exact cover over orbits."""
import sys, math, itertools, random
from fractions import Fraction as F
import paths
import iamonds as IA
def tri_vs(c): return IA.tri_lat(c)
def cell_of(vs): return IA.cell_from_vertices(vs)
R60 = lambda x, y: (-y, x + y)
REF = lambda x, y: (y, x)
def apply(cells, f): return [cell_of([f(*v) for v in tri_vs(c)]) for c in cells]
def rotk(k):
    def f(x, y):
        for _ in range(k % 6): x, y = R60(x, y)
        return x, y
    return f
class Lat:
    def __init__(s, w1, w2):
        s.w1, s.w2 = w1, w2; s.det = w1[0]*w2[1] - w1[1]*w2[0]
    def red(s, x, y):
        # coefficients
        a = F(x*s.w2[1] - y*s.w2[0], s.det); b = F(s.w1[0]*y - s.w1[1]*x, s.det)
        fa, fb = math.floor(a), math.floor(b)
        return (x - fa*s.w1[0] - fb*s.w2[0], y - fa*s.w1[1] - fb*s.w2[1])
    def rc(s, c):
        x, y = s.red(c[0], c[1]); return (x, y, c[2])
    def residues(s):
        out = set(); n = abs(s.det)
        R = int(abs(s.w1[0]) + abs(s.w2[0]) + abs(s.w1[1]) + abs(s.w2[1]) + 2)
        for x in range(-R, R+1):
            for y in range(-R, R+1):
                out.add(s.red(x, y))
        assert len(out) == n, (len(out), n)
        return sorted(out)
def solve(cells0, lat, group, allow_reflect=True, maxsol=40, seed=0, timeout_nodes=200000, extra=()):
    """group: list of functions (vertex maps) forming the symmetry group about origin."""
    pos = lat.residues()
    forms = set()
    for tag, shp, rf in [('mark', cells0, allow_reflect)] + list(extra):
        for k in range(6):
            forms.add((tag, IA.norm(apply(shp, rotk(k)))))
            if rf: forms.add((tag, IA.norm(apply(apply(shp, REF), rotk(k)))))
    universe = set((x, y, o) for (x, y) in pos for o in (0, 1))
    orbits = {}
    for tag, f in forms:
        for (tx, ty) in pos:
            actual = [(x + tx, y + ty, o) for x, y, o in f]
            pieces = []; cov = set(); ok = True
            for g in group:
                pc = apply(actual, g); key = frozenset(lat.rc(c) for c in pc)
                if len(key) != len(pc): ok = False; break
                if key in [p[0] for p in pieces]: continue
                if cov & key: ok = False; break
                cov |= key; pieces.append((key, pc))
            if not ok: continue
            okey = frozenset(cov)
            orbits.setdefault(okey, [(tag, pc) for _, pc in pieces])
    # algorithm X
    rows = list(orbits.items())
    col = {c: set() for c in universe}
    for i, (cov, _) in enumerate(rows):
        for c in cov: col[c].add(i)
    rnd = random.Random(seed); sols = []; nodes = [0]
    def X(cols_left, partial):
        if nodes[0] > timeout_nodes or len(sols) >= maxsol: return
        nodes[0] += 1
        if not cols_left: sols.append(list(partial)); return
        c = min(cols_left, key=lambda c: len(col[c] & alive[0]))
        cand = list(col[c] & alive[0]); rnd.shuffle(cand)
        for r in cand:
            cov = rows[r][0]
            removed = set()
            for cc in cov:
                removed |= col[cc]
            alive[0] -= removed; partial.append(r)
            X(cols_left - cov, partial)
            partial.pop(); alive[0] |= removed
            if len(sols) >= maxsol: return
    alive = [set(range(len(rows)))]
    X(frozenset(universe), [])
    return [[rows[r][1] for r in s] for s in sols]
def group_of(kind):
    if kind == 'p1': return [rotk(0)]
    if kind == 'p2': return [rotk(0), rotk(3)]
    if kind == 'p3': return [rotk(0), rotk(2), rotk(4)]
    if kind == 'p6': return [rotk(k) for k in range(6)]
    if kind == 'p3m': return [rotk(0), rotk(2), rotk(4)] + [lambda x, y, k=k: rotk(k)(*REF(x, y)) for k in (0, 2, 4)]
    if kind == 'p6m': return [rotk(k) for k in range(6)] + [lambda x, y, k=k: rotk(k)(*REF(x, y)) for k in range(6)]
    if kind == 'cm': return [rotk(0), lambda x, y: REF(x, y)]
def hexlat(a, b): return Lat((a, b), R60(a, b))

HEX = [(0, 0, 0), (-1, 0, 0), (-1, 0, 1), (-1, -1, 1), (0, -1, 0), (0, -1, 1)]
TRI = [(0, 0, 0)]
