from common import *
from tech import Pen, MK, PURE, STY
from lat import *
from rend import poly_d
from shapely.geometry import Polygon as SP, box, Point
from shapely.ops import unary_union
from shapely import affinity
from s_color import knot
from logo import logo
s3 = 3**0.5
def seal_field(R=40):
    """the jaali as a tiling by the 'seal' (3 marks + hexagon void = hexagon of side 2). Returns pieces (poly, kind, k, (m,n)) in u, y up."""
    marks, hexv = knot()
    A, B = xy(2, 2), xy(-2, 4)
    out = []
    for m in range(-R, R + 1):
        for n in range(-R, R + 1):
            dx, dy = m*A[0] + n*B[0], m*A[1] + n*B[1]
            if abs(dx) > 30 or abs(dy) > 20: continue
            for k, g in enumerate(marks): out.append((affinity.translate(g, dx, dy), 'M', k, (m, n)))
            out.append((affinity.translate(hexv, dx, dy), 'H', 0, (m, n)))
    return out
def verify_seal():
    T = Torus(2, 2); marks, hexv = knot()
    # rebuild cells of the seal from the knot construction
    s = [o for o, k in orients(MARK) if k == (0, False)][0]; pl = [tr_c(c, -2, -1) for c in s]
    pls = [[rot_c(c, k) for c in pl] for k in (0, 2, 4)] + [list(HEX)]
    v = verify_cover(T, pls); win = box(-9, -7, 9, 7)
    parts = [g.intersection(win) for g, *_ in seal_field()]
    v.update(union_area=round(unary_union(parts).area, 6), sum_area=round(sum(p.area for p in parts), 6), window_area=win.area)
    return v
def to_svg(items, W, H, cx, cy, S, bg=IVORY):
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}"><rect width="{W}" height="{H}" fill="{bg}"/>']
    for g, fill, stroke, sw in items:
        if g.is_empty: continue
        gs = [g] if g.geom_type == 'Polygon' else [p for p in getattr(g, 'geoms', []) if p.geom_type == 'Polygon']
        for p in gs:
            d = 'M' + ' L'.join(f'{W/2 + (x - cx)*S:.1f},{H/2 - (y - cy)*S:.1f}' for x, y in list(p.exterior.coords)[:-1]) + 'Z'
            o.append(f'<path d="{d}" fill="{fill or "none"}"' + (f' stroke="{stroke}" stroke-width="{sw}"' if stroke else '') + '/>')
    return o
FW, FH = 316, 214
def frame_mark(step):
    pen = Pen(52, 0, 0, 'lattice'); st = STY['lattice']
    pen.ox = FW/2 - 2.0*52; pen.oy = FH/2 - 2.3*52
    if step >= 2: pen.lattice(-2, -1, 7, 6, st['con'])
    pen.poly(MK, NAVY if step != 4 else None, NAVY, 1.6)
    if step == 4:
        # cells of the mark, hairlines, one rhombus in copper
        cells = [[(2, 1), (3, 1), (2.5, 1 + s3/2)], [(2, 1), (2.5, 1 + s3/2), (1.5, 1 + s3/2)], [(1.5, 1 + s3/2), (2.5, 1 + s3/2), (2, 1 + s3)], [(1.5, 1 + s3/2), (2, 1 + s3), (1, 1 + s3)],
                 [(1, 1 + s3), (2, 1 + s3), (1.5, 1 + 1.5*s3)], [(2, 1 + s3), (2.5, 1 + 1.5*s3), (1.5, 1 + 1.5*s3)]]
        for n, c in enumerate(cells): pen.poly(c, COPPER if n < 2 else mix(IVORY, NAVY, 0.85), IVORY, 1.2)
        pen.label('6 cells · copper rhombus: u', (2.0, 4.35), 11, c=GRAPHITE)
    if step >= 2:
        for p in PURE: pen.point(p, COPPER, 2.6)
    if step == 3:
        yb = 1 + 1.5*s3
        pen.dim((1.0, yb), (2.98, yb), -0.4, '1.98u', 11); pen.dim((2.98, 1), (2.98, 3.6125), 0.4, '2.612u', 11)
        pen.line((2, 1), (1.3, 1), GRAPHITE, 0.8, '4 3'); pen.arc((2, 1), 0.5, 180, 240, '60°', 11)
    return svg2im(pen.svg(FW, FH))
def frame_seal(copper=True, field=0, star=False, S=26):
    pieces = seal_field()
    items = []
    for g, kind, k, (m, n) in pieces:
        c = g.centroid; r = math.hypot(c.x, c.y)
        if field == 0 and (m, n) != (0, 0): continue
        if field == 1 and r > 6.2: continue
        if kind == 'H': continue
        fill = NAVY
        if (m, n) == (0, 0) and k == 0 and copper: fill = COPPER
        if star:
            # large hexagram of seals: inside a 6-point star of radius 9 -> navy, else pale
            ang = math.atan2(c.y, c.x); R = 10.5
            # hexagram test: union of two triangles
            def in_tri(px, py, rot):
                for j in range(3):
                    a = math.radians(rot + 90 + 120*j); nx, ny = math.cos(a), math.sin(a)
                    if px*nx + py*ny > R/2: return False
                return True
            inside = in_tri(c.x, c.y, 0) or in_tri(c.x, c.y, 180)
            fill = NAVY if inside else mix(IVORY, GRAPHITE, 0.22)
            if (m, n) == (0, 0): fill = COPPER
        items.append((g, fill, IVORY, 1.0))
    o = to_svg(items, FW, FH, 0, 0, S if field else 30)
    return svg2im(''.join(o) + '</svg>')
def frame_lockup():
    s, w, h = logo('horizontal', 0, 0, w=FW*0.78, clear=False)
    s = s.replace('x="0.00" y="0.00"', f'x="{FW*0.11:.1f}" y="{FH/2 - h/2:.1f}"')
    return svg2im(f'<svg xmlns="http://www.w3.org/2000/svg" width="{FW}" height="{FH}"><rect width="{FW}" height="{FH}" fill="{IVORY}"/>{s}</svg>')
def storyboard():
    frames = [(frame_mark(1), '1 · the mark appears'), (frame_mark(2), '2 · lattice lines and points emerge'), (frame_mark(3), '3 · dimensions extend'), (frame_mark(4), '4 · relationships: 6 cells, rhombus u'),
              (frame_seal(), '5 · three marks close a hexagon'), (frame_seal(field=1), '6 · the seal repeats into the jaali'), (frame_seal(field=2, star=True, S=10), '7 · a larger star emerges'), (frame_lockup(), '8 · resolves to the lockup')]
    ims = [titled(f, t, bar=GRAPHITE, h=22) for f, t in frames]
    return vstack([hstack(ims[:4], 12, 'white'), hstack(ims[4:], 12, 'white')], 12, 'white')
# ---- alternative strips
def mini(svgbody, W=206, H=140, bg=IVORY): return svg2im(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}"><rect width="{W}" height="{H}" fill="{bg}"/>{svgbody}</svg>')
def assembly_strip():
    S = 30; ox, oy = 103 - 2*S, 70 - 2.3*S
    P = lambda pts, dx=0, dy=0: 'M' + ' L'.join(f'{ox + (x + dx)*S:.1f},{oy + (y + dy)*S:.1f}' for x, y in pts) + 'Z'
    r1 = [(2, 1), (3, 1), (2.5, 1 + s3/2), (1.5, 1 + s3/2)]; r2 = [(1.5, 1 + s3/2), (2.5, 1 + s3/2), (2, 1 + s3), (1, 1 + s3)]; r3 = [(1, 1 + s3), (2, 1 + s3), (2.5, 1 + 1.5*s3), (1.5, 1 + 1.5*s3)]
    f = []
    f.append(mini(f'<path d="{P(r1, 1.6, -0.9)}" fill="{NAVY}"/>'))
    f.append(mini(f'<path d="{P(r1)}" fill="{NAVY}"/><path d="{P(r2, -1.4, 0.8)}" fill="{NAVY}"/>'))
    f.append(mini(f'<path d="{P(r1)}" fill="{NAVY}"/><path d="{P(r2)}" fill="{NAVY}"/><path d="{P(r3, 1.5, 0.9)}" fill="{COPPER}"/>'))
    f.append(mini(f'<path d="{P(r1)}" fill="{NAVY}"/><path d="{P(r2)}" fill="{NAVY}"/><path d="{P(r3)}" fill="{NAVY}"/><line x1="{ox+1*S}" y1="{oy+(1+s3)*S}" x2="{ox+2*S}" y2="{oy+(1+s3)*S}" stroke="{COPPER}" stroke-width="2"/>'))
    s, w, h = logo('horizontal', 0, 0, w=180, clear=False)
    f.append(mini(s.replace('x="0.00" y="0.00"', f'x="13" y="{70 - h/2:.1f}"').replace('fill="#192A3A"', f'fill="{NAVY}"', 1)))
    labs = ['a rhombus slides in', 'second rhombus: long arm', 'short arm swings in', 'joint closes', 'word joins: lockup']
    return hstack([titled(im, l, bar=GRAPHITE, h=20) for im, l in zip(f, labs)], 8, 'white')
def trace_strip():
    from drafting import HANDS, svg_paths
    S = 30; ox, oy = 103 - 2*S, 70 - 2.3*S
    pts = MK + [MK[0]]; L = [math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(pts, pts[1:])]; tot = sum(L)
    def partial(t):
        out = [pts[0]]; acc = 0
        for (a, b), l in zip(zip(pts, pts[1:]), L):
            if acc + l <= t*tot: out.append(b); acc += l
            else:
                r = (t*tot - acc)/l; out.append((a[0] + (b[0] - a[0])*r, a[1] + (b[1] - a[1])*r)); break
        return 'M' + ' L'.join(f'{ox + x*S:.1f},{oy + y*S:.1f}' for x, y in out)
    grid = ''.join(f'<line x1="0" y1="{y}" x2="206" y2="{y}" stroke="#D0CEC7" stroke-width="0.6"/>' for y in range(10, 140, 13))
    f = []
    for t in (0.35, 0.75, 1.0):
        x, y = [(ox + px*S, oy + py*S) for px, py in [pts[0]]][0]
        f.append(mini(grid + f'<path d="{partial(t)}" fill="none" stroke="{NAVY}" stroke-width="1.6"/>'))
    H = HANDS['lattice']; Ls, adv = H.layout('makernik', sb=0.16)
    f.append(mini(f'<path d="M' + ' L'.join(f'{ox + x*S:.1f},{oy + y*S:.1f}' for x, y in MK) + f'Z" fill="{NAVY}"/>' + svg_paths(Ls, H.sw, 16, 103 - adv*8, 132, GRAPHITE)))
    s, w, h = logo('horizontal', 0, 0, w=180, clear=False)
    f.append(mini(s.replace('x="0.00" y="0.00"', f'x="13" y="{70 - h/2:.1f}"')))
    labs = ['pen traces the outline', 'outline 75%', 'outline closes', 'fill; label lettered', 'wordmark takes over']
    return hstack([titled(im, l, bar=GRAPHITE, h=20) for im, l in zip(f, labs)], 8, 'white')
def alternatives():
    a = titled(assembly_strip(), 'B · ASSEMBLY: the mark is built from rhombi like a joinery sequence', h=24)
    b = titled(trace_strip(), 'C · PANTOGRAPH TRACE: a pen draws the mark, letters a label, then hands over to the wordmark', h=24)
    return vstack([a, b], 12, 'white')
if __name__ == '__main__':
    print(verify_seal())
    storyboard().save('/tmp/s1_story.png'); alternatives().save('/tmp/s1_alt.png')
