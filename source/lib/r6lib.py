"""Round 6: 60°-grid lettering (L60) + Long Arm integration. Lattice coords (a,b): cart = (a + b/2, b*R), y up."""
import math, sys
import paths
from tiles import render_png, poly_d, NAVY, IVORY, COPPER, GRAPHITE
from shapely.geometry import Polygon, LineString, MultiPolygon, box
from shapely.ops import unary_union
from shapely import affinity
R = math.sqrt(3)/2
def C(a, b): return (a + b/2, b*R)
def LP(*pts): return Polygon([C(a, b) for a, b in pts])
# lattice transforms
def rot60(p): a, b = p; return (-b, a + b)
def flipy(p): a, b = p; return (a + b, -b)
def flipx(p): a, b = p; return (-a - b, b)
# Long Arm in lattice (y up), D at origin: F A B C D E  (round-5 master geometry, unit side 1)
LA = [(-1, 0), (-1, 1), (1, 1), (2, 0), (0, 0), (0, -1)]
def la_pts(k=2, rot=0, fy=False, fx=False, at=(0, 0), anchor=None):
    pts = [(a*k, b*k) for a, b in LA]
    if fy: pts = [flipy(p) for p in pts]
    if fx: pts = [flipx(p) for p in pts]
    for _ in range(rot % 6): pts = [rot60(p) for p in pts]
    if anchor is not None:  # anchor = index of vertex to place at `at`
        ax, ay = pts[anchor]; pts = [(a - ax + at[0], b - ay + at[1]) for a, b in pts]
    else: pts = [(a + at[0], b + at[1]) for a, b in pts]
    return pts
def la_poly(**kw): return LP(*la_pts(**kw))
def corner_dirs(pts):
    """for each vertex: interior angle (deg) and bisector direction (deg) in cart."""
    P = Polygon([C(*p) for p in pts]); ccw = P.exterior.is_ccw; out = []
    cs = [C(*p) for p in pts]; n = len(cs)
    for i in range(n):
        p, v, q = cs[i-1], cs[i], cs[(i+1) % n]
        a1 = math.atan2(p[1]-v[1], p[0]-v[0]); a2 = math.atan2(q[1]-v[1], q[0]-v[0])
        test = Point = None
        from shapely.geometry import Point
        bis = math.atan2(math.sin(a1) + math.sin(a2), math.cos(a1) + math.cos(a2))
        probe = Point(v[0] + 0.01*math.cos(bis), v[1] + 0.01*math.sin(bis))
        ang = math.degrees(abs((a1 - a2 + math.pi) % (2*math.pi) - math.pi))
        if not P.contains(probe): ang = 360 - ang; bis += math.pi
        out.append((round(ang), round(math.degrees(bis)) % 360))
    return out
# ---------------- L60 lettering: stroke 2, x-height 10 rows, ascender 14 rows ----------------
H, ASC, W = 10, 14, 2
def stem(a0, b0, b1): return LP((a0, b0), (a0 + W, b0), (a0 + W, b1), (a0, b1))
def bar(a0, a1, b0, chamfer_right=False, chamfer_left=False):
    """horizontal bar rows b0..b0+2 from a0 to a1 (at bottom edge). right end '/' unless chamfer_right ('\\')."""
    bl, br = (a0, b0), (a1, b0)
    tl = (a0 - W, b0 + W) if chamfer_left else (a0, b0 + W)
    tr = (a1 - W, b0 + W) if chamfer_right else (a1, b0 + W)
    return LP(bl, br, tr, tl)
def glyph(ch):
    """returns (shapely geom, advance in lattice a at baseline) -- each glyph starts at a=0."""
    if ch == 'm':
        g = unary_union([stem(0, 0, H), bar(0, 10, H - 2, chamfer_right=True), stem(4, 0, H - 2), stem(8, 0, H - 2)]); adv = 10
    elif ch == 'n':
        g = unary_union([stem(0, 0, H), bar(0, 6, H - 2, chamfer_right=True), stem(4, 0, H - 2)]); adv = 6
    elif ch == 'r':
        g = unary_union([stem(0, 0, H), bar(0, 5, H - 2, chamfer_right=True)]); adv = 5
    elif ch == 'a':
        g = unary_union([bar(0, 6, H - 2, chamfer_right=True), stem(4, 0, H - 2), bar(0, 6, 0), stem(0, 0, 6), bar(0, 6, 4)]); adv = 6
    elif ch == 'e':
        g = unary_union([stem(0, 0, H), bar(0, 6, H - 2, chamfer_right=True), stem(4, 4, H - 2), bar(0, 6, 4), bar(0, 6, 0, chamfer_right=False)]); adv = 6
    elif ch == 'i':
        g = unary_union([stem(0, 0, H), LP((0, 12), (2, 12), (2, 14), (0, 14))]); adv = 2
    elif ch == 'k':   # native L60 k: stem + '/' arm + '\\' leg
        leg = LP((2, 4), (2, 6), (8, 0), (6, 0)); arm = LP((4, 4), (6, 2), (6, H), (4, H))
        g = unary_union([stem(0, 0, ASC), leg, arm]); adv = 8
    elif ch == 'l':
        g = stem(0, 0, ASC); adv = 2
    else: raise KeyError(ch)
    return g, adv
def word(text, track=2, x0=0):
    parts = []; a = x0; boxes = []
    for ch in text:
        g, adv = glyph(ch); parts.append(affinity.translate(g, *C(a, 0))); boxes.append((ch, a, adv)); a += adv + track
    return parts, boxes, a - track
def seam_cut(g, lines, w=0.32):
    cut = unary_union([LineString([C(*p), C(*q)]).buffer(w/2, cap_style=2) for p, q in lines])
    return g.difference(cut)
def svg_of(items, pad=2.0, bg=IVORY, size_w=1200, extra='', bounds=None):
    """items: list of (geom, fill). renders y-up geometry flipped."""
    U = unary_union([g for g, _ in items])
    x0, y0, x1, y1 = bounds or U.bounds
    x0 -= pad; y0 -= pad; x1 += pad; y1 += pad
    w, h = x1 - x0, y1 - y0; H_px = size_w*h/w
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x0:.3f} {-y1:.3f} {w:.3f} {h:.3f}" width="{size_w}" height="{H_px:.0f}">']
    if bg: o.append(f'<rect x="{x0}" y="{-y1}" width="{w}" height="{h}" fill="{bg}"/>')
    o.append('<g transform="scale(1,-1)">')
    for g, fill in items: o.append(f'<path d="{poly_d(g)}" fill="{fill}" fill-rule="evenodd"/>')
    o.append(extra + '</g></svg>'); return ''.join(o), int(H_px)
