import os, sys
import paths
import build_r5screens as BS
from r5screens import carve, layout
from b_stamp import *
def hero(mk, Wd, polarity='ivory', W=1200, H=700, lock_w=640, orient_key='<'):
    lk = horizontal(mk, Wd, orient_key); b = lk['bounds']; k = lock_w/(b[2] - b[0]); u = lk['u']
    tx = W/2 - k*(b[0] + b[2])/2; ty = H/2 + k*(b[1] + b[3])/2
    P = lambda x, y: (tx + k*x, ty - k*y)
    mc = lk['mark'].centroid; mx, my = P(mc.x, mc.y); upx = u*k
    (pcs, _), master, hub = BS.scene(mk); tgt = Polygon(BS.CB_PTS if mk == 'cb' else BS.LA_PTS) if False else Polygon(r5geo.CB_PTS if mk == 'cb' else r5geo.LA_PTS); c = tgt.centroid
    rot = (-60 + (180 if orient_key == '>' else 0)) if mk == 'la' else 0                       # y-down coordinates: the mark's 60 degree stance
    if polarity == 'ivory': bgc, fa, ink, plate = (IVORY, '#D9D1C3', NAVY, IVORY) if mk == 'cb' else ('#D6CFC1', '#E4DED3', NAVY, IVORY)
    else: bgc, fa, ink, plate = (('#1F3245', '#16232F', IVORY, NAVY) if mk == 'cb' else ('#142030', '#1E3043', IVORY, NAVY))
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}"><rect width="{W}" height="{H}" fill="{bgc}"/>']
    for g, pc in pcs:
        sh = carve(g, 0.12 if mk == 'cb' else 0.06, trim=0.04, rnd=0.03 if mk == 'la' else 0.035)
        if rot: sh = affinity.rotate(sh, rot, origin=(c.x, c.y))
        sh = affinity.translate(affinity.scale(affinity.translate(sh, -c.x, -c.y), upx, upx, origin=(0, 0)), mx, my)
        if sh.bounds[2] < -50 or sh.bounds[0] > W + 50 or sh.bounds[3] < -50 or sh.bounds[1] > H + 50: continue
        o.append(f'<path d="{poly_d(sh)}" fill="{fa}" fill-rule="evenodd"/>' if mk == 'cb' else f'<path d="{poly_d(sh)}" fill="{fa}"/>')
    # quiet plate = the clear space made visible
    cz = lk['clear']; x0, y0 = P(b[0] - cz, b[3] + cz); x1, y1 = P(b[2] + cz, b[1] - cz)
    o.append(f'<rect x="{x0:.1f}" y="{y0:.1f}" width="{x1-x0:.1f}" height="{y1-y0:.1f}" fill="{plate}"/>')
    o.append(f'<g transform="translate({tx:.3f},{ty:.3f}) scale({k:.6f},{-k:.6f})"><path d="{poly_d(lk["word"])}" fill="{ink}" fill-rule="evenodd"/><path d="{poly_d(lk["mark"])}" fill="{ink}" fill-rule="evenodd"/></g></svg>')
    render_png(''.join(o), '/tmp/_hero.png', W, H); return Image.open('/tmp/_hero.png').convert('RGB')
if __name__ == '__main__':
    Wd = W9('grotesk', 'A')
    for mk in ('la', 'cb'):
        a = hero(mk, Wd, 'ivory'); b = hero(mk, Wd, 'navy'); stack_v([a, b], 10, 'white').save(f'/tmp/hero_{mk}.png')
