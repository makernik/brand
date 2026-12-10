from b_sheets import *
def nn(im, k): return im.resize((im.width*k, im.height*k), Image.NEAREST)
def small_lockup(lk, wpx, reverse=False):
    im, _, _ = lockup_panel(lk, wpx, reverse=reverse, pad=0.35*lk['u']); return im
import hint as R5H
CB_DOWN = r5geo.cube_variants()['CB-B'][1]
def fav_icon(mk, g, N, rev=False):
    fg, bg = (IVORY, NAVY) if rev else (NAVY, IVORY)
    if mk == 'cb' and N in (16, 24, 32, 48):                # round 5 hand-hinted CB-1 (verticals on whole pixels)
        render_png(R5H.hinted_svg('cube', CB_DOWN, N, fg, bg), '/tmp/_h.png', N, N); return Image.open('/tmp/_h.png').convert('RGB')
    return snapped_icon(g, N, fg, bg, fill=0.78 if N <= 24 else 0.74)[0]
def sizes_sheet(mk, Wd):
    h = horizontal(mk, Wd); g = mark_geom(mk, '<') if mk == 'la' else CB
    a = small_lockup(h, 120); b = small_lockup(h, 120, True)
    z = nn(a, 4); zr = nn(b, 4)
    hdr = Image.new('RGB', (1280, 36 + z.height + 8), 'white'); d = ImageDraw.Draw(hdr)
    d.text((10, 8), '120 px wide header: actual size (left), then 4× nearest-neighbour', fill=GRAPHITE, font=F(14))
    hdr.paste(a, (10, 40)); hdr.paste(b, (10, 40 + a.height + 14)); hdr.paste(z, (160, 36)); hdr.paste(zr, (160 + z.width + 20, 36))
    fav = Image.new('RGB', (1280, 250), 'white'); d = ImageDraw.Draw(fav)
    d.text((10, 8), 'Favicon, standalone mark: 16 · 24 · 32 · 48 px actual size (ink, reversed), then 24 px and 16 px at 8×' + ('  (hand-hinted round 5 masters)' if mk == 'cb' else '  (new 60° hinting: edges on whole pixels)'), fill=GRAPHITE, font=F(14))
    x = 10
    for N in (16, 24, 32, 48):
        for rev in (False, True): fav.paste(fav_icon(mk, g, N, rev), (x, 44 + (48 - N)//2)); x += N + 8
        x += 14
    x = 10
    for N, k in ((24, 8), (16, 8)):
        for rev in (False, True): im_ = nn(fav_icon(mk, g, N, rev), k); fav.paste(im_, (x, 100 + (24 - N)*4)); x += im_.width + 16
    icons = Image.new('RGB', (1280, 370), 'white'); d = ImageDraw.Draw(icons)
    d.text((10, 8), 'App icon (rounded square) and social avatar (circle), each with 96 px and 48 px', fill=GRAPHITE, font=F(14))
    x = 10; S = 190; sc = 0.56 if mk == 'la' else 0.60
    tiles = [('app icon', IVORY, NAVY, 'sq', g), ('copper accent', '#C58A66', NAVY, 'sq', g), ('light', NAVY, STONE, 'sq', g), ('avatar', IVORY, NAVY, 'ci', g), ('avatar, copper', COPPER, IVORY, 'ci', g)]
    if mk == 'cb': tiles.append(('CB-2, large only', IVORY, NAVY, 'sq', CB2))
    for lab, fg, bg, shape, gg in tiles:
        icons.paste(app_icon(gg, S, fg, bg, sc, shape), (x, 36)); d.text((x, 232), lab, fill=GRAPHITE, font=F(12))
        icons.paste(app_icon(gg, 96, fg, bg, sc, shape), (x, 254)); icons.paste(app_icon(gg, 48, fg, bg, sc, shape), (x + 104, 254 + 24))
        x += S + 20
    return stack_v([hdr, fav, icons], 10, 'white')
if __name__ == '__main__':
    Wd = W9('grotesk', 'A')
    for mk in ('la', 'cb'): sizes_sheet(mk, Wd).save(f'/tmp/sz_{mk}.png')
