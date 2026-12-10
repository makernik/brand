"""Final master lockup package. Long Arm '<' + Space Grotesk 'makernik', round 9 tuning B with the round i dot ('Bo').
Geometry is built in font units (y-up), then normalised so that 1 SVG unit = 0.01 u, u = the mark's rhombus side."""
import os, sys, math, json, shutil
from b10 import *          # kit, lockups, sheets (round 10 copy)
FIN = paths.LOGO
WD = WO                    # final wordmark = tuning 'Bo': tuning B letters, round dot
INK = {'navy': NAVY, 'ivory': IVORY, 'graphite': GRAPHITE, 'black': '#000000', 'white': '#FFFFFF', 'copper': COPPER}
def lockups():
    return dict(horizontal=horizontal('la', WD, '<'), stacked=stacked('la', WD, '<'))
def norm_geoms(lk, clear_u=1.0):
    """-> (mark, word, W, H) in centi-u, y-up, origin at the clear-space corner"""
    u = lk['u']; k = 100.0/u; b = lk['bounds']; c = 100*clear_u
    f = lambda g: affinity.translate(affinity.scale(g, k, k, origin=(0, 0)), -b[0]*k + c, -b[1]*k + c)
    W = (b[2] - b[0])*k + 2*c; H = (b[3] - b[1])*k + 2*c
    return f(lk['mark']), f(lk['word']), W, H
def norm_mark(clear_u=1.0):
    u = 100.0; m = mark_geom('la', '<'); b = m.bounds; c = 100*clear_u
    g = affinity.translate(affinity.scale(m, u, u, origin=(0, 0)), -b[0]*u + c, -b[1]*u + c)
    return g, (b[2] - b[0])*u + 2*c, (b[3] - b[1])*u + 2*c
def num(v):
    s = f'{v:.2f}'.rstrip('0').rstrip('.'); return '0' if s in ('-0', '') else s
def path_d(g, H):
    out = []
    for pg in getattr(g, 'geoms', [g]):
        for ring in [pg.exterior] + list(pg.interiors):
            c = list(ring.coords)[:-1]
            out.append('M' + ' '.join(f'{num(x)} {num(H - y)}' for x, y in c) + 'Z')
    return ''.join(out)
def svg_doc(parts, W, H, title, desc, bg=None, px_per_u=20):
    """parts: [(id, geom, fill)]; every glyph is an outlined path, no text, no fonts."""
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {num(W)} {num(H)}" width="{num(W*px_per_u/100)}" height="{num(H*px_per_u/100)}" role="img" aria-label="{title}">',
         f'<title>{title}</title><desc>{desc}</desc>']
    if bg: o.append(f'<rect id="background" width="{num(W)}" height="{num(H)}" fill="{bg}"/>')
    for pid, g, fill in parts:
        if g is not None and not g.is_empty: o.append(f'<path id="{pid}" fill="{fill}" fill-rule="evenodd" d="{path_d(g, H)}"/>')
    o.append('</svg>'); return ''.join(o)
VERSIONS = [('navy', NAVY, None), ('on-ivory', NAVY, IVORY), ('reversed', IVORY, NAVY), ('graphite', GRAPHITE, None), ('black', '#000000', None), ('white', '#FFFFFF', None)]
NAMES_F = {'mark': 'makernik mark (Long Arm)', 'horizontal': 'makernik horizontal lockup', 'stacked': 'makernik stacked lockup'}
def forms():
    L = lockups(); out = {}
    mg, W, H = norm_mark(); out['mark'] = dict(mark=mg, word=None, W=W, H=H)
    for k, lk in L.items():
        m, w, W, H = norm_geoms(lk); out[k] = dict(mark=m, word=w, W=W, H=H)
    return out
def write_masters():
    F = forms(); files = []
    for form, d in F.items():
        for name, fg, bg in VERSIONS:
            parts = [('wordmark', d['word'], fg), ('mark', d['mark'], fg)]
            fn = f'{FIN}/svg/{form}-{name}.svg'
            desc = {'on-ivory': 'ink navy #192A3A on warm ivory #E9E4DA', 'reversed': 'ivory #E9E4DA on navy #192A3A', 'navy': 'ink navy #192A3A, transparent background', 'graphite': 'one-colour graphite #41464A, transparent background', 'black': 'one-colour black, transparent background', 'white': 'one-colour white, transparent background'}[name]
            open(fn, 'w').write(svg_doc(parts, d['W'], d['H'], NAMES_F[form], desc + '. 1 unit = 0.01 u (u = the mark rhombus side). viewBox includes 1u clear space on every side. Outlined, no text.', bg)); files.append(fn)
    d = F['horizontal']; fn = f'{FIN}/svg/horizontal-copper-mark-on-ivory.svg'
    open(fn, 'w').write(svg_doc([('wordmark', d['word'], NAVY), ('mark', d['mark'], COPPER)], d['W'], d['H'], NAMES_F['horizontal'], 'copper #9B6347 mark with navy wordmark on ivory (the one copper variant; copper is an accent only). 1 unit = 0.01 u. Outlined.', IVORY)); files.append(fn)
    return F, files
if __name__ == '__main__':
    F, files = write_masters()
    for k, d in F.items(): print(k, round(d['W'], 1), round(d['H'], 1), 'u:', round(d['W']/100, 3), round(d['H']/100, 3))
    print(len(files))
