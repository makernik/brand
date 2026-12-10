from small import *
from b_word import guide_svg, ext_line, letter_diff
from b10 import edge_guides, k_parts
FRM = None
def frm():
    global FRM
    if FRM is None: FRM = forms()
    return FRM
def fpanel(form, fg, bg, w, copper=False, pad=0):
    d = frm()[form]; items = [(d['word'], fg), (d['mark'], COPPER if copper else fg)] if d['word'] is not None else [(d['mark'], fg)]
    return panel(items, (0, 0, d['W'], d['H']), pad, w, bg)[0]
def lockup_sheet(w=1300):
    a = fpanel('horizontal', NAVY, IVORY, w); b = fpanel('horizontal', IVORY, NAVY, w)
    th = (w - 20)//3; hh = int(th*frm()['stacked']['H']/frm()['stacked']['W'])
    s1 = fpanel('stacked', NAVY, IVORY, th); s2 = fpanel('stacked', IVORY, NAVY, th)
    m = fpanel('mark', NAVY, IVORY, int(th*0.6)); mm = Image.new('RGB', (th, s1.height), IVORY); mm.paste(m.resize((int(s1.height*m.width/m.height), s1.height)) if m.height > s1.height else m, ((th - min(m.width, th))//2, (s1.height - m.height)//2 if m.height < s1.height else 0))
    return stack_v([a, b, stack_h([s1, s2, mm], 10, 'white')], 10, 'white', width=w)
def lattice_svg(bounds, u, ox, oy, op=0.55, color=COPPER, w=2.2):
    """triangular lattice lines (0, 60, 120 degrees) through the lattice point (ox, oy), spacing u, clipped to bounds (y-up units)"""
    x0, y0, x1, y1 = bounds; out = []
    R = math.hypot(x1 - x0, y1 - y0)
    h = u*S60
    for ang in (0, 60, 120):
        a = math.radians(ang); d = (math.cos(a), math.sin(a)); n = (-d[1], d[0])
        # offset of the lattice lines of this family along the normal
        k0 = ((x0 - ox)*n[0] + (y0 - oy)*n[1]); vals = [((x - ox)*n[0] + (y - oy)*n[1]) for x in (x0, x1) for y in (y0, y1)]
        for i in range(math.floor(min(vals)/h), math.ceil(max(vals)/h) + 1):
            c = (ox + n[0]*i*h, oy + n[1]*i*h); p = (c[0] - d[0]*R, c[1] - d[1]*R); q = (c[0] + d[0]*R, c[1] + d[1]*R)
            seg = LineString([p, q]).intersection(box(*bounds))
            if seg.is_empty: continue
            (ax, ay), (bx, by) = list(seg.coords)[0], list(seg.coords)[-1]
            out.append(f'<line x1="{ax:.2f}" y1="{ay:.2f}" x2="{bx:.2f}" y2="{by:.2f}" stroke="{color}" stroke-width="{w}" stroke-opacity="{op}"/>')
    return ''.join(out)
def construction_sheet(w=1300):
    u = 100.0; m = mark_geom('la', '<'); mg = affinity.scale(m, u, u, origin=(0, 0)); b = mg.bounds; pad = 0.7*u
    bnds = (b[0] - pad, b[1] - pad, b[2] + pad, b[3] + pad)
    # lattice anchored on a mark vertex ((0.0833, 1.299) u)
    vx, vy = 0.0833*u, 1.299*u
    ex = lattice_svg(bnds, u, vx, vy, 0.5, COPPER, 1.6)
    vs = [(0.0833, 1.299), (-0.9167, -0.433), (-0.4167, -1.299), (0.0833, -0.433), (1.0433, 1.299)]
    ex += ''.join(f'<circle cx="{x*u:.1f}" cy="{y*u:.1f}" r="4.5" fill="{COPPER}"/>' for x, y in vs)
    # overshoot callouts are in the text; draw the rhombus legend
    pa, mpa, k = panel([(mg, NAVY, 0.9)], bnds, 0, 560, IVORY, extra_svg=ex)
    d = ImageDraw.Draw(pa); label(pa, 'the mark on its lattice: u = one rhombus side', (8, 6), 12)
    # right: the mark and the k at lockup scale, with their 60 and 120 degree edge lines
    uu = unit_for(WO, 1.0, 'la', '<'); mm_ = scaled('la', uu, '<'); mm_ = place(mm_, x=0, y=0)
    kg = [l for l in WO.letters if l[0] == 'k'][0][1]; kg = affinity.translate(kg, mm_.bounds[2] + 0.5*uu - kg.bounds[0], 0)
    gl = edge_guides(mm_, L=1100) + ''.join(edge_guides(p, L=1100) for p in getattr(kg, 'geoms', [kg]))
    gl += f'<line x1="-400" y1="0" x2="3000" y2="0" stroke="{GRAPHITE}" stroke-width="2"/><line x1="-400" y1="{WO.xh}" x2="3000" y2="{WO.xh}" stroke="{GRAPHITE}" stroke-width="2" stroke-dasharray="4 8"/><line x1="-400" y1="{WO.asc}" x2="3000" y2="{WO.asc}" stroke="{GRAPHITE}" stroke-width="2" stroke-dasharray="4 8"/>'
    ub = unary_union([mm_, kg]).bounds
    pb, _, _ = panel([(mm_, NAVY), (kg, NAVY)], (ub[0] - 60, ub[1] - 140, ub[2] + 60, ub[3] + 140), 0, w - 560 - 14, IVORY, extra_svg=gl)
    label(pb, 'mark and k at lockup scale: baseline, x-height and ascender; dashed = edges at 60° and 120°', (8, 6), 12)
    top = stack_h([pa, pb], 14, 'white', valign='mid')
    diff = letter_diff(WO, W0)
    wp = word_panel(WO, w, 'tuning B, round dot, as built (copper = what differs from Space Grotesk Medium as drawn)', W0)
    wp = Image.fromarray(__import__('numpy').array(wp)); 
    # strip: the changed letters
    cells = []
    spec = [(2, 'k · arm and leg on 60° lines'), (3, 'e · terminal cut on a 60° line'), (4, 'r · terminal cut on a 60° line'), (1, 'a · tail spur on a 60° line'), (6, 'i · the font\'s round dot')]
    cw = (w - 8*4)//5
    for idx, lab in spec:
        tuned = WO.letters[idx]; base = W0.letters[idx]
        gt = affinity.translate(tuned[1], -tuned[1].bounds[0], 0); gb = affinity.translate(base[1], -base[1].bounds[0], 0)
        bx = unary_union([gt, gb]).bounds; cx = (bx[0] + bx[2])/2
        im, _, _ = panel([(gb, COPPER, 0.55), (gt, NAVY, 1.0)], (cx - 270, -110, cx + 270, 820), 20, cw, IVORY); label(im, lab, (6, 4), 11); cells.append(im)
    return stack_v([top, wp, stack_h(cells, 8, 'white')], 12, 'white', width=w)
def clearspace_sheet(w=1300):
    cw = (w - 20)//2
    a = spacing('la', WO, 'h', w, '<', title='horizontal lockup'); 
    b = spacing('la', WO, 's', cw, '<', title='stacked lockup')
    # mark alone: 1u clear space
    u = 100.0; m = affinity.scale(mark_geom('la', '<'), u, u, origin=(0, 0)); mb = m.bounds; cz = (mb[0] - u, mb[1] - u, mb[2] + u, mb[3] + u)
    ex = f'<rect x="{cz[0]}" y="{cz[1]}" width="{cz[2]-cz[0]}" height="{cz[3]-cz[1]}" fill="none" stroke="{COPPER}" stroke-width="2.5" stroke-dasharray="10 6"/>'
    ex += dim_h(cz[0], mb[0], (mb[1] + mb[3])/2) + dim_h(mb[2], cz[2], (mb[1] + mb[3])/2) + dim_v(mb[3], cz[3], (mb[0] + mb[2])/2) + dim_v(cz[1], mb[1], (mb[0] + mb[2])/2)
    ex = ex.replace('stroke-width="5"', 'stroke-width="2.2"')
    c, mp, k = panel([(m, NAVY)], (cz[0] - 20, cz[1] - 20, cz[2] + 20, cz[3] + 20), 0, cw, IVORY, extra_svg=ex); d = ImageDraw.Draw(c); f = F(13)
    for x, y in ((cz[0] + 0.5*u, (mb[1] + mb[3])/2 + 0.2*u), (cz[2] - 0.5*u, (mb[1] + mb[3])/2 + 0.2*u), ((mb[0] + mb[2])/2 + 0.3*u, cz[3] - 0.5*u), ((mb[0] + mb[2])/2 + 0.3*u, cz[1] + 0.5*u)):
        px, py = mp(x, y); d.text((px, py), '1u', fill=COPPER, font=f, anchor='mm')
    label(c, 'mark alone: 1u clear space; icons set their own grid', (8, 6), 12)
    return stack_v([a, stack_h([b, c], 20, 'white', valign='mid')], 12, 'white', width=w)
