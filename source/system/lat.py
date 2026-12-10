"""Triangular lattice toolkit for the MakerNik system. Cells (i,j,t): t=0 up, t=1 down.
Vertex (i,j) -> i*e1 + j*e2, e1=(1,0), e2=(1/2, sqrt3/2). Unit = u, the mark's rhombus side."""
import math, random
from shapely.geometry import Polygon, Point
from shapely.ops import unary_union
S3 = math.sqrt(3)/2
def xy(i, j): return (i + 0.5*j, S3*j)
def verts(c):
    i, j, t = c
    return [(i, j), (i+1, j), (i, j+1)] if t == 0 else [(i+1, j), (i+1, j+1), (i, j+1)]
def cell_of(vs):
    si = sum(v[0] for v in vs); sj = sum(v[1] for v in vs)
    if si % 3 == 1: return ((si-1)//3, (sj-1)//3, 0)
    return ((si-2)//3, (sj-2)//3, 1)
def rot_v(v, k=1):
    i, j = v
    for _ in range(k % 6): i, j = -j, i+j
    return (i, j)
def mir_v(v):  # mirror across the x axis... use reflection (i,j)->(i+j,-j)
    i, j = v; return (i+j, -j)
def rot_c(c, k=1): return cell_of([rot_v(v, k) for v in verts(c)])
def mir_c(c): return cell_of([mir_v(v) for v in verts(c)])
def tr_c(c, di, dj): return (c[0]+di, c[1]+dj, c[2])
def cpoly(c): return Polygon([xy(*v) for v in verts(c)])
def cells_in(poly, rng=12):
    out = []
    for i in range(-rng, rng):
        for j in range(-rng, rng):
            for t in (0, 1):
                c = (i, j, t); p = cpoly(c)
                if poly.contains(p.centroid): out.append(c)
    return out
def normal(cells):
    """translate so min (j, i) anchor is canonical; return frozenset"""
    mj = min(c[1] for c in cells); mi = min(c[0] for c in cells if c[1] == mj)
    return frozenset(tr_c(c, -mi, -mj) for c in cells)
# --- the locked mark, pure lattice version ('<', y up). P0 at the origin.
MARK_PTS = [(0, 0), (-1, 0), (-2, -2*S3), (-1.5, -3*S3), (-0.5, -3*S3), (-1, -2*S3)]
MARK = frozenset(cells_in(Polygon(MARK_PTS)))
HEX = frozenset(cells_in(Polygon([xy(*rot_v((1, 0), k)) for k in range(6)])))  # hexagon of side 1 about origin
TRI = frozenset([(0, 0, 0)])
RHO = frozenset([(0, 0, 0), (0, 0, 1)])
def orients(shape, mirror=False):
    out = []
    for m in ([False, True] if mirror else [False]):
        for k in range(6):
            s = [mir_c(c) for c in shape] if m else list(shape)
            s = normal([rot_c(c, k) for c in s])
            if s not in [o for o, _ in out]: out.append((s, (k, m)))
    return out
class Torus:
    def __init__(self, p, q):
        self.p, self.q = p, q; self.A = (p, q); self.B = rot_v((p, q)); self.D = p*(p+q) + q*q
    def red(self, v):
        i, j = v; p, q, D = self.p, self.q, self.D
        m = ((p+q)*i + q*j)//D; n = (-q*i + p*j)//D
        return (i - m*self.A[0] - n*self.B[0], j - m*self.A[1] - n*self.B[1])
    def redc(self, c):
        i, j = self.red((c[0], c[1])); return (i, j, c[2])
    def cells(self):
        S = set()
        R = 3*(abs(self.p) + abs(self.q)) + 3
        for i in range(-R, R):
            for j in range(-R, R):
                for t in (0, 1): S.add(self.redc((i, j, t)))
        assert len(S) == 2*self.D, (len(S), self.D); return sorted(S)
def solve(X, Y, solution=None, limit=1, out=None, shuffle=None):
    """Knuth's Algorithm X (dict version). X: col -> set(rows); Y: row -> list(cols)."""
    if out is None: out = []
    if solution is None: solution = []
    if not X: out.append(list(solution)); return out
    c = min(X, key=lambda c: len(X[c]))
    rows = list(X[c])
    if shuffle: shuffle.shuffle(rows)
    for r in rows:
        solution.append(r); cols = select(X, Y, r)
        solve(X, Y, solution, limit, out, shuffle)
        if len(out) >= limit: deselect(X, Y, r, cols); solution.pop(); return out
        deselect(X, Y, r, cols); solution.pop()
    return out
def select(X, Y, r):
    cols = []
    for j in Y[r]:
        for i in X[j]:
            for k in Y[i]:
                if k != j: X[k].remove(i)
        cols.append(X.pop(j))
    return cols
def deselect(X, Y, r, cols):
    for j in reversed(Y[r]):
        X[j] = cols.pop()
        for i in X[j]:
            for k in Y[i]:
                if k != j: X[k].add(i)
def tile_search(T, pieces, sym=1, limit=1, seed=None, need=None, centre=(0, 0)):
    """pieces: dict name -> shape (frozenset cells). sym: 1 (translations only), 3 or 6 (rotation orbit about the origin vertex).
    Each row = an orbit of placements; must cover each torus cell exactly once.
    need: dict name -> min count (enforced post hoc)."""
    cells = T.cells(); idx = {c: n for n, c in enumerate(cells)}
    Y = {}
    for name, shape in pieces.items():
        for s, o in orients(shape):
            for (ci, cj, ct) in cells:
                for anchor in s:
                    # put shape so that 'anchor' lands on cell
                    di, dj = ci - anchor[0], cj - anchor[1]
                    if anchor[2] != ct: continue
                    pl = [tr_c(c, di, dj) for c in s]
                    orbit = []
                    step = 6//sym
                    for k in range(0, 6, step): orbit += [T.redc(rot_c(c, k)) for c in pl]
                    if len(set(orbit)) != len(orbit):
                        if set(orbit) != set(T.redc(c) for c in pl): continue
                        orbit = [T.redc(c) for c in pl]
                    key = frozenset(orbit)
                    if key in Y: continue
                    Y[key] = (name, pl, o)
    rows = {k: list(k) for k in Y}
    X = {c: set() for c in cells}
    for k, cs in rows.items():
        for c in cs: X[c].add(k)
    if any(len(v) == 0 for v in X.values()): return [], Y
    sols = solve(X, rows, limit=limit, shuffle=random.Random(seed) if seed is not None else None)
    return sols, Y
def verify_cover(T, placements):
    """placements: list of cell lists (already reduced). True if every torus cell covered exactly once."""
    cnt = {}
    for pl in placements:
        for c in pl: c = T.redc(c); cnt[c] = cnt.get(c, 0) + 1
    cells = T.cells()
    gaps = [c for c in cells if cnt.get(c, 0) == 0]; over = [c for c, n in cnt.items() if n > 1]
    return dict(cells=len(cells), covered=sum(cnt.values()), gaps=len(gaps), overlaps=len(over))
class TorusG(Torus):
    """general period lattice A, B (lattice coords)."""
    def __init__(self, A, B):
        self.A, self.B = A, B; self.D = A[0]*B[1] - A[1]*B[0]; assert self.D > 0
    def red(self, v):
        i, j = v; A, B, D = self.A, self.B, self.D
        m = (B[1]*i - B[0]*j)//D; n = (-A[1]*i + A[0]*j)//D
        return (i - m*A[0] - n*B[0], j - m*A[1] - n*B[1])
    def cells(self):
        S = set(); R = 2*(abs(self.A[0])+abs(self.A[1])+abs(self.B[0])+abs(self.B[1])) + 3
        for i in range(-R, R):
            for j in range(-R, R):
                for t in (0, 1): S.add(self.redc((i, j, t)))
        assert len(S) == 2*self.D; return sorted(S)
