"""Round 9 lockups: the intact mark beside the wordmark. Font units, y-up. u = the mark's rhombus side."""
from wm import *
LA_ROT = {'<': (60, False), '>': (240, False)}
def mark_geom(mk, orient_key='<'):
    """mark in its own units (u = 1), y-up, oriented. Long Arm in the 60 degree stance; Cube Bar CB-1 upright."""
    if mk == 'la':
        rot, fx = LA_ROT[orient_key]; return orient(LA, rot, False, fx)
    return CB
def height_u(m): b = m.bounds; return b[3] - b[1]
def unit_for(W, mh=1.0, mk='la', orient_key='<'):
    """rhombus side u of the mark whose bbox height is mh x the word's ascender height"""
    return mh*W.asc/height_u(mark_geom(mk, orient_key))
def scaled(mk, u, orient_key='<'):
    m = mark_geom(mk, orient_key); return affinity.scale(m, u, u, origin=(0, 0))
def horizontal(mk, W, orient_key='<', mh=1.0, gap_u=0.5, valign='base', clear_u=1.0, mark_override=None):
    u = unit_for(W, mh, mk, orient_key); m = mark_override if mark_override is not None else scaled(mk, u, orient_key); wb = W.bounds; gap = gap_u*u
    m = place(m, x=0, y=0) if valign == 'base' else place(m, x=0, cy=W.cap/2)
    mb = m.bounds; dx = mb[2] + gap - wb[0]
    word = affinity.translate(W.geom, dx, 0)
    allb = unary_union([m, word]).bounds
    return dict(mark=m, word=word, u=u, gap=gap, kind='h', clear=clear_u*u, bounds=allb, letters=[(c, affinity.translate(g, dx, 0)) for c, g, *_ in W.letters], W=W, dx=dx)
def stacked(mk, W, orient_key='<', mh=1.6, gap_u=0.5, clear_u=1.0, mark_override=None):
    u = unit_for(W, mh, mk, orient_key); m = mark_override if mark_override is not None else scaled(mk, u, orient_key); wb = W.bounds; gap = gap_u*u
    word = W.geom; wcx = (wb[0] + wb[2])/2
    ocx = 0.5*(m.centroid.x + (m.bounds[0] + m.bounds[2])/2)
    m = affinity.translate(m, wcx - ocx, 0)
    m = place(m, y=wb[3] + gap)
    allb = unary_union([m, word]).bounds
    return dict(mark=m, word=word, u=u, gap=gap, kind='s', clear=clear_u*u, bounds=allb, letters=[(c, g) for c, g, *_ in W.letters], W=W, dx=0)
def draw(lk, path, w=1200, reverse=False, copper=False, pad_u=None, guides=False, bg=None):
    fg = IVORY if reverse else NAVY; bgc = bg or (NAVY if reverse else IVORY)
    b = lk['bounds']; pad = (pad_u if pad_u is not None else lk['clear'])
    items = [(lk['word'], fg), (lk['mark'], (COPPER if copper else fg))]
    s, h = svg_of(items, bg=bgc, size_w=w, pad=pad, bounds=b); render_png(s, path, w, h); return Image.open(path).convert('RGB')

# ---------------- round 10 additions
LA_ROT['M'] = (60, False)     # 'M' = the x-mirror of '<' (rejected alternative for '>'), handled in mark_geom below
_mark_geom_r9 = mark_geom
def mark_geom(mk, orient_key='<'):
    if mk == 'la' and orient_key == 'M': return affinity.scale(orient(LA, 60, False, False), -1, 1, origin=(0, 0))
    return _mark_geom_r9(mk, orient_key)
def horizontal_after(mk, W, orient_key='>', mh=1.0, gap_u=0.5, clear_u=1.0):
    """the mark AFTER the word: word first, then gap, then mark; baseline aligned"""
    u = unit_for(W, mh, mk, orient_key); m = scaled(mk, u, orient_key); wb = W.bounds; gap = gap_u*u
    word = W.geom; m = place(m, x=wb[2] + gap, y=0)
    allb = unary_union([m, word]).bounds
    return dict(mark=m, word=word, u=u, gap=gap, kind='h', clear=clear_u*u, bounds=allb, letters=[(c, g) for c, g, *_ in W.letters], W=W, dx=0)
