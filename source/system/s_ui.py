import os
from common import *
from tokens import L as TL, PAPER, STONE, STONE2
from s_type import SG, PLEX, PMONO, PLEXC
from logo import logo
def btn(d, x, y, label, fill, fg, border=None, ring=None, ringbg=IVORY, f=None, pad=18, h=40):
    f = f or PLEX(15, 500); w = d.textlength(label, font=f) + 2*pad
    if ring: d.rectangle((x - 4, y - 4, x + w + 4, y + h + 4), outline=ring, width=2)
    d.rectangle((x, y, x + w, y + h), fill=fill if fill != 'transparent' else None, outline=border, width=2 if border else 0)
    d.text((x + pad, y + 10), label, font=f, fill=fg); return w
def note(d, x, y, t, c=GRAPHITE): d.text((x, y), t, font=PMONO(11), fill=c)
def states(theme='light', W=1300):
    T = TL   # light only (v1.1: no dark mode at launch)
    bg = T['surface']['bg']; txt = T['text']['primary']; sec = T['text']['secondary']
    im = Image.new('RGB', (W, 430), bg); d = ImageDraw.Draw(im)
    bp, bs, ln = T['button_primary'], T['button_secondary'], T['link']
    d.text((20, 14), 'Primary', font=PMONO(12, 'Medium'), fill=sec)
    x = 20
    for nm, fill, ring in [('default', bp['fill'], None), ('hover', bp['hover'], None), ('pressed', bp['pressed'], None), ('focus', bp['fill'], bp['focus-ring']), ('disabled', bp['disabled-fill'], None)]:
        fg = bp['label'] if nm != 'disabled' else bp['disabled-label']
        w = btn(d, x, 40, 'Start a project', fill, fg, ring=ring)
        note(d, x, 92, f'{nm} {fill}', sec); note(d, x, 106, f'label {cr(fg, fill):.2f}:1' if nm != 'disabled' else 'exempt; not clickable', sec); x += w + 34
    d.text((20, 136), 'Secondary', font=PMONO(12, 'Medium'), fill=sec)
    x = 20
    for nm, fill, ring in [('default', 'transparent', None), ('hover', bs['hover'], None), ('pressed', bs['pressed'], None), ('focus', 'transparent', bs['focus-ring'])]:
        w = btn(d, x, 162, 'View plans', fill, bs['label'], border=bs['border'], ring=ring)
        f2 = bg if fill == 'transparent' else fill
        note(d, x, 214, f'{nm} {fill}', sec); note(d, x, 228, f'label {cr(bs["label"], f2):.2f}:1', sec); x += w + 34
    w = btn(d, x, 162, 'View plans', 'transparent', bs.get('disabled-label', '#8A8E91'), border=bs.get('disabled-border', '#6E7276')); note(d, x, 214, 'disabled', sec)
    d.text((20, 258), 'Link', font=PMONO(12, 'Medium'), fill=sec)
    x = 20; f = PLEX(16, 400)
    for nm, c, u, uw, ring in [('default', ln['text'], ln['underline'], 1, None), ('hover', ln['hover-text'], ln.get('hover-underline', ln['hover-text']), 2, None), ('focus', ln['text'], ln['underline'], 1, T['accent']['focus-ring'])]:
        t = 'Download the plans'; tw = d.textlength(t, font=f)
        if ring: d.rectangle((x - 4, 280, x + tw + 4, 310), outline=ring, width=2)
        d.text((x, 284), t, font=f, fill=c); d.line((x, 305, x + tw, 305), fill=u, width=uw)
        note(d, x, 318, f'{nm} {c}', sec); note(d, x, 332, f'{cr(c, bg):.2f}:1 on bg', sec); x += tw + 70
    # semantic
    x = 760; d.text((x, 258), 'Status text', font=PMONO(12, 'Medium'), fill=sec)
    for n, (k, c) in enumerate(T['semantic'].items()):
        yy = 282 + n*30; d.rectangle((x, yy + 3, x + 12, yy + 15), fill=c)
        d.text((x + 22, yy), {'error': 'Wall hit: try another turn', 'success': 'Maze solved in 42 moves', 'warning': 'Unsaved changes', 'info': 'Tip: hold shift to draw'}[k], font=PLEX(15, 500), fill=c)
        note(d, x + 280, yy + 3, f'{k} {c}  {cr(c, bg):.2f}:1', sec)
    d.text((20, 372), 'Focus ring: 2 px ' + T['accent']['focus-ring'] + ', 2 px offset. Ring against the background: ' + f"{cr(T['accent']['focus-ring'], bg):.2f}:1 (needs 3:1).", font=PMONO(11), fill=sec)
    return im
def surfaces(theme='light', W=1300):
    T = TL   # light only (v1.1: no dark mode at launch)
    S = T['surface']; txt = T['text']['primary']; sec = T['text']['secondary']; ter = T['text']['tertiary']
    im = Image.new('RGB', (W, 330), S['bg']); d = ImageDraw.Draw(im)
    d.text((20, 14), 'Surfaces', font=PMONO(12, 'Medium'), fill=sec)
    # band
    d.rectangle((20, 40, 620, 300), fill=S['band']); note(d, 32, 48, f"band {S['band']}", sec)
    d.rectangle((44, 74, 330, 280), fill=S['raised'], outline=S['hairline']); note(d, 56, 82, f"raised {S['raised']}", sec)
    d.text((56, 104), 'Workbench lamp', font=SG(22), fill=txt); d.text((56, 136), 'Birch ply, 24 parts', font=PLEX(14), fill=sec)
    d.line((56, 166, 316, 166), fill=S['hairline'], width=1); note(d, 56, 172, f"hairline {S['hairline']}", ter)
    d.text((56, 196), 'meta · rev 03 · 2 h', font=PMONO(12), fill=ter); note(d, 56, 216, f"tertiary {cr(ter, S['raised']):.2f}:1", ter)
    # input
    d.text((356, 80), 'Email', font=PLEX(14, 500), fill=txt)
    d.rectangle((356, 104, 600, 144), fill=S['raised'], outline=S['border-control'], width=1); d.text((368, 115), 'you@example.com', font=PLEX(15), fill=ter)
    note(d, 356, 150, f"control edge {cr(S['border-control'], S['raised']):.2f}:1", sec)
    # maze
    M = T['maze']; x0, y0, cs, n = 680, 40, 26, 10
    d.rectangle((x0, y0, x0 + cs*n, y0 + cs*n), fill=M['field'])
    for k in range(n + 1):
        d.line((x0 + k*cs, y0, x0 + k*cs, y0 + n*cs), fill=M['grid-line']); d.line((x0, y0 + k*cs, x0 + n*cs, y0 + k*cs), fill=M['grid-line'])
    import random; R = random.Random(4)
    walls = [((0, 0), (10, 0)), ((0, 10), (10, 10)), ((0, 0), (0, 9)), ((10, 1), (10, 10)), ((2, 0), (2, 6)), ((4, 2), (4, 10)), ((6, 0), (6, 7)), ((8, 3), (8, 10)), ((2, 8), (4, 8)), ((6, 9), (8, 9)), ((0, 3), (1, 3)), ((9, 5), (10, 5))]
    for (a, b), (c, e) in walls: d.line((x0 + a*cs, y0 + b*cs, x0 + c*cs, y0 + e*cs), fill=M['wall'], width=4)
    path = [(0.5, 9.5), (0.5, 0.5), (1.5, 0.5), (1.5, 7.5), (3.5, 7.5), (3.5, 1.5), (5.5, 1.5), (5.5, 8.5)]
    d.line([(x0 + px*cs, y0 + py*cs) for px, py in path], fill=M['play-ink'], width=4, joint='curve')
    d.ellipse((x0 + 0.2*cs, y0 + 9.2*cs, x0 + 0.8*cs, y0 + 9.8*cs), fill=M['start-exit']); d.rectangle((x0 + 9.2*cs, y0 + 0.2*cs, x0 + 9.8*cs, y0 + 0.8*cs), fill=M['start-exit'])
    xx = x0 + n*cs + 22
    for k, lab in [('field', 'field'), ('grid-line', 'grid line'), ('wall', 'wall'), ('start-exit', 'start / exit'), ('play-ink', 'play ink')]:
        c = M[k]; yy = 46 + 34*['field', 'grid-line', 'wall', 'start-exit', 'play-ink'].index(k)
        d.rectangle((xx, yy, xx + 18, yy + 18), fill=c, outline='#888'); d.text((xx + 26, yy), f'{lab} {c}', font=PMONO(12), fill=txt)
        if k not in ('field', 'grid-line'): note(d, xx + 26, yy + 16, f"{cr(c, M['field']):.2f}:1 on field", sec)
    return im
def type_scale(W=640):
    import json
    S = json.load(open(os.path.join(paths.TOKENS, 'type-scale.json')))['scale']
    im = Image.new('RGB', (W, 690), IVORY); d = ImageDraw.Draw(im); y = 16
    fam = {'display': lambda s, w: SG(s, w), 'text': lambda s, w: PLEX(s, w), 'mono': lambda s, w: PMONO(s), 'label-narrow': lambda s, w: PLEXC(s), 'annotation': lambda s, w: PLEXC(s)}
    sample = {'display': 'Make it real', 'h1': 'Workbench lamp', 'h2': 'How the joints lock', 'h3': 'Parts and material', 'body-lg': 'A folding shade cut on a 60° lattice.', 'body': 'Every joint is a rhombus, so parts nest on one sheet.',
              'small': 'Photo: the shade folded flat for shipping.', 'ui': 'Start a project', 'label': 'material  birch ply 3 mm', 'caption': 'fig. 3 · exploded view', 'annotation': 'stroke 0.866u · 60° · ø 12 mm'}
    for s in S:
        f = fam[s['family']](min(s['size_px'], 56), s['weight']); t = sample[s['token']]
        d.text((170, y), t, font=f, fill=NAVY)
        d.text((16, y + 4), f"{s['token']}", font=PMONO(11, 'Medium'), fill=NAVY); d.text((16, y + 20), f"{s['size_px']}/{s['line_px']} · {s['weight']}", font=PMONO(10), fill=GRAPHITE)
        y += max(s['line_px'], 34) + 12
    return im.crop((0, 0, W, y + 6))
def header_spec(W=1300):
    im = Image.new('RGB', (W, 250), 'white'); d = ImageDraw.Draw(im)
    # desktop header 80 px
    d.rectangle((0, 20, W, 100), fill=IVORY); d.line((0, 100, W, 100), fill=TL['surface']['hairline'])
    s, lw, lh = logo('horizontal', 0, 0, h=32)
    hdr = svg2im(f'<svg xmlns="http://www.w3.org/2000/svg" width="{int(lw)+1}" height="32"><rect width="{int(lw)+1}" height="32" fill="{IVORY}"/>{s}</svg>')
    im.paste(hdr, (40, 44))
    for n, t in enumerate(['Projects', 'Notes', 'About']): d.text((W - 420 + n*100, 50), t, font=PLEX(15, 500), fill=NAVY)
    btn(d, W - 150, 40, 'Contact', NAVY, IVORY, h=40)
    note(d, 40, 4, f'desktop header 80 px · horizontal-navy.svg at 32 px file height = {lw:.0f} px wide, ink {lw*0.9:.0f} px', NAVY)
    # mobile header 64 px, 390 wide
    mx = 40; my = 150
    d.rectangle((mx, my, mx + 390, my + 64), fill=IVORY, outline='#C9C4BA')
    s2, lw2, lh2 = logo('horizontal', 0, 0, h=28)
    h2 = svg2im(f'<svg xmlns="http://www.w3.org/2000/svg" width="{int(lw2)+1}" height="28"><rect width="{int(lw2)+1}" height="28" fill="{IVORY}"/>{s2}</svg>')
    im.paste(h2, (mx + 12, my + 18))
    for k in range(3): d.line((mx + 350, my + 24 + k*8, mx + 372, my + 24 + k*8), fill=NAVY, width=2)
    note(d, mx, my - 18, f'mobile 64 px · same file at 28 px: ink {lw2*0.9:.0f} px (min 96)', NAVY)
    # mark-only compact
    mx2 = 500
    d.rectangle((mx2, my, mx2 + 390, my + 64), fill=IVORY, outline='#C9C4BA')
    s3, lw3, lh3 = logo('mark', 0, 0, h=40)
    h3 = svg2im(f'<svg xmlns="http://www.w3.org/2000/svg" width="{int(lw3)+1}" height="40"><rect width="{int(lw3)+1}" height="40" fill="{IVORY}"/>{s3}</svg>')
    im.paste(h3, (mx2 + 8, my + 12)); note(d, mx2, my - 18, 'not recommended: mark alone in the header drops the name', NAVY)
    for k in range(3): d.line((mx2 + 350, my + 24 + k*8, mx2 + 372, my + 24 + k*8), fill=NAVY, width=2)
    note(d, 960, 150, 'theme-color: #E9E4DA (ivory)', NAVY); note(d, 960, 168, 'the bar continues the ivory header;', GRAPHITE); note(d, 960, 184, 'light theme only', GRAPHITE)
    return im
def ui_sheet_light():
    a = titled(states('light'), 'UI STATES · light (default)', h=24); b = titled(surfaces('light'), 'SURFACES, INPUT AND MAZEMAKER FIELD · light', h=24)
    c = titled(header_spec(), 'HEADER AND THEME COLOUR', h=24)
    return vstack([a, b, c], 10, 'white')
def type_specimen(W=640):
    return titled(type_scale(W), 'TYPE SCALE · desktop sizes · Space Grotesk 500 / IBM Plex Sans / Plex Mono / Plex Sans Condensed 500', h=24)
if __name__ == '__main__':
    ui_sheet_light().save('/tmp/s1_ui1.png')
