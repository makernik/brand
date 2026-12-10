from b_word import *
NAMES = {'la': 'Long Arm', 'cb': 'Cube Bar'}
def ink_variants(lk, w, reverse=False, copper=False, **kw): return lockup_panel(lk, w, reverse=reverse, copper=copper, **kw)[0]
def lockup_sheet(mk, Wd, w=1300):
    h = horizontal(mk, Wd); s = stacked(mk, Wd)
    rows = []
    for rev, cop, lab in ((False, False, 'ink on ivory'), (True, False, 'reversed'), (False, True, 'copper accent (the mark only)')):
        im = ink_variants(h, w, rev, cop); label(im, f'{NAMES[mk]} · horizontal · {lab}', (10, 6), 14, IVORY if rev else GRAPHITE); rows.append(im)
    tiles = []
    tw = (w - 20)//3
    for rev, cop, lab in ((False, False, 'ink'), (True, False, 'reversed'), (False, True, 'copper accent')):
        im = ink_variants(s, tw, rev, cop); label(im, f'stacked · {lab}', (10, 6), 13, IVORY if rev else GRAPHITE); tiles.append(im)
    row2 = stack_h(tiles, 10, 'white')
    out = [stack_v(rows, 10, 'white'), row2]
    if mk == 'cb':
        s2 = stacked('cb', Wd, mark_override=scaled_cb2(Wd)); 
        a, _, _ = lockup_panel(s2, tw); label(a, 'CB-2 faceted, large sizes only', (10, 6), 13)
        b, _, _ = lockup_panel(s2, tw, reverse=True); label(b, 'CB-2 reversed', (10, 6), 13, IVORY)
        c, _, _ = lockup_panel(s2, tw, copper=True); label(c, 'CB-2 copper accent', (10, 6), 13)
        out.append(stack_h([a, b, c], 10, 'white'))
    return stack_v(out, 10, 'white')
def scaled_cb2(Wd):
    u = unit_for(Wd, 1.6, 'cb'); return affinity.scale(CB2, u, u, origin=(0, 0))
def rhombus(x, y, s):
    return Polygon([(x, y), (x + s, y), (x + 1.5*s, y + S60*s), (x + 0.5*s, y + S60*s)])
def dim_h(x0, x1, y, tick=0.12):
    return f'<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" stroke="{COPPER}" stroke-width="5"/><line x1="{x0}" y1="{y-tick*100}" x2="{x0}" y2="{y+tick*100}" stroke="{COPPER}" stroke-width="5"/><line x1="{x1}" y1="{y-tick*100}" x2="{x1}" y2="{y+tick*100}" stroke="{COPPER}" stroke-width="5"/>'
def dim_v(y0, y1, x, tick=0.12):
    return f'<line x1="{x}" y1="{y0}" x2="{x}" y2="{y1}" stroke="{COPPER}" stroke-width="5"/><line x1="{x-tick*100}" y1="{y0}" x2="{x+tick*100}" y2="{y0}" stroke="{COPPER}" stroke-width="5"/><line x1="{x-tick*100}" y1="{y1}" x2="{x+tick*100}" y2="{y1}" stroke="{COPPER}" stroke-width="5"/>'
def spacing(mk, Wd, kind='h', w=1000, ok='<', title=None):
    lk = horizontal(mk, Wd, ok) if kind == 'h' else stacked(mk, Wd, ok); u = lk['u']; b = lk['bounds']
    m = lk['mark']; mb = m.bounds; wb = lk['word'].bounds
    cz = (b[0] - u, b[1] - u, b[2] + u, b[3] + u)
    ex = f'<rect x="{cz[0]}" y="{cz[1]}" width="{cz[2]-cz[0]}" height="{cz[3]-cz[1]}" fill="none" stroke="{COPPER}" stroke-width="6" stroke-dasharray="26 16"/>'
    ex += f'<rect x="{mb[0]}" y="{mb[1]}" width="{mb[2]-mb[0]}" height="{mb[3]-mb[1]}" fill="none" stroke="{GRAPHITE}" stroke-width="3" stroke-dasharray="6 8"/>'
    ex += f'<rect x="{wb[0]}" y="{wb[1]}" width="{wb[2]-wb[0]}" height="{wb[3]-wb[1]}" fill="none" stroke="{GRAPHITE}" stroke-width="3" stroke-dasharray="6 8"/>'
    lab = []   # (x, y, text) in font units
    if kind == 'h':
        ym = b[1] - 0.5*u; ex += dim_h(mb[2], wb[0], -0.35*u)           # gap below the baseline
        lab.append(((mb[2] + wb[0])/2, -0.35*u - 0.35*u, '0.5u'))
        ex += dim_h(cz[0], b[0], (b[1] + b[3])/2); lab.append(((cz[0] + b[0])/2, (b[1] + b[3])/2 + 0.12*u, '1u'))
        ex += dim_v(b[3], cz[3], (b[0] + b[2])/2); lab.append(((b[0] + b[2])/2 + 0.12*u, (b[3] + cz[3])/2, '1u'))
        ex += dim_h(b[2], cz[2], (b[1] + b[3])/2); lab.append(((b[2] + cz[2])/2, (b[1] + b[3])/2 + 0.12*u, '1u'))
        ex += dim_v(cz[1], b[1], (b[0] + b[2])/2); lab.append(((b[0] + b[2])/2 + 0.12*u, (cz[1] + b[1])/2, '1u'))
    else:
        ex += dim_v(mb[1] - lk['gap'], mb[1], mb[2] + 0.3*u) if False else ''
        gx = mb[2] + 0.35*u; ex += dim_v(wb[3], mb[1], gx); lab.append((gx + 0.12*u, (wb[3] + mb[1])/2, '0.5u'))
        ex += dim_h(cz[0], b[0], (b[1] + b[3])/2); lab.append(((cz[0] + b[0])/2, (b[1] + b[3])/2 + 0.12*u, '1u'))
        ex += dim_v(b[3], cz[3], (b[0] + b[2])/2); lab.append(((b[0] + b[2])/2 + 0.12*u, (b[3] + cz[3])/2, '1u'))
        ex += dim_h(b[2], cz[2], (b[1] + b[3])/2); lab.append(((b[2] + cz[2])/2, (b[1] + b[3])/2 + 0.12*u, '1u'))
        ex += dim_v(cz[1], b[1], (b[0] + b[2])/2); lab.append(((b[0] + b[2])/2 + 0.12*u, (cz[1] + b[1])/2, '1u'))
    # legend: the unit rhombus
    leg = rhombus(cz[0], cz[1] - 1.5*u, u)
    bounds = (cz[0], cz[1] - 2.0*u, cz[2], cz[3])
    im, mp, k = panel([(lk['word'], NAVY, 1.0), (lk['mark'], NAVY, 1.0), (leg, COPPER, 0.9)], bounds, 0.15*u, w, IVORY, extra_svg=ex)
    d = ImageDraw.Draw(im); f = F(max(13, int(w/55)))
    for x, y, t in lab:
        px, py = mp(x, y); d.text((px, py), t, fill=COPPER, font=f, anchor='mm')
    lx, ly = mp(cz[0] + 1.9*u, cz[1] - 1.1*u)
    hu = height_u(mark_geom(mk, ok))
    d.text((lx, ly), f'u = rhombus side of the mark', fill=GRAPHITE, font=f, anchor='lm')
    d.text((lx, ly + f.size*1.5), f'mark height = ascender = {hu:.2f}u' if kind == 'h' else f'mark height = 1.6 × ascender = {hu:.2f}u', fill=GRAPHITE, font=f, anchor='lm')
    label(im, title or f'{NAMES[mk]} · {"horizontal" if kind == "h" else "stacked"} spacing', (10, 6), 14)
    return im
if __name__ == '__main__':
    Wd = W9('grotesk', 'A')
    for mk in ('la', 'cb'):
        lockup_sheet(mk, Wd).save(f'/tmp/lk_{mk}.png')
        stack_v([spacing(mk, Wd, 'h', 1100), spacing(mk, Wd, 's', 1100)], 10, 'white').save(f'/tmp/sp_{mk}.png')
