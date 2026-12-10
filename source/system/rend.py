import math, io, cairosvg
from PIL import Image, ImageDraw, ImageFont
from shapely.geometry import Polygon, box
from shapely.ops import unary_union
from lat import *
NAVY, IVORY, COPPER, GRAPHITE = '#192A3A', '#E9E4DA', '#9B6347', '#41464A'
def piece_poly(cells): return unary_union([cpoly(c) for c in cells]).buffer(1e-9).buffer(-1e-9)
def expand(T, sol, Y, win, extra=None):
    """sol rows -> list of (poly, name, orbit_index, k_in_orbit, translation) clipped to window (list of shapely)"""
    out = []
    A, B = xy(*T.A), xy(*T.B)
    R = 0
    span = max(win.bounds[2]-win.bounds[0], win.bounds[3]-win.bounds[1])
    R = int(span/ min(math.hypot(*A), math.hypot(*B))) + 3
    base = []
    for oi, row in enumerate(sol):
        name, pl, o = Y[row]
        cells = list(row)
        # split orbit into connected pieces of size len(pl)
        n = len(pl); sym = len(cells)//n
        if sym == 1: base.append((pl, name, oi, 0)); continue
        for k in range(sym):
            step = 6//sym
            pk = [rot_c(c, k*step) for c in pl]
            base.append((pk, name, oi, k))
    for pk, name, oi, k in base:
        P = piece_poly(pk)
        for m in range(-R, R+1):
            for nn in range(-R, R+1):
                dx = m*A[0] + nn*B[0]; dy = m*A[1] + nn*B[1]
                cx, cy = P.centroid.x + dx, P.centroid.y + dy
                b = win.bounds
                if b[0]-3 < cx < b[2]+3 and b[1]-3 < cy < b[3]+3:
                    from shapely import affinity
                    out.append((affinity.translate(P, dx, dy), name, oi, k, (m, nn)))
    return out
def poly_d(g, sc=1.0, ox=0, oy=0, H=0):
    if g.geom_type == 'Polygon': gs = [g]
    elif hasattr(g, 'geoms'): gs = [p for p in g.geoms if p.geom_type == 'Polygon']
    else: gs = []
    o = []
    for p in gs:
        for ring in [p.exterior] + list(p.interiors):
            cs = list(ring.coords)
            o.append('M' + ' L'.join(f'{(x-ox)*sc:.2f},{H-(y-oy)*sc:.2f}' for x, y in cs[:-1]) + 'Z')
    return ''.join(o)
def svg_png(items, win, W, bg=IVORY, extra=''):
    """items: list of (geom, fill, stroke, sw). win: shapely box in u. y up."""
    b = win.bounds; sc = W/(b[2]-b[0]); H = round((b[3]-b[1])*sc)
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="{bg}"/>']
    for g, fill, stroke, sw in items:
        if g.is_empty: continue
        st = f' stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"' if stroke else ''
        o.append(f'<path d="{poly_d(g, sc, b[0], b[1], H)}" fill="{fill or "none"}" fill-rule="evenodd"{st}/>')
    o.append(extra); o.append('</svg>')
    return Image.open(io.BytesIO(cairosvg.svg2png(bytestring=''.join(o).encode()))).convert('RGB'), (sc, b[0], b[1], H)

