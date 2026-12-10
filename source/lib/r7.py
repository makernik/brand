"""Round 7: the intact Long Arm / Cube Bar mark placed over and beside the letters. Font units, y-up."""
import sys, math, os
import paths
from r6lib import svg_of, render_png, poly_d, NAVY, IVORY, COPPER, GRAPHITE
import fontglyph as FG
from fontglyph import glyph_poly, metrics, load
import r5geo
from shapely.geometry import Polygon, LineString, box
from shapely.ops import unary_union
from shapely import affinity
from PIL import Image, ImageDraw, ImageFont
FG.FONTS['grotesk'] = (paths.SPACE_GROTESK, 500)
LA = affinity.scale(r5geo.longarm_variants()['LA-B'][1], 1, -1, origin=(0, 0))   # y-up, master orientation
CB = affinity.scale(r5geo.cube_variants()['CB-B'][1], 1, -1, origin=(0, 0))
print('pts', len(LA.exterior.coords), len(CB.exterior.coords)) if __name__ == '__main__' else None
def sized(m, h):
    b = m.bounds; k = h/(b[3] - b[1]); return affinity.scale(m, k, k, origin=(0, 0))
def orient(m, rot=0, fy=False, fx=False):
    if fy: m = affinity.scale(m, 1, -1, origin=(0, 0))
    if fx: m = affinity.scale(m, -1, 1, origin=(0, 0))
    return affinity.rotate(m, rot, origin=(0, 0))
def place(m, x=None, y=None, cx=None, cy=None, r=None, t=None, b=None):
    """move so that left=x / centre=cx, bottom=y / top=t / centre=cy"""
    bb = m.bounds; dx = dy = 0
    if x is not None: dx = x - bb[0]
    if cx is not None: dx = cx - (bb[0] + bb[2])/2
    if r is not None: dx = r - bb[2]
    if y is not None: dy = y - bb[1]
    if t is not None: dy = t - bb[3]
    if cy is not None: dy = cy - (bb[1] + bb[3])/2
    return affinity.translate(m, dx, dy)
class Word:
    def __init__(s, font, text, track=0.015):
        s.font = font; s.text = text; s.upm, s.xh, s.cap = metrics(font)
        if font == 'michroma': raise SystemExit
        s.x = []; s.letters = []; x = 0
        for ch in text:
            g, adv = glyph_poly(font, ch); s.letters.append((ch, affinity.translate(g, x, 0), x, adv)); x += adv + track*s.upm
        s.end = x
        s.asc = max(l[1].bounds[3] for l in s.letters)
        s.lower = text == text.lower()
        s.ref = s.xh if s.lower else s.cap       # reference height for the over-'ma' mark
    def span(s, i0, i1):
        g = unary_union([l[1] for l in s.letters[i0:i1]]); return g.bounds
    def geom(s, i0=0, i1=None): return [l[1] for l in s.letters[i0:i1]]
def over_ma(w, scale=1.15, pos='top', over=2, align='left', rot=0, fx=False, fy=False, hang=0.10, shape=None):
    m = orient(shape or LA, rot, fy, fx); m = sized(m, scale*w.ref)
    x0, y0, x1, y1 = w.span(0, over); mw = m.bounds[2] - m.bounds[0]
    if align == 'left': m = place(m, x=x0 - hang*mw)
    else: m = place(m, cx=(x0 + x1)/2)
    ref = w.ref; gap = 0.05*w.upm
    if pos == 'top': m = place(m, t=ref)          # bar top at the x-height; leg falls into the letters
    top = w.span(0, over)[3]
    if pos == 'above': m = place(m, y=top + 1.6*gap)               # clear above the letters
    elif pos == 'mid': m = place(m, cy=ref*0.5 + 0.1*ref)         # cutting through the middle
    elif pos == 'low': m = place(m, y=0)                          # leg tip on the baseline
    elif pos == 'dip': m = place(m, y=ref - 0.5*(m.bounds[3] - m.bounds[1]) + 0.0)  # bar sits on the tops, leg dips into the letters
    elif pos == 'perch': m = place(m, y=top + gap + 6)             # leg tip rests just above the tops (knockout gap)
    return m
def nest_k(w, rot=60, fy=False, fx=False, scale=1.3, align='upper', gap_u=0.06, shape=None):
    ki = max(i for i, l in enumerate(w.letters) if l[0] in 'kK'); k = w.letters[ki][1]; kb = k.bounds
    m = orient(shape or LA, rot, fy, fx); top = kb[3]; ref = w.ref
    m = sized(m, scale*ref)
    if align == 'upper': m = place(m, t=top)
    elif align == 'lower': m = place(m, y=0)
    elif align == 'mid': m = place(m, cy=top/2)
    elif align == 'below': m = place(m, y=-0.12*ref)
    gap = gap_u*w.upm
    x = kb[2] + 2*m.bounds[2] - 2*m.bounds[0] + 400; m0 = place(m, x=x)
    step = 10.0; cur = m0; tx = 0
    # slide left until just touching, then back off to the even gap
    while cur.distance(k) > gap:
        cur = affinity.translate(cur, -step, 0)
        if cur.bounds[2] < kb[0]: break
    lo, hi = 0, step
    for _ in range(14):
        mid = (lo + hi)/2; c2 = affinity.translate(cur, mid, 0)
        if c2.distance(k) >= gap: hi = mid
        else: lo = mid
    return affinity.translate(cur, hi, 0), ki
def clean(g, amin=4000):
    ps = list(g.geoms) if g.geom_type == 'MultiPolygon' else [g]
    return unary_union([p for p in ps if p.area > amin]) if ps else g
def lockup(font='jost', text='makernik', ma=None, k=None, shape=None):
    w = Word(font, text); letters = w.geom(); marks = []; mode_ma = (ma or {}).get('mode', 'knock'); gap = 0.05*w.upm
    ka = dict(k or {}); kmode = ka.pop('mode', 'knock')
    if ma:
        a = {kk: v for kk, v in ma.items() if kk != 'mode'}
        m = over_ma(w, shape=shape, **a)
        marks.append(('ma', m, mode_ma))
    if k is not None:
        m, ki = nest_k(w, shape=shape, **ka); marks.append(('k', m, kmode))
    out = letters; extra = []
    for tag, m, mode in marks:
        if mode == 'knock': out = [l.difference(m.buffer(gap, join_style=1, resolution=24)) for l in out]; extra.append(m)
        elif mode == 'over': extra.append(m)
        elif mode == 'xor':
            out = [l.difference(m) for l in out]; ov = unary_union(letters).intersection(m); extra.append(m.difference(ov))
        elif mode == 'free': extra.append(m)
    out = [clean(l) for l in out]
    return unary_union(out + extra), w, [m for _, m, _ in marks]
def render(geom, path, w=1100, reverse=False, pad=70, bounds=None):
    s, h = svg_of([(geom, IVORY if reverse else NAVY)], bg=NAVY if reverse else IVORY, size_w=w, pad=pad, bounds=bounds)
    render_png(s, path, w, h); open(path[:-4] + '.svg', 'w').write(s)
    im = Image.open(path).convert('RGBA'); bg = Image.new('RGBA', im.size, NAVY if reverse else IVORY)
    Image.alpha_composite(bg, im).convert('RGB').save(path); return s
