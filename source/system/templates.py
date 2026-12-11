"""Templates, v1.1: the Open Graph image (1200x630) as outlined SVG plus PNG, and drafting-hand artwork.

All text in the SVGs is outlined (Space Grotesk 500 tagline, drafting-hand address), so no font is needed to render them."""
import os, io
from common import *
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools.pens.svgPathPen import SVGPathPen
from logo import logo
from s_app import jaali_svg
from s_draft import text_svg, SB
from drafting import HANDS, svg_paths

_sg = {}
def sg_outlines(text, size, weight=500):
    """Space Grotesk outlines as SVG path elements, baseline at y=0, starting at x=0. Returns (svg, advance)."""
    if weight not in _sg:
        f = TTFont(paths.SPACE_GROTESK); _sg[weight] = instancer.instantiateVariableFont(f, {'wght': weight})
    f = _sg[weight]; gs = f.getGlyphSet(); cmap = f.getBestCmap(); hm = f['hmtx']; sc = size/f['head'].unitsPerEm
    x = 0; ds = []
    for ch in text:
        g = cmap[ord(ch)]; pen = SVGPathPen(gs); gs[g].draw(pen); d = pen.getCommands()
        if d: ds.append(f'<path transform="translate({x*sc:.3f},0) scale({sc:.6f},{-sc:.6f})" d="{d}"/>')
        x += hm[g][0]
    return ''.join(ds), x*sc

def og_svg(line1='Apps and builds', line2='from the workshop.', address='hello.makernik.com'):
    W, H = 1200, 630
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="MakerNik: {line1} {line2}">',
         '<title>MakerNik Open Graph template, 1200 x 630</title>',
         f'<rect width="{W}" height="{H}" fill="{IVORY}"/>']
    pat = jaali_svg(420, H, 30, IVORY, NAVY, cx=0.6, cy=0.3)
    o.append(f'<svg x="780" y="0" width="420" height="{H}">' + pat[pat.index('>') + 1:])
    s, lw, lh = logo('horizontal', 72, 64, w=400); o.append(s)
    asc = ImageFont.truetype(paths.SPACE_GROTESK, 64).getmetrics()[0]
    for txt, (x, y) in ((line1, (80, 270)), (line2, (80, 344))):
        d, w = sg_outlines(txt, 64)
        o.append(f'<g id="tagline" fill="{NAVY}" transform="translate({x},{y + asc})">{d}</g>')
    o.append(f'<g id="dimension" stroke="{COPPER}" stroke-width="2"><line x1="82" y1="446" x2="402" y2="446"/><line x1="82" y1="440" x2="82" y2="452"/><line x1="402" y1="440" x2="402" y2="452"/></g>')
    o.append(f'<g id="address" transform="translate(80,470)">{text_svg("lattice", address, 2, 40, 22, GRAPHITE)[0]}</g>')
    o.append('</svg>\n')
    return ''.join(o)

def drafting_sheet(hand):
    """Specimen of a drafting hand: alphabet, figures, symbols, and sample annotations. Outlined vector artwork."""
    H = HANDS[hand]; xh = 100.0   # x-height 100 units
    lines = ['abcdefghijklmnopqrstuvwxyz', '0123456789', '.,:-\u00b7/\u00b0\u00d7\u00b1\u00f8#', 'project 07 \u00b7 rev 03 \u00b7 2026-12-09', 'digital and physical maker']
    pad = 60; lh = 1.9*xh
    widths = [H.layout(t, sb=SB[hand][0])[1]*xh for t in lines]
    W = max(widths) + 2*pad; Ht = pad + len(lines)*lh + 40
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W:.0f}" height="{Ht:.0f}" viewBox="0 0 {W:.2f} {Ht:.2f}" role="img" aria-label="MakerNik drafting hand: {H.name}">',
         f'<title>MakerNik drafting hand: {H.name}</title>']
    for n, t in enumerate(lines):
        y = pad + xh + n*lh
        o.append(f'<g>{text_svg(hand, t, pad, y, xh, NAVY)[0]}</g>')
    o.append('</svg>\n')
    return ''.join(o)

def drafting_glyphs(hand, colour=NAVY):
    """One SVG per glyph, x-height 100 units, baseline at y = 140, glyph starts at x = 20. Transparent background."""
    H = HANDS[hand]; xh = 100.0; out = {}
    chars = 'abcdefghijklmnopqrstuvwxyz0123456789'
    syms = {'.': 'period', '\u00b7': 'middot', ',': 'comma', ':': 'colon', '-': 'hyphen', '/': 'slash', '\u00b0': 'degree', '\u00d7': 'multiply', '\u00b1': 'plusminus', '\u00f8': 'diameter', '#': 'numbersign'}
    for ch in list(chars) + list(syms):
        Ls, adv = H.layout(ch, sb=0)
        w = adv*xh + 40; h = 200
        body = svg_paths(Ls, H.sw, xh, 20, 140, colour, outline=(hand == 'outline'))
        nm = syms.get(ch, ch)
        out[nm] = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w:.0f}" height="{h}" viewBox="0 0 {w:.2f} {h}" role="img" aria-label="drafting hand glyph {nm}">'
                   f'{body}</svg>\n')
    return out

def build(tdir):
    os.makedirs(tdir, exist_ok=True)
    s = og_svg(); open(os.path.join(tdir, 'og-1200x630.svg'), 'w').write(s)
    cairosvg.svg2png(bytestring=s.encode(), write_to=os.path.join(tdir, 'og-example-1200x630.png'))
    dd = os.path.join(tdir, 'drafting-hand'); os.makedirs(dd, exist_ok=True)
    for hand, stem in (('lattice', 'drafting-hand-lattice'), ('outline', 'drafting-hand-outline')):
        open(os.path.join(dd, f'{stem}-specimen.svg'), 'w').write(drafting_sheet(hand))
        gd = os.path.join(dd, f'{stem}-glyphs'); os.makedirs(gd, exist_ok=True)
        for nm, g in drafting_glyphs(hand).items(): open(os.path.join(gd, f'{nm}.svg'), 'w').write(g)
