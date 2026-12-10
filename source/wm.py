"""Round 9 wordmark: Space Grotesk / Jost Medium with the k built on the mark's 60 degree grid. Font units, y-up."""
from base import *
import math
T60 = math.tan(math.radians(60)); S60 = math.sin(math.radians(60))
def halfplane(p, ang, side, big=4000):
    """half-plane bounded by the line through p at angle ang (deg); side=+1 -> left of the direction, -1 -> right."""
    a = math.radians(ang); d = (math.cos(a), math.sin(a)); n = (-d[1]*side, d[0]*side)
    q = [(p[0] - d[0]*big, p[1] - d[1]*big), (p[0] + d[0]*big, p[1] + d[1]*big), (p[0] + d[0]*big + n[0]*big, p[1] + d[1]*big + n[1]*big), (p[0] - d[0]*big + n[0]*big, p[1] - d[1]*big + n[1]*big)]
    return Polygon(q)
def band(c0, ang, wperp, length_back=1500, length_fwd=1500):
    """straight band of perpendicular width wperp, centre line through c0 at angle ang"""
    a = math.radians(ang); d = (math.cos(a), math.sin(a)); n = (-d[1], d[0]); h = wperp/2
    p0 = (c0[0] - d[0]*length_back, c0[1] - d[1]*length_back); p1 = (c0[0] + d[0]*length_fwd, c0[1] + d[1]*length_fwd)
    return Polygon([(p0[0] + n[0]*h, p0[1] + n[1]*h), (p1[0] + n[0]*h, p1[1] + n[1]*h), (p1[0] - n[0]*h, p1[1] - n[1]*h), (p0[0] - n[0]*h, p0[1] - n[1]*h)])
def font_k_parts(font):
    g, adv = glyph_poly(font, 'k'); l, _ = glyph_poly(font, 'l')
    sl, sr = l.bounds[0], l.bounds[2]
    return g, adv, sl, sr
def build_k(font, style='branch', wd=0.92, y0=0.30, yq=0.50, cut_arm='flat', cut_leg='flat', notch=30, run=None):
    """Space-Grotesk-weight k with arm and leg on the 60 degree grid.
    style 'branch': arm leaves the stem at height y0*xh, leg branches from the arm at yq*xh (classic k)
    style 'vertex': arm and leg leave the stem at one vertex at height y0*xh (the mark's '<')"""
    g0, adv, sl, sr = font_k_parts(font); upm, xh, cap = metrics(font); s = sr - sl
    asc = g0.bounds[3]; wperp = s*wd; wh = wperp/S60
    stem = box(sl, 0, sr, asc)
    xtop = xh; y0 *= xh; yq *= xh
    if style == 'branch':
        # arm centre line enters the stem edge at (sr, y0)
        arm = band((sr, y0), 60, wperp)
        arm = arm.intersection(box(sl + 0.4*s, y0 - 0.2*xh, sr + 2000, xtop))
        xc = sr + (yq - y0)/T60                        # centre of the arm at height yq
        leg = band((xc, yq), -60, wperp).intersection(box(sl, 0, sr + 2000, yq))
        leg = leg.union(box(0, 0, 0, 0)) if False else leg
        # leg root: continue up into the arm
        root = band((xc, yq), -60, wperp, length_back=wperp*1.5, length_fwd=0).intersection(arm.buffer(0))
        k = unary_union([stem, arm, leg])
        k = k.intersection(box(-100, 0, 3000, asc))
    else:
        yv = y0
        Xp = sr + notch - wh/2
        arm = band((Xp, yv), 60, wperp).intersection(box(sl + 0.3*s, yv, 3000, xtop))
        leg = band((Xp, yv), -60, wperp).intersection(box(sl + 0.3*s, 0, 3000, yv))
        k = unary_union([stem, arm, leg])
    return k, dict(sl=sl, sr=sr, adv=adv, s=s, wh=wh, wperp=wperp, arm=arm, leg=leg, stem=stem)


def cut(g, p, ang, drop=-1, region=None):
    """remove the half-plane on one side of the line through p at angle ang (deg), only inside `region` (a box).
    drop=+1 removes the LEFT of the directed line, -1 the right."""
    h = halfplane(p, ang, drop)
    if region is not None: h = h.intersection(region)
    return g.difference(h)
def rhombus_dot(cx, cy, area, kind='rhombus'):
    """dot as a 60 degree rhombus (flat top and bottom, sides at 60 degrees) or a regular hexagon; same area as the round dot"""
    if kind == 'rhombus':
        a = math.sqrt(area/S60); h = a*S60; sh = a*0.5
        return Polygon([(cx - a/2 - sh/2, cy - h/2), (cx + a/2 - sh/2, cy - h/2), (cx + a/2 + sh/2, cy + h/2), (cx - a/2 + sh/2, cy + h/2)])
    r = math.sqrt(area/(1.5*math.sqrt(3))); return Polygon([(cx + r*math.cos(math.radians(a)), cy + r*math.sin(math.radians(a))) for a in range(0, 360, 60)])
def tune_glyph(font, ch, g, tuning, opts):
    upm, xh, cap = metrics(font)
    if tuning == 'base': return g
    b = g.bounds; o = opts or {}
    if font == 'grotesk':
        if ch == 'r' and tuning in ('A', 'B', 'Bo'):
            # arm terminal: vertical edge at x=356, y 402..495 -> a 60 degree edge. A: a short cut, B: a full cut
            inset = o.get('r_inset', 28 if tuning == 'A' else 54)
            g = cut(g, (b[2] - inset, b[3]), o.get('r_ang', 60), -1, box(b[2] - 150, 380, b[2] + 20, 520))
        if ch == 'a' and tuning in ('B','Bo') and o.get('a_foot', True):
            # tail spur: vertical edge at x=553 (y 0..86) -> a 60 degree edge, bottom corner kept
            g = cut(g, (b[2] - o.get('a_inset', 46), 86), 300, +1, box(b[2] - 120, -30, b[2] + 30, 110))
        if ch == 'e' and tuning in ('B','Bo') and o.get('e_term', True):
            # terminal edge (437,162)-(522,118) at about 27 degrees -> a 60 degree edge through the inner corner
            g = cut(g, (437, 162), 300, +1, box(380, 60, 560, 175))
        if ch == 'i' and tuning in ('B','Bo') and o.get('dot', 'hexagon') != 'round':
            parts = list(g.geoms) if g.geom_type == 'MultiPolygon' else [g]
            dot = [p for p in parts if p.bounds[1] > xh]; stem = [p for p in parts if p.bounds[1] <= xh]
            d = dot[0]; c = d.centroid
            g = unary_union(stem + [rhombus_dot(c.x, c.y, d.area*o.get('dot_area', 1.0), o.get('dot', 'hexagon'))])
    return g

KDEF = dict(style='branch', y0=0.28, yq=0.50, wd=0.92)
TUNE = {
 'base': dict(k=None, opts={}),
 'A': dict(k=KDEF, opts=dict(r_inset=28, r_ang=120, dot='round', a_foot=False, e_term=False)),   # very subtle: k at 60 degrees, r terminal nicked on the 60 degree line
 'B': dict(k=KDEF, opts=dict(r_inset=54, r_ang=120, dot='hexagon', a_foot=True, e_term=True)),
 'Bo': dict(k=KDEF, opts=dict(r_inset=54, r_ang=120, dot='round', a_foot=True, e_term=True)),   # round 10: B with the plain round i dot    # moderately geometric: + a, e terminals, hexagon dot
}
KERN = {'A': {'r': -14}, 'B': {'r': -34, 'a': -6, 'e': -12}, 'Bo': {'r': -34, 'a': -6, 'e': -12}}     # pairs: units removed after the letter (the cut terminals leave extra air)
def make_word(font='grotesk', tuning='A', track=0.02, kern=None):
    t = TUNE[tuning]; text = 'makernik'; upm, xh, cap = metrics(font); x = 0; letters = []; kn = KERN.get(tuning, {}) if kern is None else kern
    for ch in text:
        g, adv = glyph_poly(font, ch)
        if ch == 'k' and t['k'] is not None:
            k, info = build_k(font, **t['k']); r = info['adv'] - glyph_poly(font, 'k')[0].bounds[2]; g = k; adv = k.bounds[2] + r
        else: g = tune_glyph(font, ch, g, tuning, t['opts'])
        letters.append((ch, affinity.translate(g, x, 0), x, adv)); x += adv + track*upm + kn.get(ch, 0)
    return letters
class W9:
    def __init__(s, font='grotesk', tuning='A', **kw):
        s.font = font; s.tuning = tuning; s.letters = make_word(font, tuning, **kw); s.upm, s.xh, s.cap = metrics(font)
        s.geom = unary_union([l[1] for l in s.letters]); b = s.geom.bounds; s.bounds = b; s.asc = b[3]
def render_rows(rows, path, size_w=1400, pad=80, row_h=1000):
    gs = [affinity.translate(g, 0, -i*row_h) for i, g in enumerate(rows)]
    s, h = svg_of([(unary_union(gs), NAVY)], pad=pad, size_w=size_w); render_png(s, path, size_w, h)
if __name__ == '__main__':
    rows = [W9('grotesk', t).geom for t in ('base', 'A', 'B')] + [W9('jost', t).geom for t in ('base', 'A', 'B')]
    render_rows(rows, 'explore/tuning-test.png', row_h=950)
