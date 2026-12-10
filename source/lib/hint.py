from r5geo import *
from PIL import Image, ImageDraw, ImageFont
import paths
F = paths.SPACE_MONO
# per size: (n px per R, x of reference -> px, y of reference -> px)
HINT = {
 'cube': {'ref': (-5*R/3, 1.0), 16: (4, 2, 13), 24: (6, 3, 19), 32: (8, 4, 25), 48: (12, 6, 38)},
 'longarm': {'ref': (-4/3, -2*R/3), 16: (4, 1, 4), 24: (6, 2, 6), 32: (8, 2, 8), 48: (10, 7, 14)},
}
def hinted_svg(mk, g, N, fill=NAVY, bg=IVORY):
    n, ox, oy = HINT[mk][N]; k = n/R; rx, ry = HINT[mk]['ref']
    o = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {N} {N}" width="{N}" height="{N}"><rect width="{N}" height="{N}" fill="{bg}"/><g transform="translate({ox},{oy}) scale({k:.5f}) translate({-rx:.5f},{-ry:.5f})"><path d="{poly_d(g)}" fill="{fill}" fill-rule="evenodd"/></g></svg>'
    return o
def raster(svg, N, path):
    render_png(svg, path, w=N, h=N); return Image.open(path).convert('RGB')
def mag(im, f=10, grid=True):
    big = im.resize((im.width*f, im.height*f), Image.NEAREST)
    if grid:
        d = ImageDraw.Draw(big)
        for i in range(im.width + 1): d.line([(i*f, 0), (i*f, big.height)], fill=(200, 194, 184), width=1)
        for j in range(im.height + 1): d.line([(0, j*f), (big.width, j*f)], fill=(200, 194, 184), width=1)
    return big
def sheet(mk, g, name, title):
    f = ImageFont.truetype(F, 18); fs = ImageFont.truetype(F, 14)
    W = 1500; im = Image.new('RGB', (W, 760), IVORY); d = ImageDraw.Draw(im)
    d.text((24, 14), title, fill=NAVY, font=f)
    # magnified comparisons: 16 and 24, unhinted vs hinted
    x = 24
    for N in (16, 24):
        fr = frame_for(g, pad=0.06, lift=0.0)
        un = raster(mark_svg(g, frame=fr, size=N), N, f'/tmp/u{N}.png')
        hi = raster(hinted_svg(mk, g, N), N, f'masters/{name}-{N}px-hinted.png')
        for lab, imx in (('unhinted', un), ('hinted', hi)):
            m = mag(imx, 10 if N == 16 else 7); im.paste(m, (x, 50)); d.text((x, 50 + m.height + 6), f'{N} px {lab}', fill=GRAPHITE, font=fs); x += m.width + 24
    # ladder 16 24 32 48 128 both polarities, actual size
    y0 = 240; x = 24
    for N in (16, 24, 32, 48, 128):
        for p, (fl, bg) in enumerate(((NAVY, IVORY), (IVORY, NAVY))):
            if N in HINT[mk]: s = hinted_svg(mk, g, N, fl, bg)
            else: s = mark_svg(g, fill=fl, bg=bg, frame=frame_for(g), size=N)
            imx = raster(s, N, f'/tmp/l.png'); im.paste(imx, (x, y0 + p*180 + (128 - N)))
            if p == 0 and N == 128: imx.save(f'masters/{name}-128px.png')
        d.text((x, y0 + 360), f'{N}', fill=GRAPHITE, font=fs); x += max(N, 40) + 40
    d.text((24, y0 + 400), 'Hinting: key edges snapped to whole pixels (' + ('verticals every R = 4/6/8/12 px' if mk == 'cube' else 'bar top and bottom on rows; bar = 4/6/8/10 px') + '). 128 px is unhinted.', fill=GRAPHITE, font=fs)
    im = im.crop((0, 0, 1240, y0 + 430)); im.save(f'sheets/sizes-{name}.png'); return im
if __name__ == '__main__':
    sheet('cube', cube_variants()['CB-B'][1], 'CB-1', 'CB-1 (master CB-B) · pixel-hinted 16 / 24 px and size ladder 16 · 24 · 32 · 48 · 128, both polarities')
    sheet('longarm', longarm_variants()['LA-B'][1], 'LA-1', 'LA-1 (master LA-B) · pixel-hinted 16 / 24 px and size ladder 16 · 24 · 32 · 48 · 128, both polarities')
