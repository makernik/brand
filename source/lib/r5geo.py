"""Round 5 geometry: unit rhombus side s = 1, SVG coords (y down)."""
import math, sys
import paths
from tiles import render_png, poly_d, NAVY, IVORY, COPPER, GRAPHITE
from shapely.geometry import Polygon, LineString, Point
from shapely import affinity
R = math.sqrt(3)/2   # 0.8660
# ---------- Cube Bar ----------
# three 60° rhombi of side 1: top face (pointing left), left face, right face
CB_PTS = [(-3*R/1.5*0.8333, -0.5)]  # placeholder replaced below
A = (-5*R/3, -0.5)           # left tip (60°)
CB_PTS = [(-5*R/3, -0.5), (-2*R/3, 0.0), (-2*R/3, 1.0), (R/3, 0.5), (4*R/3, 1.0), (4*R/3, 0.0), (-2*R/3, -1.0)]
CB_FACETS = [
    [(-5*R/3, -0.5), (-2*R/3, -1.0), (R/3, -0.5), (-2*R/3, 0.0)],   # top
    [(-2*R/3, 0.0), (R/3, -0.5), (R/3, 0.5), (-2*R/3, 1.0)],        # left
    [(R/3, -0.5), (4*R/3, 0.0), (4*R/3, 1.0), (R/3, 0.5)],          # right
]
# ---------- Long Arm ----------
LA_PTS = [(5/3, R/3), (7/6, -2*R/3), (-5/6, -2*R/3), (-4/3, R/3), (-5/6, 4*R/3), (-1/3, R/3)]
def angle_at(pts, i):
    p, v, n = pts[i-1], pts[i], pts[(i+1) % len(pts)]
    a = math.atan2(p[1]-v[1], p[0]-v[0]); b = math.atan2(n[1]-v[1], n[0]-v[0])
    d = abs(math.degrees(a - b)) % 360; d = min(d, 360 - d)
    # convexity via cross product sign relative to polygon orientation
    cr = (v[0]-p[0])*(n[1]-v[1]) - (v[1]-p[1])*(n[0]-v[0])
    return d, cr
def orient_sign(pts):
    return 1 if Polygon(pts).exterior.is_ccw else -1
def trim_acute(pts, w, only=None):
    """replace each convex corner sharper than 90° with a flat of width w (equilateral cut for 60°)."""
    out = []; s = orient_sign(pts)
    for i, v in enumerate(pts):
        d, cr = angle_at(pts, i)
        convex = (cr > 0) == (s > 0)
        if convex and d < 89 and (only is None or i in only):
            p, n = pts[i-1], pts[(i+1) % len(pts)]
            t = w/(2*math.sin(math.radians(d)/2))
            for q in (p, n):
                L = math.dist(v, q); out.append((v[0] + (q[0]-v[0])*t/L, v[1] + (q[1]-v[1])*t/L))
            # keep order prev-side then next-side
        else: out.append(v)
    return out
def push(pts, i, dx, dy):
    pts = list(pts); pts[i] = (pts[i][0] + dx, pts[i][1] + dy); return pts
def microround(g, r):
    return g.buffer(-r, join_style=1, quad_segs=8).buffer(r, join_style=1, quad_segs=8)
def scale_y_region(pts, y0, f):
    return [(x, y0 + (y - y0)*f) if y > y0 else (x, y) for x, y in pts]
# ---------- variants ----------
def cube_variants():
    base = Polygon(CB_PTS)
    B = Polygon(trim_acute(CB_PTS, 0.04))
    # C: optical weight: vertical faces 3% shorter so the faces read equal in weight to the top face; trims; micro-round for stamping
    pc = [(x, y if y <= 0 else y*0.97) for x, y in CB_PTS]
    C = microround(Polygon(trim_acute(pc, 0.04)), 0.02)
    return {'CB-A': ('Geometric', base), 'CB-B': ('Optical · master', B), 'CB-C': ('Stamp cut', C)}
def cube_facets(seam=0.08, trim=0.04):
    """CB-2: the three facets separated by a constant seam; outer acute tips trimmed like CB-B."""
    outer = Polygon(trim_acute(CB_PTS, trim))
    fs = []
    for f in CB_FACETS:
        fs.append(Polygon(f).buffer(-seam/2, join_style=2).union(Polygon(f).intersection(outer).buffer(-seam/2, join_style=2)))
    # seams only inside: rebuild by subtracting seam lines from outer
    lines = [LineString([(-2*R/3, 0.0), (R/3, -0.5)]), LineString([(R/3, -0.5), (R/3, 0.5)]), LineString([(R/3, -0.5), (R/3 + 0.2*R, -0.5 + 0.1)])]
    cut = LineString([(-2*R/3 - 0.1*R, 0.05), (R/3, -0.5)]).buffer(seam/2, cap_style=2, join_style=2).union(
          LineString([(R/3, -0.5 - 0.3), (R/3, 0.5)]).buffer(seam/2, cap_style=2, join_style=2))
    return outer.difference(cut)
def longarm_variants():
    base = Polygon(LA_PTS)
    # B: optical: leg tip overshoots 0.03 below the grid (a 60° point reads short), both acute tips get a 0.04 flat
    pb = push(LA_PTS, 4, 0, 0.03)
    B = Polygon(trim_acute(pb, 0.04))
    # C: bar thinned 4% from the top edge so bar and leg read equal weight, plus micro-round
    pc = [(x, y + 0.04*R if abs(y + 2*R/3) < 1e-6 else y) for x, y in pb]
    C = microround(Polygon(trim_acute(pc, 0.04)), 0.02)
    return {'LA-A': ('Geometric', base), 'LA-B': ('Optical · master', B), 'LA-C': ('Lighter bar · stamp cut', C)}
def mark_svg(g, fill=NAVY, bg=IVORY, size=512, pad=0.16, frame=None, optical_dy=0.0, transparent=False):
    """frame: (cx, cy, side) in mark units; default = bbox square + pad; optical_dy shifts the mark up by a fraction of side."""
    if frame is None:
        x0, y0, x1, y1 = g.bounds; side = max(x1 - x0, y1 - y0)*(1 + 2*pad); cx, cy = (x0 + x1)/2, (y0 + y1)/2
    else: cx, cy, side = frame
    cy = cy + optical_dy*side
    vb = f'{cx - side/2:.4f} {cy - side/2:.4f} {side:.4f} {side:.4f}'
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" width="{size}" height="{size}">']
    if not transparent and bg: o.append(f'<rect x="{cx - side/2:.4f}" y="{cy - side/2:.4f}" width="{side:.4f}" height="{side:.4f}" fill="{bg}"/>')
    o.append(f'<path d="{poly_d(g)}" fill="{fill}" fill-rule="evenodd"/></svg>')
    return ''.join(o)

def frame_for(g, pad=0.16, lift=0.02):
    """optical frame: centred on the area centroid horizontally and between centroid and bbox centre vertically, lifted 2%."""
    x0, y0, x1, y1 = g.bounds; side = max(x1 - x0, y1 - y0)*(1 + 2*pad)
    c = g.centroid; cx = 0.5*(c.x + (x0 + x1)/2); cy = 0.5*(c.y + (y0 + y1)/2) + lift*side
    return (cx, cy, side)
