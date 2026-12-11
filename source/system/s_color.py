from common import *
from colors import to_oklab
from tokens import L as TL, PAPER, STONE, STONE2
from lat import *
from rend import poly_d, svg_png
from shapely.geometry import Polygon as SP, box
from shapely.ops import unary_union
from shapely import affinity
from s_type import SG, PLEX, PMONO
MARKPTS = [(298, 103.46), (296, 100), (200, 100), (100, 273.21), (150, 359.81), (248.49, 361.25), (250.49, 357.78), (200, 273.21)]
MP = SP([(x, -y) for x, y in MARKPTS])  # y up, centi-u
def sw(d, x, y, w, h, c, name, sub, dark=False):
    d.rectangle((x, y, x + w, y + h), fill=c, outline='#C9C4BA')
    fg = IVORY if cr(c, IVORY) > cr(c, NAVY) else NAVY
    d.text((x + 10, y + 10), name, font=PMONO(13, 'Medium'), fill=fg); d.text((x + 10, y + 30), c, font=PMONO(13), fill=fg)
    if sub: d.text((x + 10, y + h - 22), sub, font=PMONO(11), fill=fg)
def palette_sheet():
    W, H = 1300, 860; im = Image.new('RGB', (W, H), 'white'); d = ImageDraw.Draw(im)
    d.text((16, 10), 'Core four (locked)', font=PMONO(14, 'Medium'), fill=NAVY)
    for n, (nm, c, sub) in enumerate([('ink navy', NAVY, 'primary'), ('warm ivory', IVORY, 'ground'), ('graphite', GRAPHITE, 'neutral'), ('copper', COPPER, 'accent only')]):
        sw(d, 16 + n*322, 34, 310, 110, c, nm, sub)
    d.text((16, 158), 'Supporting colours (v1.1)', font=PMONO(14, 'Medium'), fill=NAVY)
    rows = [[('navy 900', NAVY, 'core'), ('navy hover', '#263748', 'button hover'), ('navy pressed', '#0B1C2B', 'button pressed')],
            [('copper text', '#885236', '5.01 on ivory'), ('copper flat', COPPER, '3.88 on ivory'), ('copper light', '#C5896C', '5.00 on navy: accent on navy'), ('copper tint', TL['copper']['copper-tint'], 'selection'), ('metal: see right', '#B87333', 'foil only, never flat')],
            [('paper', PAPER, 'card'), ('ivory', IVORY, 'ground'), ('stone', STONE, 'band'), ('stone strong', STONE2, 'pressed / disabled'), ('hairline', TL['surface']['hairline'], 'navy 12%')],
            [('graphite', GRAPHITE, '7.53 on ivory'), ('graphite 600', '#5F6468', '4.72 meta text'), ('graphite 500', '#6E7276', '3.83 control edge'), ('graphite 300', '#A9A7A1', 'disabled edge'), ('grid', TL['maze']['grid-line'], 'maze grid')],
            [('brick (error)', '#A3342A', '5.38'), ('verdigris (success)', '#2E6A57', '5.00'), ('ochre (warning)', '#7A5A12', '5.02'), ('lapis (info, play ink)', '#2F5FA7', '5.00'), ('', '', '')]]
    y = 182
    for r in rows:
        for n, (nm, c, sub) in enumerate(r):
            if not c: continue
            if nm.startswith('metal'):
                # simulated metallic swatch: banded gradient
                g = Image.new('RGB', (246, 96)); gd = ImageDraw.Draw(g)
                for x in range(246):
                    t = 0.5 + 0.5*math.sin(x/246*math.pi*2.2 + 0.6)
                    gd.line((x, 0, x, 96), fill=mix('#6E3F27', '#E3A889', t))
                im.paste(g, (16 + n*254, y)); d.text((26 + n*254, y + 10), 'metallic copper', font=PMONO(13, 'Medium'), fill=IVORY); d.text((26 + n*254, y + 74), 'foil or real copper', font=PMONO(11), fill=IVORY)
                continue
            sw(d, 16 + n*254, y, 246, 96, c, nm, sub)
        y += 106
    # hue check
    x0 = 16; y0 = y + 6
    d.text((x0, y0), 'Not orange: OKLCH hue and chroma', font=PMONO(14, 'Medium'), fill=NAVY)
    for n, (nm, c) in enumerate([('copper', COPPER), ('old site copper', '#9C421C'), ('old social copper', '#E26A36'), ('orange', '#C8702A')]):
        Lh, a, b = to_oklab(c); C = math.hypot(a, b); h = math.degrees(math.atan2(b, a)) % 360
        x = x0 + n*322; d.rectangle((x, y0 + 26, x + 60, y0 + 66), fill=c)
        d.text((x + 70, y0 + 28), f'{nm} {c}', font=PMONO(12), fill=NAVY); d.text((x + 70, y0 + 46), f'hue {h:.0f}°  chroma {C:.3f}', font=PMONO(12), fill=GRAPHITE)
    return im.crop((0, 0, W, y0 + 80))
# ---- two-colour marks
def knot():
    s = dict(orients(MARK))
    s = [o for o, k in orients(MARK) if k == (0, False)][0]
    pl = [tr_c(c, -2, -1) for c in s]
    orb = [[rot_c(c, k) for c in pl] for k in (0, 2, 4)]
    return [unary_union([cpoly(c) for c in p]) for p in orb], unary_union([cpoly(c) for c in HEX])
def two_colour():
    long_ = MP.intersection(box(0, -273.21, 400, 0)); short = MP.intersection(box(0, -400, 400, -273.21))
    notch = MP.convex_hull.difference(MP).buffer(-0.01).buffer(0.01)
    marks, hexv = knot()
    def scene(items, win, W, bg):
        im, _ = svg_png(items, win, W, bg=bg); return im
    mw = box(60, -400, 340, -60)
    opts = []
    # A split strokes
    A = [lambda bg, f1, f2: [(long_, f1, None, 0), (short, f2, None, 0)], mw]
    B = [lambda bg, f1, f2: [(MP, f1, None, 0), (notch, f2, None, 0)], mw]
    sc = 100
    kw = box(-2.6, -2.4, 2.6, 2.4)
    C = [lambda bg, f1, f2: [(marks[0], f2, bg, 1.5), (marks[1], f1, bg, 1.5), (marks[2], f1, bg, 1.5)], kw]
    names = [('A · SPLIT STROKE (not used; 64 px and up only)', 'long arm navy, short arm copper: shows the mark is two lattice strokes'),
             ('B · COUNTER (not used)', 'the notch the arms enclose, filled in copper: negative space made positive'),
             ('C · SEAL (the two-colour emblem)', 'three marks close a hexagon around a hexagon void; one mark copper')]
    cols = []
    for (fn, win), (t, sub) in zip([A, B, C], names):
        big = scene(fn(IVORY, NAVY, COPPER), win, 300, IVORY)
        rev = scene(fn(NAVY, IVORY, '#C5896C'), win, 150, NAVY)
        one = scene(fn(IVORY, NAVY, mix(IVORY, NAVY, 0.45)), win, 150, IVORY)
        s32 = scene(fn(IVORY, NAVY, COPPER), win, 32, IVORY); s32 = s32.resize((s32.width*2, s32.height*2), Image.NEAREST)
        right = vstack([rev, one], 6, 'white')
        body = hstack([big, right], 8, 'white')
        lab = Image.new('RGB', (body.width, 44 + s32.height), 'white'); dd = ImageDraw.Draw(lab)
        words = sub.split(); ln = ''; yy = 2
        for wd in words:
            if dd.textlength(ln + ' ' + wd, font=PMONO(12)) > body.width - 8: dd.text((4, yy), ln, font=PMONO(12), fill=GRAPHITE); yy += 18; ln = wd
            else: ln = (ln + ' ' + wd).strip()
        dd.text((4, yy), ln, font=PMONO(12), fill=GRAPHITE)
        dd.text((4, 44), '32 px, 2x:', font=PMONO(12), fill=GRAPHITE); lab.paste(s32, (100, 40))
        cols.append(titled(vstack([body, lab], 4, 'white'), t, h=24))
    return hstack(cols, 14, 'white')
if __name__ == '__main__':
    palette_sheet().save('/tmp/s1_pal.png'); two_colour().save('/tmp/s1_two.png')

def seal_in_pattern():
    """v1.3.0 figure: the seal shown only as the repeating unit inside the jaali, with one unit outlined."""
    from story import seal_field, to_svg
    from shapely.ops import unary_union
    W, H, S = 900, 420, 30
    pieces = seal_field()
    items = [(g.buffer(-0.06, join_style=2), NAVY, None, 0) for g, kind, k, mn in pieces if kind != 'H']
    base = svg2im(''.join(to_svg(items, W, H, 0.6, 0.3, S, bg=IVORY)) + '</svg>')
    unit = unary_union([g for g, kind, k, mn in pieces if mn == (0, 0)])
    ring = unit.buffer(0.2, join_style=2).difference(unit.buffer(0.08, join_style=2))
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}">']
    for q in ([ring] if ring.geom_type == 'Polygon' else list(ring.geoms)):
        d = ''
        for r in [q.exterior] + list(q.interiors):
            d += 'M' + ' L'.join(f'{W/2 + (x - 0.6)*S:.1f},{H/2 - (y - 0.3)*S:.1f}' for x, y in list(r.coords)[:-1]) + 'Z'
        o.append(f'<path d="{d}" fill="{COPPER}" fill-rule="evenodd"/>')
    o.append('</svg>')
    ov = Image.open(io.BytesIO(cairosvg.svg2png(bytestring=''.join(o).encode()))).convert('RGBA')
    base = base.convert('RGBA'); base.alpha_composite(ov); base = base.convert('RGB')
    d = ImageDraw.Draw(base)
    d.rectangle((16, H - 44, W - 16, H - 12), fill=IVORY)
    d.text((24, H - 38), 'outlined in copper: one seal (3 marks + hexagon void), the repeating unit of the jaali', font=PMONO(14), fill=GRAPHITE)
    return titled(base, 'SEAL: ONLY AS THE REPEATING UNIT INSIDE THE JAALI PATTERN (retired as a standalone emblem, v1.3.0)', h=24)
