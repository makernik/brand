from kit import *
def guide_svg(lines, color=COPPER, w=3, dash='14 10', op=0.9):
    return ''.join(f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" stroke="{color}" stroke-width="{w}" stroke-dasharray="{dash}" stroke-opacity="{op}"/>' for a, b in lines)
def ext_line(p, ang, L=1400):
    a = math.radians(ang); return ((p[0] - L*math.cos(a), p[1] - L*math.sin(a)), (p[0] + L*math.cos(a), p[1] + L*math.sin(a)))
def letter_diff(W, base):
    """material that differs from the as-drawn letter, letter by letter (each base letter moved to the tuned letter's origin)"""
    parts = []
    for (c, g, x, adv), (c0, g0, x0, adv0) in zip(W.letters, base.letters):
        b0 = affinity.translate(g0, x - x0, 0); d = g.symmetric_difference(b0)
        parts += [p for p in getattr(d, 'geoms', [d]) if p.area > 120]
    return unary_union(parts) if parts else Polygon()
def word_panel(W, w=1300, label_txt=None, diff_with=None, bg=IVORY, fg=NAVY):
    items = [(W.geom, fg)]
    if diff_with is not None: items.append((letter_diff(W, diff_with), COPPER, 1.0))
    im, mp, k = panel(items, W.bounds, 90, w, bg)
    if label_txt: label(im, label_txt, (10, 6), 14)
    return im
def k_construction(w=1200):
    """the k and the mark on the same 60 degree lines"""
    W0 = W9('grotesk', 'base'); WA = W9('grotesk', 'A')
    kA = [l for l in WA.letters if l[0] == 'k'][0][1]; k0 = [l for l in W0.letters if l[0] == 'k'][0][1]
    kb = kA.bounds; xh = WA.xh
    # mark beside the k: Long Arm at 60 degrees, same height as the ascender, shifted left
    m = scaled('la', unit_for(WA)); m = place(m, x=kb[0] - m.bounds[2] + m.bounds[2] - m.bounds[0] + 0 - (m.bounds[2]-m.bounds[0]) - 450, y=0)
    # guide lines: 60 and 120 degrees through the arm and leg centre lines
    lines = []
    s = kb[0]
    # stem right edge, arm centre at stem edge: reconstruct from KDEF
    sl, sr = glyph_poly('grotesk', 'l')[0].bounds[0] + kb[0] - glyph_poly('grotesk', 'l')[0].bounds[0], None
    items = [(kA, NAVY), (m, NAVY)]
    ex = ''
    # lines at 60 deg through the mark's vertices of the strokes and through the k diagonals: use bbox-based centre lines
    arm_c = (kb[0] + 103 + 0, 0.28*xh); xc = arm_c[0] + (0.5*xh - 0.28*xh)/T60
    for p, ang in ((arm_c, 60), ((xc, 0.5*xh), -60)):
        a, b = ext_line(p, ang, 900); ex += f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" stroke="{COPPER}" stroke-width="3.5" stroke-dasharray="16 10"/>'
    mc = m.centroid
    for ang in (60, -60, 0):
        a, b = ext_line((mc.x, mc.y), ang, 900); ex += f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" stroke="{COPPER}" stroke-width="2" stroke-dasharray="6 12" stroke-opacity="0.55"/>'
    ex += f'<line x1="-400" y1="0" x2="3800" y2="0" stroke="{GRAPHITE}" stroke-width="2"/><line x1="-400" y1="{xh}" x2="3800" y2="{xh}" stroke="{GRAPHITE}" stroke-width="2" stroke-dasharray="4 8"/>'
    b = unary_union([kA, m]).bounds
    im, mp, kk = panel(items, (b[0], -150, b[2], 780), 120, w, IVORY, extra_svg=ex)
    return im
if __name__ == '__main__':
    Wb, WA, WB = W9('grotesk', 'base'), W9('grotesk', 'A'), W9('grotesk', 'B')
    r = [word_panel(Wb, 1300, 'Space Grotesk Medium, as drawn'), word_panel(WA, 1300, 'Tuning A, very subtle: k on 60° lines, r terminal nicked on the 60° line (copper = changed)', Wb), word_panel(WB, 1300, 'Tuning B, moderately geometric: + a spur, e terminal and hexagon dot on 60° lines', Wb)]
    stack_v(r, 6, 'white').save('/tmp/wm_sheet.png'); k_construction().save('/tmp/kcon.png')
