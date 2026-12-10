"""Translational tile toolkit for MakerNik marks.
Coordinates are SVG-style (y down). A tile is a closed path of ops:
  ('L', (x,y))                   straight line to point
  ('A', (x,y), r, large, sweep)  circular arc to point (SVG semantics)
Opposite edges are built as exact translated, reversed copies so the tile
tiles the plane by translation only (Beauregard-Nivat / pseudo-square or pseudo-hexagon).
"""
import math, io
import numpy as np
from shapely.geometry import Polygon, box
from shapely.ops import unary_union
from shapely import affinity

NAVY = "#192A3A"; COPPER = "#9B6347"; IVORY = "#E9E4DA"; GRAPHITE = "#41464A"

def _centers(p0, p1, r):
    (x0, y0), (x1, y1) = p0, p1
    dx, dy = (x1 - x0) / 2, (y1 - y0) / 2
    d = math.hypot(dx, dy); r = max(r, d)
    h = math.sqrt(max(r * r - d * d, 0)); mx, my = x0 + dx, y0 + dy
    ux, uy = -dy / d, dx / d
    return [(mx + h * ux, my + h * uy), (mx - h * ux, my - h * uy)], r

def _sweep_da(p0, p1, c, sweep):
    a0 = math.atan2(p0[1] - c[1], p0[0] - c[0]); a1 = math.atan2(p1[1] - c[1], p1[0] - c[0])
    da = a1 - a0
    if sweep:
        while da <= 1e-12: da += 2 * math.pi
    else:
        while da >= -1e-12: da -= 2 * math.pi
    return a0, da

def sample_arc(p0, p1, r, large, sweep, n=48):
    cs, r = _centers(p0, p1, r)
    best = None
    for c in cs:
        a0, da = _sweep_da(p0, p1, c, sweep)
        ok = (abs(da) > math.pi + 1e-9) == bool(large) or abs(abs(da) - math.pi) < 1e-6
        if ok: best = (c, a0, da); break
    if best is None:
        c = cs[0]; a0, da = _sweep_da(p0, p1, c, sweep); best = (c, a0, da)
    (cx, cy), a0, da = best
    return [(cx + r * math.cos(a0 + da * t / n), cy + r * math.sin(a0 + da * t / n)) for t in range(1, n)] + [p1]

def arc3(p0, pm, p1):
    """SVG arc params (r, large, sweep) for the circle through p0, pm, p1."""
    ax, ay = p0; bx, by = pm; cx, cy = p1
    d = 2 * (ax * (by - cy) + bx * (cy - ay) + cx * (ay - by))
    ux = ((ax*ax+ay*ay)*(by-cy)+(bx*bx+by*by)*(cy-ay)+(cx*cx+cy*cy)*(ay-by))/d
    uy = ((ax*ax+ay*ay)*(cx-bx)+(bx*bx+by*by)*(ax-cx)+(cx*cx+cy*cy)*(bx-ax))/d
    r = math.hypot(ax-ux, ay-uy)
    for sw in (0, 1):
        a0, da = _sweep_da(p0, p1, (ux, uy), sw)
        am = math.atan2(by-uy, bx-ux) - a0
        if sw:
            while am < 0: am += 2*math.pi
            on = am <= da + 1e-9
        else:
            while am > 0: am -= 2*math.pi
            on = am >= da - 1e-9
        if on:
            return r, int(abs(da) > math.pi + 1e-9), sw
    raise ValueError('arc3 failed')

class Edge:
    """An edge from start to end as ops (relative to nothing: absolute points)."""
    def __init__(self, start, ops):
        self.start = start; self.ops = ops
    @property
    def end(self):
        return self.ops[-1][1]
    def points(self):
        pts = [self.start]; cur = self.start
        for op in self.ops:
            if op[0] == 'L': pts.append(op[1])
            elif op[0] == 'C':
                c1, c2 = op[2], op[3]; p3 = op[1]; n = 48
                for k in range(1, n + 1):
                    t = k / n; mt = 1 - t
                    pts.append((mt**3*cur[0] + 3*mt*mt*t*c1[0] + 3*mt*t*t*c2[0] + t**3*p3[0],
                                mt**3*cur[1] + 3*mt*mt*t*c1[1] + 3*mt*t*t*c2[1] + t**3*p3[1]))
                pts[-1] = p3
            else: pts += sample_arc(cur, op[1], op[2], op[3], op[4])
            cur = op[1]
        return pts
    def reversed_translated(self, t):
        """The same curve shifted by t and walked backwards (the opposite edge)."""
        tx, ty = t
        nodes = [self.start] + [op[1] for op in self.ops]
        nodes = [(x + tx, y + ty) for x, y in nodes]
        new_ops = []
        for i in range(len(self.ops) - 1, -1, -1):
            op = self.ops[i]; target = nodes[i]
            if op[0] == 'L': new_ops.append(('L', target))
            elif op[0] == 'C':
                c1 = (op[2][0] + tx, op[2][1] + ty); c2 = (op[3][0] + tx, op[3][1] + ty)
                new_ops.append(('C', target, c2, c1))
            else: new_ops.append(('A', target, op[2], op[3], 1 - op[4]))
        return Edge(nodes[-1], new_ops)

def edge_from_rel(start, rel_ops):
    """rel_ops in coordinates relative to start."""
    sx, sy = start
    ops = []
    for op in rel_ops:
        p = (sx + op[1][0], sy + op[1][1])
        ops.append((op[0], p) + tuple(op[2:]))
    return Edge(start, ops)

class Tile:
    def __init__(self, edges, u, v, name="tile", holes=()):
        self.edges = edges; self.u = u; self.v = v; self.name = name
        self.holes = list(holes)  # list of op-paths (internal knockouts, part of the mark)
    def outline_points(self):
        pts = []
        for e in self.edges:
            p = e.points()
            pts += p[:-1]
        return pts
    def polygon(self):
        return Polygon(self.outline_points()).buffer(0)
    def ink(self):
        if getattr(self, 'ink_override', None) is not None: return self.ink_override
        g = self.polygon()
        for h in self.holes:
            g = g.difference(Polygon(h.points()).buffer(0) if isinstance(h, Edge) else h)
        return g
    def path_d(self, beziers=True):
        e0 = self.edges[0]
        d = [f"M{fmt(e0.start)}"]
        cur = e0.start
        for e in self.edges:
            for op in e.ops:
                if op[0] == 'L': d.append(f"L{fmt(op[1])}")
                elif op[0] == 'C': d.append(f"C{fmt(op[2])} {fmt(op[3])} {fmt(op[1])}")
                elif beziers: d.append(arc_to_cubics(cur, op[1], op[2], op[3], op[4]))
                else: d.append(f"A{op[2]:.3f} {op[2]:.3f} 0 {op[3]} {op[4]} {fmt(op[1])}")
                cur = op[1]
        d.append("Z")
        return " ".join(d)

def arc_to_cubics(p0, p1, r, large, sweep):
    cs, r = _centers(p0, p1, r)
    best = None
    for c in cs:
        a0, da = _sweep_da(p0, p1, c, sweep)
        if (abs(da) > math.pi + 1e-9) == bool(large) or abs(abs(da) - math.pi) < 1e-6:
            best = (c, a0, da); break
    (cx, cy), a0, da = best
    n = max(1, int(math.ceil(abs(da) / (math.pi / 2) - 1e-9)))
    out = []
    for i in range(n):
        t0 = a0 + da * i / n; t1 = a0 + da * (i + 1) / n
        k = 4 / 3 * math.tan((t1 - t0) / 4)
        x0, y0 = cx + r * math.cos(t0), cy + r * math.sin(t0)
        x3, y3 = cx + r * math.cos(t1), cy + r * math.sin(t1)
        if i == n - 1: x3, y3 = p1
        x1, y1 = x0 - k * r * math.sin(t0), y0 + k * r * math.cos(t0)
        x2, y2 = x3 + k * r * math.sin(t1), y3 - k * r * math.cos(t1)
        out.append(f"C{x1:.3f} {y1:.3f} {x2:.3f} {y2:.3f} {x3:.3f} {y3:.3f}")
    return " ".join(out)

def fmt(p):
    return f"{p[0]:.3f} {p[1]:.3f}"

def poly_d(geom):
    """SVG path for a shapely (Multi)Polygon, evenodd fill."""
    polys = getattr(geom, 'geoms', [geom])
    out = []
    for pg in polys:
        for ring in [pg.exterior] + list(pg.interiors):
            c = list(ring.coords)[:-1]
            out.append("M" + " L".join(fmt(p) for p in c) + " Z")
    return " ".join(out)

def verify(tile, n=4):
    """Translate the tile over a (2n+1)^2 lattice patch; measure overlap and gaps inside
    a central window. Returns dict with tile area, lattice cell area, overlap, gap."""
    P = tile.polygon()
    A = P.area
    u, v = tile.u, tile.v
    det = abs(u[0] * v[1] - u[1] * v[0])
    copies = []
    for i in range(-n, n + 1):
        for j in range(-n, n + 1):
            copies.append(affinity.translate(P, i * u[0] + j * v[0], i * u[1] + j * v[1]))
    # pairwise overlap (only near neighbours matter)
    overlap = 0.0
    c0 = P.centroid
    idx = []
    for k, c in enumerate(copies):
        idx.append(k)
    from shapely.strtree import STRtree
    tree = STRtree(copies)
    for k, c in enumerate(copies):
        for m in tree.query(c):
            if m > k:
                overlap += c.intersection(copies[m]).area
    U = unary_union(copies)
    # central window: the parallelogram spanned by (n-1)u,(n-1)v around origin (well inside the patch)
    k = n - 2
    cx, cy = c0.x, c0.y
    win = Polygon([(cx - k * u[0] - k * v[0], cy - k * u[1] - k * v[1]),
                   (cx + k * u[0] - k * v[0], cy + k * u[1] - k * v[1]),
                   (cx + k * u[0] + k * v[0], cy + k * u[1] + k * v[1]),
                   (cx - k * u[0] + k * v[0], cy - k * u[1] + k * v[1])])
    gap = win.difference(U).area
    return dict(tile_area=A, cell_area=det, area_ratio=A / det, overlap_total=overlap,
                overlap_pct_of_tile=100 * overlap / A, gap_in_window=gap, window_area=win.area,
                gap_pct_of_window=100 * gap / win.area, copies=len(copies), simple=P.is_valid and P.geom_type == 'Polygon')

def bounds_of(geom, pad=0.0):
    x0, y0, x1, y1 = geom.bounds
    return x0 - pad, y0 - pad, x1 + pad, y1 + pad

def mark_svg(tile, fill=NAVY, bg=IVORY, pad_frac=0.12, size=512, square=True, use_ink=False):
    ov = getattr(tile, 'ink_override', None) is not None
    g = tile.ink() if use_ink or tile.holes or ov else tile.polygon()
    x0, y0, x1, y1 = g.bounds
    w, h = x1 - x0, y1 - y0
    s = max(w, h) if square else None
    pad = pad_frac * max(w, h)
    if square:
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        half = s / 2 + pad
        vb = (cx - half, cy - half, 2 * half, 2 * half)
    else:
        vb = (x0 - pad, y0 - pad, w + 2 * pad, h + 2 * pad)
    d = tile.path_d() if not (tile.holes or ov) else poly_d(g)
    rule = 'evenodd' if (tile.holes or ov) else 'nonzero'
    bgrect = f'<rect x="{vb[0]:.3f}" y="{vb[1]:.3f}" width="{vb[2]:.3f}" height="{vb[3]:.3f}" fill="{bg}"/>' if bg else ''
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb[0]:.3f} {vb[1]:.3f} {vb[2]:.3f} {vb[3]:.3f}" '
            f'width="{size}" height="{size * vb[3] / vb[2]:.0f}">{bgrect}<path d="{d}" fill="{fill}" fill-rule="{rule}"/></svg>')

def pattern_svg(tile, colors=(NAVY,), color_fn=None, W=1200, H=800, scale=1.0, stroke=None, stroke_w=0,
                bg=IVORY, origin=(0, 0), extra=""):
    """Tile a W x H window. color_fn(i,j)->index into colors."""
    P = tile.polygon()
    u, v = tile.u, tile.v
    ov = getattr(tile, 'ink_override', None) is not None
    d = tile.path_d() if not (tile.holes or ov) else poly_d(tile.ink())
    rule = 'evenodd' if (tile.holes or ov) else 'nonzero'
    # find range of i,j covering window (in tile units)
    Wt, Ht = W / scale, H / scale
    M = np.array([[u[0], v[0]], [u[1], v[1]]]); Minv = np.linalg.inv(M)
    corners = [(-Wt * .2, -Ht * .2), (Wt * 1.2, -Ht * .2), (-Wt * .2, Ht * 1.2), (Wt * 1.2, Ht * 1.2)]
    ij = [Minv @ np.array([x - origin[0], y - origin[1]]) for x, y in corners]
    imin = int(math.floor(min(a[0] for a in ij))) - 2; imax = int(math.ceil(max(a[0] for a in ij))) + 2
    jmin = int(math.floor(min(a[1] for a in ij))) - 2; jmax = int(math.ceil(max(a[1] for a in ij))) + 2
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">',
             f'<rect width="{W}" height="{H}" fill="{bg}"/>' if bg else '',
             f'<defs><path id="t" d="{d}" fill-rule="{rule}"/></defs>',
             f'<g transform="scale({scale})">']
    for i in range(imin, imax + 1):
        for j in range(jmin, jmax + 1):
            tx = origin[0] + i * u[0] + j * v[0]; ty = origin[1] + i * u[1] + j * v[1]
            c = colors[color_fn(i, j) % len(colors)] if color_fn else colors[0]
            st = f' stroke="{stroke}" stroke-width="{stroke_w}" stroke-linejoin="round"' if stroke else ''
            parts.append(f'<use href="#t" transform="translate({tx:.3f} {ty:.3f})" fill="{c}"{st}/>')
    parts.append(extra)
    parts.append('</g></svg>')
    return "".join(parts)

def render_png(svg, path, w=None, h=None):
    import cairosvg
    cairosvg.svg2png(bytestring=svg.encode(), write_to=path, output_width=w, output_height=h)

def small_render(tile, px, path, enlarge=8, fill=NAVY, bg=IVORY, pad_frac=0.06):
    from PIL import Image
    svg = mark_svg(tile, fill=fill, bg=bg, pad_frac=pad_frac, size=px)
    render_png(svg, path, w=px, h=px)
    im = Image.open(path).convert('RGB')
    big = im.resize((px * enlarge, px * enlarge), Image.NEAREST)
    big_path = path.replace('.png', f'_x{enlarge}.png')
    big.save(big_path)
    return big_path
