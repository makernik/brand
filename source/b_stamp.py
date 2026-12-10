from b_sizes import *
from PIL import ImageFilter
SPREAD, TOOL = 0.12, 0.25     # mm: ink spread per side (rubber stamp), minimum engraved line (V-bit / laser kerf), as in round 5
def to_mm(g, width_mm):
    b = g.bounds; k = width_mm/(b[2] - b[0]); return affinity.scale(affinity.translate(g, -b[0], -b[1]), k, k, origin=(0, 0)), k
def sim(g, width_mm, mode):
    gm, k = to_mm(g, width_mm)
    if mode == 'stamp': out = gm.buffer(SPREAD, join_style=1); rc = SPREAD + 0.10
    else: r = TOOL/2; out = gm.buffer(-r, join_style=1).buffer(r, join_style=1); rc = TOOL/2
    closed = gm.buffer(rc, join_style=1).buffer(-rc, join_style=1).difference(gm)
    flag = [p for p in getattr(closed, 'geoms', [closed]) if p.area > 0.0015*width_mm**2]
    lost = gm.difference(out).area/gm.area if mode != 'stamp' else 0.0
    return out, unary_union(flag) if flag else Polygon(), lost
def min_width(g, mode, widths=(14, 18, 22, 26, 30, 36, 44, 56, 70)):
    for w in widths:
        out, flag, lost = sim(g, w, mode)
        if flag.is_empty and lost < 0.01: return w
    return None
def raster_mask(g, W, H, bounds, scale_k):
    """g in y-up units -> L mask WxH (255 where ink)"""
    x0, y0, x1, y1 = bounds
    s = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x0} {-y1} {x1-x0} {y1-y0}" width="{W}" height="{H}"><rect x="{x0}" y="{-y1}" width="{x1-x0}" height="{y1-y0}" fill="#fff"/><g transform="scale(1,-1)"><path d="{poly_d(g)}" fill="#000" fill-rule="evenodd"/></g></svg>'
    render_png(s, '/tmp/_m.png', W, H); return 255 - np.array(Image.open('/tmp/_m.png').convert('L'))
def smooth_noise(W, H, sigma, seed):
    rng = np.random.default_rng(seed); n = rng.random((H, W)).astype(np.float32)
    im = Image.fromarray((n*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(sigma)); a = np.array(im).astype(np.float32)
    a = (a - a.mean())/(a.std() + 1e-6); return a
def stamp_img(lk, width_mm, W=1000, H=560, rot=-1.0, seed=3):
    geom = unary_union([lk['word'], lk['mark']]); out, flag, _ = sim(geom, width_mm, 'stamp')
    b = geom.bounds; k = width_mm/(b[2] - b[0])
    # spread geometry is in mm; bring back to font units
    outu = affinity.scale(out, 1/k, 1/k, origin=(0, 0)); outu = affinity.translate(outu, b[0], b[1])
    # canvas: lockup 82% of width
    gw = b[2] - b[0]; cw = gw/0.82; ch = cw*H/W; cx = (b[0] + b[2])/2; cy = (b[1] + b[3])/2
    bounds = (cx - cw/2, cy - ch/2, cx + cw/2, cy + ch/2)
    m = raster_mask(outu, W*2, H*2, bounds, 1).astype(np.float32)/255
    mi = Image.fromarray((m*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(2.2)); m = np.array(mi).astype(np.float32)/255
    n1 = smooth_noise(W*2, H*2, 1.6, seed); n2 = smooth_noise(W*2, H*2, 9, seed + 1)
    ink = np.clip((m - 0.5)*3.2 + 0.5 + 0.22*n1, 0, 1)                    # rough, uneven edge
    ink *= np.clip(0.9 + 0.10*n2 + 0.05*n1, 0.55, 1.0)                  # ink density
    inkI = Image.fromarray((ink*255).astype(np.uint8)).rotate(rot, resample=Image.BICUBIC, fillcolor=0).resize((W, H), Image.LANCZOS)
    paper = np.array(Image.new('RGB', (W, H), IVORY)).astype(np.float32); pn = smooth_noise(W, H, 0.8, seed + 2)*2.2 + smooth_noise(W, H, 14, seed + 3)*1.6
    paper = np.clip(paper + pn[..., None], 0, 255)
    a = np.array(inkI).astype(np.float32)[..., None]/255
    navy = np.array([int(NAVY[i:i+2], 16) for i in (1, 3, 5)], dtype=np.float32)
    res = paper*(1 - a) + (navy*0.95 + paper*0.05*0)*a
    return Image.fromarray(np.clip(res, 0, 255).astype(np.uint8)), flag
def engrave_img(lk, width_mm, W=1000, H=560, seed=5):
    geom = unary_union([lk['word'], lk['mark']]); out, flag, lost = sim(geom, width_mm, 'engrave')
    b = geom.bounds; k = width_mm/(b[2] - b[0]); outu = affinity.translate(affinity.scale(out, 1/k, 1/k, origin=(0, 0)), b[0], b[1])
    gw = b[2] - b[0]; cw = gw/0.8; ch = cw*H/W; cx = (b[0] + b[2])/2; cy = (b[1] + b[3])/2
    m = raster_mask(outu, W, H, (cx - cw/2, cy - ch/2, cx + cw/2, cy + ch/2), 1).astype(np.float32)/255
    mi = Image.fromarray((m*255).astype(np.uint8)); mb = np.array(mi.filter(ImageFilter.GaussianBlur(1.2))).astype(np.float32)/255
    sh = np.array(mi.filter(ImageFilter.GaussianBlur(3)).transform(mi.size, Image.AFFINE, (1, 0, -2, 0, 1, -3))).astype(np.float32)/255
    yy = np.arange(H, dtype=np.float32)[:, None]; xx = np.arange(W, dtype=np.float32)[None, :]
    grain = 0.5 + 0.5*np.sin(yy*0.34 + 0.9*smooth_noise(W, H, 70, seed) + 0.004*xx + 0.25*smooth_noise(W, H, 4, seed + 1))
    base = np.array([172, 112, 74], dtype=np.float32); dark = np.array([70, 40, 26], dtype=np.float32)
    wood = base[None, None, :]*(0.84 + 0.2*grain[..., None]) + 4*smooth_noise(W, H, 0.7, seed + 2)[..., None]
    cut = np.clip(mb, 0, 1)[..., None]
    res = wood*(1 - cut) + (dark*(0.75 + 0.25*grain[..., None]))*cut
    rim = np.clip(np.array(mi.filter(ImageFilter.GaussianBlur(1.0))).astype(np.float32)/255 - sh, -1, 1)[..., None]
    res = res + 38*np.clip(-rim, 0, 1)*(1 - cut)*0 + 30*np.clip(rim, 0, 1)*0
    res = res - 22*np.clip(sh - mb, 0, 1)[..., None]*cut*0
    # lit lower edge of the groove, shadowed upper edge
    edge = np.clip(mb - np.array(Image.fromarray((mb*255).astype(np.uint8)).transform((W, H), Image.AFFINE, (1, 0, 0, 0, 1, 2))).astype(np.float32)/255, -1, 1)[..., None]
    res = res + 60*np.clip(-edge, 0, 1) - 40*np.clip(edge, 0, 1)
    return Image.fromarray(np.clip(res, 0, 255).astype(np.uint8)), flag, lost
def stamp_sheet(mk, Wd, ok='<', tag=''):
    h = horizontal(mk, Wd, ok); s = stacked(mk, Wd, ok)
    sg = unary_union([h['word'], h['mark']]); eg = unary_union([s['word'], s['mark']])
    wst = 50; weng = 40
    a, fl = stamp_img(h, wst); b, fl2, lost = engrave_img(s, weng)
    mins = min_width(sg, 'stamp'), min_width(sg, 'engrave'), min_width(eg, 'stamp'), min_width(eg, 'engrave')
    out = Image.new('RGB', (2*500 + 30, 340 + 62), 'white'); d = ImageDraw.Draw(out)
    out.paste(a.resize((500, 280), Image.LANCZOS), (10, 36)); out.paste(b.resize((500, 280), Image.LANCZOS), (520, 36))
    d.text((10, 10), f'{NAMES[mk]}{tag} · rubber stamp, horizontal, {wst} mm wide', fill=GRAPHITE, font=F(14)); d.text((520, 10), f'{NAMES[mk]}{tag} · engraved / burned, stacked, {weng} mm wide', fill=GRAPHITE, font=F(14))
    def f(v): return 'n/a' if v is None else f'{v} mm'
    d.text((10, 324), f'Simulation (ink spread {SPREAD} mm, minimum cut {TOOL} mm), smallest passing width:', fill=GRAPHITE, font=F(12))
    d.text((10, 342), f'horizontal: stamp {f(mins[0])}, engrave {f(mins[1])} · stacked: stamp {f(mins[2])}, engrave {f(mins[3])}. The letters, not the mark, set these limits.', fill=GRAPHITE, font=F(12))
    d.text((10, 360), 'CB-2 facet seams need about 20 mm for the mark alone, so use CB-1 on stamps.' if mk == 'cb' else 'The mark has no voids, so it never fails on its own.', fill=GRAPHITE, font=F(12))
    return out, mins
if __name__ == '__main__':
    Wd = W9('grotesk', 'A')
    for mk in ('la', 'cb'):
        im, mins = stamp_sheet(mk, Wd); im.save(f'/tmp/st_{mk}.png'); print(mk, mins)
