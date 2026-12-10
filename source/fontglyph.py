import math, functools
from fontTools.ttLib import TTFont
from fontTools.pens.basePen import BasePen
from fontTools.varLib import instancer
from shapely.geometry import Polygon
from shapely.ops import unary_union
from shapely import affinity
import paths
G = '/usr/share/fonts/truetype/sand-box/google/'   # unused candidate fonts from earlier rounds (not vendored)
FONTS = {
 'jost': (G + 'Jost/Jost-VariableFont_wght.ttf', 500),
 'chakra': (G + 'Chakra Petch/ChakraPetch-SemiBold.ttf', None),
 'grotesk': (paths.SPACE_GROTESK, 500),
 'michroma': (G + 'Michroma/Michroma-Regular.ttf', None),
}
class FlatPen(BasePen):
    def __init__(s, gs): super().__init__(gs); s.contours = []; s.cur = []
    def _moveTo(s, p): s.cur = [p]
    def _lineTo(s, p): s.cur.append(p)
    def _curveToOne(s, p1, p2, p3):
        p0 = s.cur[-1]
        for i in range(1, 49):
            t = i/48; mt = 1 - t
            s.cur.append((mt**3*p0[0] + 3*mt*mt*t*p1[0] + 3*mt*t*t*p2[0] + t**3*p3[0], mt**3*p0[1] + 3*mt*mt*t*p1[1] + 3*mt*t*t*p2[1] + t**3*p3[1]))
    def _qCurveToOne(s, p1, p2):
        p0 = s.cur[-1]
        for i in range(1, 33):
            t = i/32; mt = 1 - t
            s.cur.append((mt*mt*p0[0] + 2*mt*t*p1[0] + t*t*p2[0], mt*mt*p0[1] + 2*mt*t*p1[1] + t*t*p2[1]))
    def _closePath(s):
        if len(s.cur) > 2: s.contours.append(s.cur)
        s.cur = []
    _endPath = _closePath
@functools.lru_cache(None)
def load(name):
    path, w = FONTS[name]; f = TTFont(path)
    if w and 'fvar' in f: f = instancer.instantiateVariableFont(f, {'wght': w})
    return f
def glyph_poly(name, ch):
    f = load(name); cmap = f.getBestCmap(); gn = cmap[ord(ch)]; gs = f.getGlyphSet()
    pen = FlatPen(gs); gs[gn].draw(pen)
    pos, neg = [], []
    for c in pen.contours:
        P = Polygon(c)
        if P.area == 0: continue
        (neg if P.exterior.is_ccw else pos).append(P.buffer(0))   # TrueType/CFF outers run clockwise
    if not pos: pos, neg = neg, pos
    geom = unary_union(pos).difference(unary_union(neg)) if neg else unary_union(pos)
    adv = f['hmtx'][gn][0]
    return geom, adv
def metrics(name):
    f = load(name); os2 = f['OS/2']; return f['head'].unitsPerEm, os2.sxHeight, os2.sCapHeight
def text_poly(name, text, track=0, size=1.0):
    parts = []; x = 0; boxes = []
    for ch in text:
        g, adv = glyph_poly(name, ch); parts.append((ch, affinity.translate(g, x, 0), x, adv)); x += adv + track
    return parts, x - track
def stem_width(name):
    g, adv = glyph_poly(name, 'l'); x0, y0, x1, y1 = g.bounds; return x1 - x0, g
