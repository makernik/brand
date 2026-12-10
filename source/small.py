from fin import *
import struct, io, cairosvg
def hinted(g, N, fg, bg, fill):
    """mark snapped to the pixel grid: top, bottom, left and right edges on whole pixels (small non-uniform scale). bg None = transparent."""
    b = g.bounds; w, h = b[2] - b[0], b[3] - b[1]; side = max(w, h)
    S = N*fill/side; pw, ph = max(2, round(w*S)), max(2, round(h*S)); x0 = (N - pw)//2; y0 = (N - ph)//2
    sx, sy = pw/w, ph/h; tx = x0 - b[0]*sx; ty = y0 + b[3]*sy
    rect = f'<rect width="{N}" height="{N}" fill="{bg}"/>' if bg else ''
    sv = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {N} {N}" width="{N}" height="{N}">{rect}<g transform="translate({tx:.4f},{ty:.4f}) scale({sx:.5f},{-sy:.5f})"><path d="{poly_d(g)}" fill="{fg}" fill-rule="evenodd"/></g></svg>'
    png = cairosvg.svg2png(bytestring=sv.encode(), output_width=N, output_height=N)
    return Image.open(io.BytesIO(png)).convert('RGBA'), dict(pw=pw, ph=ph, stretch=sx/sy)
def icon_tile(g, S, fg, bg, scale=0.56, shape='full'):
    b = g.bounds; side = max(b[2] - b[0], b[3] - b[1])/scale; cx, cy = optical_centre(g)
    if shape == 'full': shp = f'<rect width="{side}" height="{side}" fill="{bg}"/>'
    elif shape == 'round': shp = f'<rect width="{side}" height="{side}" rx="{side*0.2237}" fill="{bg}"/>'
    else: shp = f'<circle cx="{side/2}" cy="{side/2}" r="{side/2}" fill="{bg}"/>'
    s = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {side} {side}" width="{S}" height="{S}">{shp}<g transform="translate({side/2 - cx},{side/2 + cy}) scale(1,-1)"><path d="{poly_d(g)}" fill="{fg}" fill-rule="evenodd"/></g></svg>'
    return Image.open(io.BytesIO(cairosvg.svg2png(bytestring=s.encode(), output_width=S, output_height=S))).convert('RGBA')
def flat(im, bg='white'):
    b = Image.new('RGBA', im.size, bg); b.alpha_composite(im); return b.convert('RGB')
def write_ico(path, ims):
    data = []; 
    for im in ims:
        bio = io.BytesIO(); im.save(bio, 'PNG'); data.append((im.width, im.height, bio.getvalue()))
    off = 6 + 16*len(data); hdr = struct.pack('<HHH', 0, 1, len(data)); ent = b''; body = b''
    for w, h, d in data:
        ent += struct.pack('<BBBBHHII', w % 256, h % 256, 0, 0, 1, 32, len(d), off + len(body)); body += d
    open(path, 'wb').write(hdr + ent + body)
SIZES_SMALL = (16, 24, 32, 48)
def build_small():
    g = mark_geom('la', '<'); info = {}
    for N in SIZES_SMALL:
        fill = 0.78 if N <= 24 else 0.74
        for nm, fg, bg in (('navy-on-ivory', NAVY, IVORY), ('ivory-on-navy', IVORY, NAVY), ('navy', NAVY, None), ('ivory', IVORY, None)):
            im, inf = hinted(g, N, fg, bg, fill); im.save(f'{FIN}/small/mark-{N}-{nm}.png') if bg else im.save(f'{FIN}/small/mark-{N}-{nm}.png'); info[N] = inf
    # favicon: ivory mark on a navy tile (reads on light and dark browser chrome)
    fav = {N: hinted(g, N, IVORY, NAVY, 0.78 if N <= 24 else 0.74)[0] for N in SIZES_SMALL}
    write_ico(f'{FIN}/favicon/favicon.ico', [fav[N] for N in SIZES_SMALL])
    fav[16].save(f'{FIN}/favicon/favicon-16x16.png'); fav[32].save(f'{FIN}/favicon/favicon-32x32.png'); fav[48].save(f'{FIN}/favicon/favicon-48x48.png')
    # favicon.svg: same tile, vector (for browsers that take SVG)
    side = 32; b = g.bounds; k = side*0.74/(b[3] - b[1]); cx, cy = optical_centre(g)
    open(f'{FIN}/favicon/favicon.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {side} {side}" width="{side}" height="{side}"><title>makernik</title><rect width="{side}" height="{side}" fill="{NAVY}"/><g transform="translate({side/2 - cx*k:.3f},{side/2 + cy*k:.3f}) scale({k:.5f},{k:.5f})"><path fill="{IVORY}" fill-rule="evenodd" d="{path_d(g, 0)}"/></g></svg>')
    return info
def build_app_icons():
    g = mark_geom('la', '<'); out = {}
    for S in (1024, 512, 384, 256, 192, 180, 167, 152, 144, 120, 96, 72):
        im = flat(icon_tile(g, S, IVORY, NAVY)); im.save(f'{FIN}/app-icons/app-icon-{S}.png')
    hinted(g, 48, IVORY, NAVY, 0.74)[0].convert('RGB').save(f'{FIN}/app-icons/app-icon-48.png')
    flat(icon_tile(g, 512, IVORY, NAVY)).save(f'{FIN}/app-icons/app-icon-maskable-512.png'); flat(icon_tile(g, 192, IVORY, NAVY)).save(f'{FIN}/app-icons/app-icon-maskable-192.png')
    icon_tile(g, 1024, IVORY, NAVY, shape='round').save(f'{FIN}/app-icons/app-icon-rounded-preview-1024.png')
    flat(icon_tile(g, 800, IVORY, NAVY)).save(f'{FIN}/app-icons/social-avatar-800.png')
    icon_tile(g, 800, IVORY, NAVY, shape='circle').save(f'{FIN}/app-icons/social-avatar-circle-preview-800.png')
    # safe-zone check: farthest mark vertex from the tile centre, as a fraction of the tile side (maskable safe zone radius = 0.40, circle crop radius = 0.50)
    b = g.bounds; side = max(b[2] - b[0], b[3] - b[1])/0.56; cx, cy = optical_centre(g)
    far = max(math.hypot(x - cx, y - cy) for x, y in g.exterior.coords)/side
    return far
def build_pngs():
    F = {'mark': 800, 'horizontal': 2400, 'stacked': 1600}
    for form, w in F.items():
        for name, fg, bg in VERSIONS: cairosvg.svg2png(url=f'{FIN}/svg/{form}-{name}.svg', write_to=f'{FIN}/png/{form}-{name}-{w}w.png', output_width=w)
    cairosvg.svg2png(url=f'{FIN}/svg/horizontal-copper-mark-on-ivory.svg', write_to=f'{FIN}/png/horizontal-copper-mark-on-ivory-2400w.png', output_width=2400)
if __name__ == '__main__':
    write_masters(); info = build_small(); far = build_app_icons(); build_pngs()
    print(info, 'farthest vertex', round(far, 3))
