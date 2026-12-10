from common import *
from drafting import *
from logo import logo
SB = {'pantograph': (0.22, 0.13), 'lattice': (0.16, 0.09), 'outline': (0.40, 0.31)}
SPEC = {'pantograph': 'width 0.60 x-height, stroke 0.10, round bowls, free diagonals, round pen',
        'lattice': 'width 0.46 x-height, stroke 0.12, squared bowls (r 0.15), k on 60/120 lines, slashed zero',
        'outline': 'width 0.50, stroke 0.24 expanded with flat ends, drawn as contour only, k on 60/120'}
def text_svg(hand, txt, x, y, xh, colour=NAVY, sb=None, track=0.0):
    H = HANDS[hand]; sb = SB[hand][0] if sb is None else sb
    L, adv = H.layout(txt, track=track, sb=sb)
    return svg_paths(L, H.sw, xh, x, y, colour, outline=(hand == 'outline')), adv*xh
def panel(hand, W=1300, H=330):
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}"><rect width="{W}" height="{H}" fill="{IVORY}"/>']
    s, _ = text_svg(hand, 'abcdefghijklmnopqrstuvwxyz', 24, 78, 40); o.append(s)
    s, _ = text_svg(hand, '0123456789 .,:-/°×±ø#', 24, 150, 40); o.append(s)
    # in context: a mark with a dimension line and labels
    m, mw, mh = logo('mark', 900, 40, h=200, clear=False); o.append(m)
    y = 262; o.append(f'<g stroke="{GRAPHITE}" stroke-width="1"><line x1="900" y1="{y}" x2="{900+mw:.1f}" y2="{y}"/><line x1="900" y1="{y-8}" x2="900" y2="{y+8}"/><line x1="{900+mw:.1f}" y1="{y-8}" x2="{900+mw:.1f}" y2="{y+8}"/>'
             f'<line x1="900" y1="244" x2="900" y2="{y+10}" stroke-dasharray="2 3"/><line x1="{900+mw:.1f}" y1="150" x2="{900+mw:.1f}" y2="{y+10}" stroke-dasharray="2 3"/></g>')
    s, a = text_svg(hand, '1.98u', 0, 0, 13, GRAPHITE); o.append(f'<g transform="translate({900+mw/2-a/2:.1f},{y+22})">{s}</g>')
    s, _ = text_svg(hand, 'long arm 60° · stroke 0.866u', 1010, 120, 13, GRAPHITE); o.append(s)
    s, _ = text_svg(hand, 'project 07 · rev 03 · 2026-12-09', 24, 222, 20, GRAPHITE); o.append(s)
    s, _ = text_svg(hand, 'digital and physical maker', 24, 286, 28, NAVY); o.append(s)
    o.append('</svg>'); return svg2im(''.join(o))
def sheet():
    TAG = {'pantograph': 'A', 'lattice': 'B · THE DRAFTING HAND (locked in v1.1)', 'outline': 'C · for large engraving and signage'}
    ps = [titled(panel(k), f'{TAG[k]} · {HANDS[k].name} · {SPEC[k]}') for k in ['pantograph', 'lattice', 'outline']]
    return vstack(ps, 10)
def legibility():
    rows = []
    words = 'maker nik · rn m nk · kernel 60°'
    for hand in ['pantograph', 'lattice', 'outline']:
        for lab, sb in (('normal', SB[hand][0]), ('tight', SB[hand][1])):
            cells = []
            for xh in (6, 8, 11):
                W = 360; Hh = int(xh*2.6) + 10
                s, a = text_svg(hand, words, 6, xh*1.6 + 4, xh, NAVY, sb=sb)
                im = svg2im(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{Hh}"><rect width="{W}" height="{Hh}" fill="{IVORY}"/>{s}</svg>')
                cells.append(im)
            # zoom of the 8 px render, first 120 px
            z = cells[1].crop((0, 0, 150, cells[1].height)); z = z.resize((z.width*3, z.height*3), Image.NEAREST)
            row = hstack([hstack(cells, 6, IVORY), z], 10, 'white')
            lbl = Image.new('RGB', (row.width, 18), 'white'); ImageDraw.Draw(lbl).text((4, 2), f'{HANDS[hand].name} · {lab} spacing (side bearing {sb:.2f} x-height) · x-height 6, 8, 11 px at actual size · right: 8 px zoomed 3x', fill=NAVY, font=F(11))
            rows.append(vstack([lbl, row], 0, 'white'))
    # narrow test
    cells = []
    for w in (0.40, 0.46, 0.52):
        h = Hand(w=w, r=0.15*w/0.46, sw=0.12, lattice=True); L, adv = h.layout('rn m nk mn kernel', sb=0.12)
        s = svg_paths(L, h.sw, 30, 10, 52, NAVY)
        im = svg2im(f'<svg xmlns="http://www.w3.org/2000/svg" width="420" height="72"><rect width="420" height="72" fill="{IVORY}"/>{s}</svg>')
        s8 = svg_paths(L, h.sw, 8, 4, 16, NAVY); sm = svg2im(f'<svg xmlns="http://www.w3.org/2000/svg" width="110" height="22"><rect width="110" height="22" fill="{IVORY}"/>{s8}</svg>')
        im.paste(sm.resize((330, 66), Image.NEAREST).crop((0, 0, 330, 40)), (0, 0)) if False else None
        cnt = (1.62*w/2 - 0.12)/0.12
        d = ImageDraw.Draw(im); d.text((10, 2), f'width {w:.2f} x-height · m counter {cnt:.1f} strokes', fill=GRAPHITE, font=F(11))
        cells.append(vstack([im, sm.resize((330, 66), Image.NEAREST)], 0, IVORY))
    lbl = Image.new('RGB', (1300, 18), 'white'); ImageDraw.Draw(lbl).text((4, 2), 'narrowing test, lattice hand, at 30 px and at 8 px x-height zoomed 3x. m counter = gap inside each arch, in stroke widths', fill=NAVY, font=F(11))
    rows.append(vstack([lbl, hstack(cells, 10, 'white')], 0, 'white'))
    return vstack(rows, 8, 'white', pad=8)
if __name__ == '__main__':
    sheet().save('/tmp/s1_draft.png'); legibility().save('/tmp/s1_leg.png')
