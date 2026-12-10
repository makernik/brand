from r5screens import *
import screens as S4
from gallery import cells_poly
from PIL import Image, ImageDraw, ImageFont
import paths
F = paths.SPACE_MONO
W, H = 1200, 800
STONE2 = '#B9B2A6'
def scene(mk):
    if mk == 'cube': return layout(('cube', 7), Polygon(CB_PTS), radius=30), cube_variants()['CB-B'][1], (R/3, -0.5)
    return layout(('longarm', 52), Polygon(LA_PTS), radius=30), longarm_variants()['LA-B'][1], (-1/3, R/3)
def is_centre(g, tgt):
    return g.centroid.distance(tgt.centroid) < 1e-3
def carved(mk, stone, void, accent=None, sc=60):
    (pcs, (th, mir, tf, ts)), master, hub = scene(mk); tgt = Polygon(CB_PTS if mk == 'cube' else LA_PTS); c = tgt.centroid
    items = []
    if mk == 'cube':
        # pierced: stone is the field, every Cube Bar is a hole; 0.12 s ribs between holes, drilled (rounded) corners
        bg = stone
        for g, pc in pcs:
            col = accent if (accent and is_centre(g, tgt)) else void
            items.append((carve(g, 0.12, trim=0.04, rnd=0.035), f'fill="{col}"'))
    else:
        # stone arms around hexagon holes; 0.06 s joints
        bg = void
        for g, pc in pcs:
            col = accent if (accent and is_centre(g, tgt)) else stone
            items.append((carve(g, 0.06, trim=0.04, rnd=0.03), f'fill="{col}"'))
    return svg_scene(items, W, H, sc, bg, c.x, c.y)
def secondary(mk, sc=34):
    (pcs, (th, mir, tf, ts)), master, hub = scene(mk); tgt = Polygon(CB_PTS if mk == 'cube' else LA_PTS); c = tgt.centroid
    items = []
    if mk == 'cube':
        tones = {0: IVORY, 1: STONE2, 2: GRAPHITE}
        for (g, pc), t in zip(pcs, ts):
            rh, types = S4.rhombi(pc)
            for r, ty in zip(rh, types): items.append((tf(cells_poly(r), t).buffer(-0.05, join_style=2), f'fill="{tones[ty]}"'))
    else:
        from try_sec import orient_key
        keys = sorted(set(orient_key(g) for g, _ in pcs)); tones = [IVORY, STONE2, GRAPHITE]
        for g, pc in pcs: items.append((carve(g, 0.06), f'fill="{tones[keys.index(orient_key(g))]}"'))
    return svg_scene(items, W, H, sc, NAVY, c.x, c.y)
def emerge(mk, sc=70):
    (pcs, _), master, hub = scene(mk); tgt = Polygon(CB_PTS if mk == 'cube' else LA_PTS); c = tgt.centroid
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}"><rect width="{W}" height="{H}" fill="{IVORY}"/><g transform="translate({W/2},{H/2}) scale({sc}) translate({-c.x},{-c.y})">']
    for g, pc in pcs:
        if is_centre(g, tgt): continue
        dd = g.centroid.distance(c); op = max(0.0, 1.0 - dd/8.0)
        if op <= 0: continue
        sh = carve(g, 0.06 if mk != 'cube' else 0.12, rnd=0.0)
        fo = max(0.0, 0.22 - dd/20) if dd < 3.2 else 0
        o.append(f'<path d="{poly_d(sh)}" fill="{NAVY}" fill-opacity="{fo:.3f}" stroke="{GRAPHITE}" stroke-width="{1.5/sc:.4f}" stroke-opacity="{op:.3f}"/>')
    o.append(f'<circle cx="{hub[0]}" cy="{hub[1]}" r="1" fill="none" stroke="{COPPER}" stroke-width="{1.2/sc:.4f}" stroke-dasharray="{6/sc:.3f} {6/sc:.3f}"/>')
    o.append(f'<path d="{poly_d(master)}" fill="{NAVY}"/>')
    o.append(f'<circle cx="{hub[0]}" cy="{hub[1]}" r="{4/sc:.4f}" fill="{COPPER}"/>')
    o.append('</g></svg>'); return ''.join(o)
def triptych(paths, out, labels):
    ims = [Image.open(p).convert('RGB').resize((600, 400), Image.LANCZOS) for p in paths]
    im = Image.new('RGB', (len(ims)*610 - 10, 430), IVORY); d = ImageDraw.Draw(im); f = ImageFont.truetype(F, 14)
    for i, (x, l) in enumerate(zip(ims, labels)): im.paste(x, (i*610, 0)); d.text((i*610, 408), l, fill=GRAPHITE, font=f)
    im.save(out)
if __name__ == '__main__':
    for mk, tag in (('cube', 'c2'), ('longarm', 'l2')):
        render_png(carved(mk, IVORY, NAVY), f'screens/{tag}-ivory.png', W, H)
        render_png(carved(mk, NAVY, IVORY), f'screens/{tag}-navy.png', W, H)
        render_png(carved(mk, IVORY, NAVY, accent=COPPER), f'screens/{tag}-copper.png', W, H)
        render_png(secondary(mk), f'screens/{tag}-secondary.png', W, H)
        render_png(emerge(mk), f'screens/{tag}-emerge.png', W, H)
        triptych([f'screens/{tag}-{v}.png' for v in ('ivory', 'navy', 'copper')], f'sheets/screen-{mk}.png', ['ivory stone · navy void', 'navy stone · ivory void', 'copper accent: the mark itself'])
        triptych([f'screens/{tag}-secondary.png', f'screens/{tag}-emerge.png'], f'sheets/screen2-{mk}.png', ['larger scale · secondary figure (tonal study)', 'mark emerging from pattern (animation still)'])
        print(mk)
