import os
"""Seamless rectangular pattern tiles (SVG <pattern>) built from the verified lattice tilings."""
import math
from pat import *
from rend import expand
from shapely.geometry import box
from shapely.ops import unary_union
from shapely import affinity

def rect_period(T):
    A, B = xy(*T.A), xy(*T.B); H = []; V = []
    for m in range(-24, 25):
        for n in range(-24, 25):
            if m == n == 0: continue
            x = m*A[0] + n*B[0]; y = m*A[1] + n*B[1]
            if abs(y) < 1e-9 and x > 1e-9: H.append(x)
            if abs(x) < 1e-9 and y > 1e-9: V.append(y)
    return min(H), min(V)

def tile_pieces(nm, idx=0):
    """whole pieces (not clipped) that touch the rectangular tile [0,w]x[0,h], plus copies shifted by +-tile
    so that pieces crossing the tile edge continue seamlessly. Returns (w, h, [(poly, name, orbit)])"""
    T, sol, Y, ng = tiling(nm, idx); w, h = rect_period(T)
    R = box(0, 0, w, h)
    it = expand(T, sol, Y, box(-12 - w, -12 - h, w + 12 + w, h + 12 + h))
    base = []
    for g, n, oi, k, t in it:
        if g.intersects(box(-w, -h, 2*w, 2*h)): base.append((g, n, oi))
    seen = set(); out = []
    for g, n, oi in base:
        for dx in (-w, 0, w):
            for dy in (-h, 0, h):
                gg = affinity.translate(g, dx, dy)
                if not (gg.intersects(R) and gg.intersection(R).area > 1e-9): continue
                key = tuple(round(v, 6) for v in gg.bounds) + (n,)
                if key in seen: continue
                seen.add(key); out.append((gg, n, oi))
    return w, h, out

def check_tile(nm, idx=0):
    w, h, out = tile_pieces(nm, idx); R = box(0, 0, w, h)
    # unique coverage inside R: union area == R, and sum of pairwise intersections == union (no overlap)
    parts = [g.intersection(R) for g, *_ in out]
    U = unary_union(parts)
    s = sum(p.area for p in parts)
    # seam test: the tile repeated 3x3 must cover without gaps: compare with periodic expansion
    return dict(tile_w_u=round(w, 4), tile_h_u=round(h, 4), pieces_in_tile_incl_wrap=len(out),
                tile_area=round(R.area, 6), union_area=round(U.area, 6), sum_area=round(s, 6),
                ok=abs(U.area - R.area) < 1e-6 and abs(s - R.area) < 1e-6)
if __name__ == '__main__':
    for nm, i in [('weave', 0), ('weave2', 0), ('jaali', 0), ('rings', 0), ('hexring', 0), ('star', 0), ('star', 1)]:
        print(nm, i, check_tile(nm, i))

# ---- SVG output ---------------------------------------------------------------------------
NAVY, IVORY, COPPER, GRAPHITE = '#192A3A', '#E9E4DA', '#9B6347', '#41464A'
S_U = 20.0          # px per u in the tile's own coordinate system
JOINT = 0.05        # ivory joint between pieces, in u (stroke centred on the edge, like the S1 figures)
CARVE = 0.06        # one-colour version: every piece inset by this (u), so the ground shows as grooves

def _d(g, sc, h):
    gs = [g] if g.geom_type == 'Polygon' else [p for p in getattr(g, 'geoms', []) if p.geom_type == 'Polygon']
    o = []
    for p in gs:
        for ring in [p.exterior] + list(p.interiors):
            cs = list(ring.coords)[:-1]
            o.append('M' + ' L'.join(f'{x*sc:.2f},{h - y*sc:.2f}' for x, y in cs) + 'Z')
    return ''.join(o)

def colour_of(nm, n, oi, mode):
    """fill of a piece; None = leave as ground"""
    if mode == 'mono': return None if n in 'HR' else NAVY
    if n in 'HR': return IVORY
    if nm in ('weave', 'weave2', 'rings'): return [NAVY, GRAPHITE][oi % 2]
    return NAVY

def tile_svg_body(nm, idx, mode, sc=S_U):
    w, h, out = tile_pieces(nm, idx); W, H = w*sc, h*sc
    o = []
    for g, n, oi in out:
        c = colour_of(nm, n, oi, mode)
        if c is None: continue
        gg = g.buffer(-CARVE, join_style=2) if mode == 'mono' else g
        st = '' if mode == 'mono' else f' stroke="{IVORY}" stroke-width="{JOINT*sc:.2f}" stroke-linejoin="round"'
        o.append(f'<path d="{_d(gg, sc, H)}" fill="{c}" fill-rule="evenodd"{st}/>')
    return W, H, ''.join(o)

def pattern_file(nm, idx, mode, title, desc, reps=(4, 3)):
    W, H, body = tile_svg_body(nm, idx, mode)
    bg = IVORY
    cw, ch = W*reps[0], H*reps[1]
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{cw:.4f}" height="{ch:.4f}" viewBox="0 0 {cw:.4f} {ch:.4f}" role="img" aria-labelledby="t d">'
            f'<title id="t">{title}</title><desc id="d">{desc}</desc>'
            f'<defs><pattern id="tile" patternUnits="userSpaceOnUse" width="{W:.4f}" height="{H:.4f}">'
            f'<rect width="{W:.4f}" height="{H:.4f}" fill="{bg}"/>{body}</pattern></defs>'
            f'<rect width="{cw:.4f}" height="{ch:.4f}" fill="url(#tile)"/></svg>\n')

# ---- deliverables -----------------------------------------------------------------------
PATTERNS = [
    # file stem, tiling, idx, family, label
    ('jaali', 'jaali', 0, 'jaali', 'Jaali (the seal tiling): 3 marks + 1 hexagon void'),
    ('jaali-rings', 'hexring', 0, 'jaali', 'Jaali rings: 18 marks + 3 hexagon voids'),
    ('jaali-knots', 'rings', 0, 'jaali', 'Jaali knots: 6 marks + 6 hexagon voids'),
    ('star', 'star', 0, 'star', 'Star: 6 marks + 18 rhombi'),
    ('star-rosette', 'star', 1, 'star', 'Star rosette: 6 marks + 18 rhombi'),
    ('weave', 'weave', 0, 'weave', 'Weave: 12 marks, p6'),
    ('weave-large', 'weave2', 0, 'weave', 'Weave, large repeat: 36 marks, p6'),
]
def write_patterns(outdir):
    os.makedirs(outdir, exist_ok=True); files = []
    for stem, nm, idx, fam, label in PATTERNS:
        for mode, suffix, mlabel in (('duo', '', 'navy and ivory'), ('mono', '-one-colour', 'one colour, carved')):
            fn = f'pattern-{stem}{suffix}.svg'
            desc = (f'MakerNik {label}. Seamless rectangular tile, {mlabel}. Generated from the verified lattice tiling; '
                    'patterns may use all rotations of the mark.')
            open(os.path.join(outdir, fn), 'w').write(pattern_file(nm, idx, mode, f'MakerNik pattern: {label} ({mlabel})', desc))
            files.append(fn)
    return files

def seal_svg(mode='two-colour'):
    """Seal emblem: three pure-lattice marks at 0, 120, 240 degrees closing a hexagon of side 2u around a hexagon void of side u."""
    from s_color import knot
    marks, hexv = knot()
    U = unary_union(marks + [hexv]); b = U.bounds
    pad = 1.0; sc = 100.0   # 100 units per u, as in the logo masters (1 unit = 0.01u)
    x0, y0, x1, y1 = b[0] - pad, b[1] - pad, b[2] + pad, b[3] + pad
    W, H = (x1 - x0)*sc, (y1 - y0)*sc
    def d(g):
        cs = list(g.exterior.coords)[:-1]
        return 'M' + ' L'.join(f'{(x - x0)*sc:.2f},{(y1 - y)*sc:.2f}' for x, y in cs) + 'Z'
    if mode == 'two-colour': fills = [COPPER, NAVY, NAVY]; bg = None
    elif mode == 'navy': fills = [NAVY]*3; bg = None
    elif mode == 'reversed': fills = [COPPER_LIGHT, IVORY, IVORY]; bg = NAVY
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W:.0f}" height="{H:.0f}" viewBox="0 0 {W:.2f} {H:.2f}" role="img" aria-label="MakerNik seal emblem ({mode})">',
         f'<title>MakerNik seal emblem ({mode})</title>']
    if bg: o.append(f'<rect width="{W:.2f}" height="{H:.2f}" fill="{bg}"/>')
    for g, c in zip(marks, fills):
        # reversed: the navy ground shows as joints between the marks. Otherwise a hairline stroke in the piece's own
        # colour closes the antialiasing seam where two marks meet.
        st = (f' stroke="{bg}" stroke-width="{JOINT*sc:.2f}" stroke-linejoin="round"' if bg
              else f' stroke="{c}" stroke-width="1" stroke-linejoin="round"')
        o.append(f'<path d="{d(g)}" fill="{c}"{st}/>')
    o.append('</svg>\n')
    return ''.join(o)
COPPER_LIGHT = '#C5896C'
