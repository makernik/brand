"""MakerNik drafting lettering, S1. Single-stroke skeletons on a 1.0 x-height grid.
Params: w (n width), r (bowl corner radius), asc, desc, lattice (k/x/z diagonals locked to 60 deg)."""
import math
from shapely.geometry import LineString, Point, Polygon
from shapely.ops import unary_union
T60 = math.tan(math.radians(60))
def rrect(x0, y0, x1, y1, r, n=10):
    r = min(r, (x1-x0)/2, (y1-y0)/2); pts = []
    cs = [(x1-r, y1-r, 0), (x0+r, y1-r, 90), (x0+r, y0+r, 180), (x1-r, y0+r, 270)]
    for cx, cy, a0 in cs:
        for k in range(n+1):
            a = math.radians(a0 + 90*k/n); pts.append((cx + r*math.cos(a), cy + r*math.sin(a)))
    return pts  # ccw starting near right-top
def arc(x0, y0, x1, y1, r, a_from, a_to, cw=False):
    """sub-path of a rounded rect from direction a_from to a_to (degrees, from centre), ccw unless cw."""
    P = rrect(x0, y0, x1, y1, r, 16); cx, cy = (x0+x1)/2, (y0+y1)/2
    # dense resample
    D = []
    for (ax, ay), (bx, by) in zip(P, P[1:] + P[:1]):
        L = math.hypot(bx-ax, by-ay); m = max(1, int(L/0.01))
        for k in range(m): D.append((ax + (bx-ax)*k/m, ay + (by-ay)*k/m))
    ang = lambda p: math.degrees(math.atan2((p[1]-cy)/(y1-y0), (p[0]-cx)/(x1-x0))) % 360
    A = [ang(p) for p in D]
    i0 = min(range(len(D)), key=lambda i: abs((A[i]-a_from+180) % 360 - 180))
    i1 = min(range(len(D)), key=lambda i: abs((A[i]-a_to+180) % 360 - 180))
    out = []; i = i0; step = -1 if cw else 1
    while True:
        out.append(D[i])
        if i == i1: break
        i = (i + step) % len(D)
    return out
class Hand:
    def __init__(self, w=0.62, r=None, asc=1.4, desc=-0.4, lattice=False, sw=0.11, name=''):
        self.w, self.asc, self.desc, self.lattice, self.sw, self.name = w, asc, desc, lattice, sw, name
        self.r = w/2 if r is None else r
    def glyph(self, ch):
        w, r, A, D, h = self.w, self.r, self.asc, self.desc, 1.0
        rr = lambda *a: rrect(*a, r=r) + [rrect(*a, r=r)[0]]
        S = []; adv = w
        def bowl(x0=0, x1=w, y0=0, y1=h): return rr(x0, y0, x1, y1)
        def arch(x0, x1, y_end=0, top=h):  # n-arch from stem x0 to x1
            q = min(r, (x1-x0)/2)
            return [(x0, top - q)] + arc(x0, top - 2*q if False else 0, x1, top, q, 180, 0, cw=True)[0:] + [(x1, y_end)]
        def narch(x0, x1):
            q = min(r, (x1-x0)/2); pts = []
            for k in range(13):
                a = math.radians(180 - 90*k/12); pts.append((x0 + q + q*math.cos(a), h - q + q*math.sin(a)))
            for k in range(13):
                a = math.radians(90 - 90*k/12); pts.append((x1 - q + q*math.cos(a), h - q + q*math.sin(a)))
            return pts + [(x1, 0)]
        def uarch(x0, x1):
            q = min(r, (x1-x0)/2); pts = [(x0, h)]
            for k in range(13):
                a = math.radians(180 + 90*k/12); pts.append((x0 + q + q*math.cos(a), q + q*math.sin(a)))
            for k in range(13):
                a = math.radians(270 + 90*k/12); pts.append((x1 - q + q*math.cos(a), q + q*math.sin(a)))
            return pts + [(x1, h)]
        def hook_down(x, y_top, y_bot, left=True, span=None):  # stem then hook at bottom to the left
            q = min(r, (span or w*0.6)/1.0, 0.3); s = -1 if left else 1; pts = [(x, y_top)]
            for k in range(13):
                a = math.radians(0 - 90*k/12) if left else math.radians(180 + 90*k/12)
                cx = x - q if left else x + q
                pts.append((cx + q*math.cos(a), y_bot + q + q*math.sin(a)))
            return pts
        if ch == 'o': S = [bowl()]
        elif ch == 'a':
            q = min(0.12, r + 0.04); S = [bowl(), [(w, h), (w, q)] + [(w + q + q*math.cos(math.radians(180 + 90*k/8)), q + q*math.sin(math.radians(180 + 90*k/8))) for k in range(9)]]; adv = w + q
        elif ch == 'b': S = [bowl(), [(0, A), (0, 0)]]
        elif ch == 'd': S = [bowl(), [(w, A), (w, 0)]]
        elif ch == 'p': S = [bowl(), [(0, h), (0, D)]]
        elif ch == 'q': S = [bowl(), [(w, h), (w, D)]]
        elif ch == 'c': S = [arc(0, 0, w, h, r, 40, 320)]
        elif ch == 'e': S = [[(0.02*w, 0.5), (w, 0.5)] + arc(0, 0, w, h, r, 0, 320)[0:]]
        elif ch == 'g': S = [bowl(), hook_down(w, h, D, left=True)]
        elif ch == 'h': S = [[(0, A), (0, 0)], narch(0, w)]
        elif ch == 'n': S = [[(0, h), (0, 0)], narch(0, w)]
        elif ch == 'm':
            wm = w*1.62; adv = wm; S = [[(0, h), (0, 0)], narch(0, wm/2), narch(wm/2, wm)]
        elif ch == 'u': S = [uarch(0, w), [(w, h), (w, 0)]]
        elif ch == 'i': S = [[(0, h), (0, 0)], [(0, 1.3)]]; adv = 0
        elif ch == 'j': S = [hook_down(0.3*w, h, D), [(0.3*w, 1.3)]]; adv = 0.3*w
        elif ch == 'l':
            q = min(r, 0.18); S = [[(0, A)] + [(q + q*math.cos(math.radians(180 + 90*k/12)), q + q*math.sin(math.radians(180 + 90*k/12))) for k in range(13)] + [(q*1.6, 0)]]; adv = q*1.6
        elif ch == 't':
            q = min(r, 0.2); x = 0.25*w
            S = [[(x, 1.28)] + [(x + q + q*math.cos(math.radians(180 + 90*k/12)), q + q*math.sin(math.radians(180 + 90*k/12))) for k in range(13)] + [(x + q*1.9, 0)], [(-0.02, h), (0.78*w, h)]]; adv = 0.78*w
        elif ch == 'f':
            q = min(r, 0.22); x = 0.25*w
            S = [[(x, 0), (x, A - q)] + [(x + q + q*math.cos(math.radians(180 - 90*k/12)), A - q + q*math.sin(math.radians(180 - 90*k/12))) for k in range(13)] + [(x + q*1.9, A)], [(-0.02, h), (0.78*w, h)]]; adv = 0.78*w
        elif ch == 'r':
            q = min(r, w*0.42); x1 = 0.74*w
            S = [[(0, h), (0, 0)], [(0, h - q)] + [(q + q*math.cos(math.radians(180 - 90*k/12)), h - q + q*math.sin(math.radians(180 - 90*k/12))) for k in range(13)] + [(x1, h)]]; adv = x1
        elif ch == 'k':
            kw = w*0.92
            if self.lattice:
                y0 = max(0.05, h - kw*T60); xa = (h - y0)/T60
                arm = [(0, y0), (xa, h)]
                t = (h/2 - y0)/(h - y0); px = xa*t; leg = [(px, h/2), (px + (h/2)/T60, 0)]; adv = max(xa, px + (h/2)/T60)
            else:
                arm = [(0, 0.32), (kw, h)]; t = 0.36; px, py = kw*t, 0.32 + (h - 0.32)*t; leg = [(px, py), (kw, 0)]; adv = kw
            S = [[(0, A), (0, 0)], arm, leg]
        elif ch == 'v': S = [[(0, h), (w/2, 0), (w, h)]]
        elif ch == 'w': ww = w*1.5; adv = ww; S = [[(0, h), (ww*0.25, 0), (ww/2, 0.75), (ww*0.75, 0), (ww, h)]]
        elif ch == 'x':
            if self.lattice: xw = 1/T60 if w*1.0 > 1/T60 else w; S = [[(0, h), (w, 0)], [(0, 0), (w, h)]]
            else: S = [[(0, h), (w, 0)], [(0, 0), (w, h)]]
        elif ch == 'y': S = [[(0, h), (w/2, 0)], [(w, h), (w*0.12, D)]]
        elif ch == 'z': S = [[(0, h), (w, h), (0, 0), (w, 0)]]
        elif ch == 's':
            q = min(r, 0.25)
            top = arc(0, 0.5, w, h, q, 25, 270)          # from upper right, over the top, down the left, to the middle
            bot = arc(0, 0, w, 0.5, q, 90, 205, cw=True)  # from middle, down the right, along the bottom
            S = [top + bot]
        elif ch == '0': S = [rr(0, 0, w, A), [(w*0.12, 0.2), (w*0.88, A - 0.2)]] if self.lattice else [rr(0, 0, w, A)]
        elif ch == '1': S = [[(0.15*w, A - 0.25), (0.55*w, A), (0.55*w, 0)]]
        elif ch == '2': S = [arc(0, A/2, w, A, r, 160, 330, cw=True) + [(0, 0), (w, 0)]]
        elif ch == '3': S = [arc(0.04*w, A*0.48, w*0.96, A, min(r, 0.3), 150, 270, cw=True) + arc(0, 0, w, A*0.52, min(r, 0.33), 90, 210, cw=True)]
        elif ch == '4': S = [[(0.72*w, 0), (0.72*w, A), (0, 0.42), (w, 0.42)]]
        elif ch == '5': S = [[(w*0.95, A), (0.06*w, A), (0.02*w, A*0.56)] + arc(0, 0, w, A*0.6, min(r, 0.33), 140, 210, cw=True)]
        elif ch == '6': S = [arc(0, 0, w, A, r, 55, 180) + [(0, 0.35)], rr(0, 0, w, A*0.58)]
        elif ch == '7': S = [[(0, A), (w, A), (0.25*w, 0)]]
        elif ch == '8': S = [rr(0.05*w, A*0.52, w*0.95, A), rr(0, 0, w, A*0.52)]
        elif ch == '9': S = [rr(0, A*0.42, w, A), arc(0, 0, w, A, r, 0, 235, cw=True)]
        elif ch == '.': S = [[(0, 0)]]; adv = 0
        elif ch == '·': S = [[(0, 0.5)]]; adv = 0
        elif ch == ',': S = [[(0.03, 0.02), (-0.06, -0.18)]]; adv = 0.03
        elif ch == ':': S = [[(0, 0)], [(0, 0.7)]]; adv = 0
        elif ch == '-': S = [[(0, 0.5), (0.45*w, 0.5)]]; adv = 0.45*w
        elif ch == '/': S = [[(0, D*0.3), (0.6*w, A)]]; adv = 0.6*w
        elif ch == '°': q = 0.16; S = [rrect(0, A - 2*q, 2*q, A, q) + [rrect(0, A - 2*q, 2*q, A, q)[0]]]; adv = 2*q
        elif ch == '×': q = 0.32*w; S = [[(0, 0.2), (2*q, 0.2 + 2*q)], [(0, 0.2 + 2*q), (2*q, 0.2)]]; adv = 2*q
        elif ch == '±': S = [[(0, 0.62), (0.6*w, 0.62)], [(0.3*w, 0.92), (0.3*w, 0.32)], [(0, 0.1), (0.6*w, 0.1)]]; adv = 0.6*w
        elif ch == 'ø': S = [rr(0, 0, w, h), [(-0.08, -0.08), (w + 0.08, h + 0.08)]]
        elif ch == '#': S = [[(0.2*w, 0), (0.4*w, A)], [(0.6*w, 0), (0.8*w, A)], [(0, 0.45), (w, 0.45)], [(0, 0.95), (w, 0.95)]]
        elif ch == ' ': S = []; adv = 0.45*w + 0.1
        else: S = []; adv = w
        return S, adv
    def layout(self, text, track=0.0, sb=0.18):
        """-> list of polylines in x-height units, total advance"""
        x = 0; out = []
        for ch in text:
            S, adv = self.glyph(ch)
            for s in S: out.append([(px + x, py) for px, py in s])
            x += adv + sb + track
        return out, x - sb - track
def svg_paths(lines, sw, sc, ox, oy, colour, cap='round', outline=False, H=0):
    o = []
    for l in lines:
        if len(l) == 1:
            x, y = l[0]
            if outline: q = sw*sc/2; o.append(f'<rect x="{ox + x*sc - q:.2f}" y="{oy - y*sc - q:.2f}" width="{2*q:.2f}" height="{2*q:.2f}" fill="none" stroke="{colour}" stroke-width="{max(0.7, sw*sc*0.14):.2f}"/>')
            else: o.append(f'<circle cx="{ox + x*sc:.2f}" cy="{oy - y*sc:.2f}" r="{sw*sc*0.62:.2f}" fill="{colour}"/>')
        else:
            d = 'M' + ' L'.join(f'{ox + x*sc:.2f},{oy - y*sc:.2f}' for x, y in l)
            if outline: continue
            o.append(f'<path d="{d}" fill="none" stroke="{colour}" stroke-width="{sw*sc:.2f}" stroke-linecap="{cap}" stroke-linejoin="round"/>')
    if outline:
        # constructed outline: expand every stroke with flat caps, union, draw the contour only
        polys = [LineString(l).buffer(sw/2, cap_style=2, join_style=2, mitre_limit=2.0) for l in lines if len(l) > 1]
        U = unary_union(polys)
        gs = [U] if U.geom_type == 'Polygon' else list(U.geoms)
        for g in gs:
            for ring in [g.exterior] + list(g.interiors):
                d = 'M' + ' L'.join(f'{ox + x*sc:.2f},{oy - y*sc:.2f}' for x, y in ring.coords) + 'Z'
                o.append(f'<path d="{d}" fill="none" stroke="{colour}" stroke-width="{max(0.7, sw*sc*0.14):.2f}" stroke-linejoin="miter"/>')
    return ''.join(o)
HANDS = {
    'pantograph': Hand(w=0.60, r=0.30, sw=0.10, name='Pantograph, single stroke'),
    'lattice':    Hand(w=0.46, r=0.15, sw=0.12, lattice=True, name='Lattice narrow, single stroke'),
    'outline':    Hand(w=0.50, r=0.12, sw=0.24, lattice=True, name='Constructed outline'),
}
