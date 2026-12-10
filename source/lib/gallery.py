import sys, math, json, pickle, os
import paths
from symtile import *
from tiles import render_png, poly_d, NAVY, IVORY, COPPER, GRAPHITE
from shapely.geometry import Polygon
from shapely.ops import unary_union
from shapely import affinity
from PIL import Image, ImageDraw
S3 = math.sqrt(3)/2
def P(x, y): return (x + 0.5*y, S3*y)
def cells_poly(cells): return unary_union([Polygon([P(*v) for v in tri_vs(c)]) for c in cells]).buffer(1e-9, join_style=2).buffer(-1e-9, join_style=2)
MARKS = {
 'bar': [(0,0,0),(0,0,1),(1,0,0),(1,0,1)],
 'longarm': [(0,0,1),(1,0,0),(1,0,1),(2,0,0),(2,0,1),(2,1,0)],
 'cube': [tuple(c) for c in json.load(open(os.path.join(paths.DATA, 'cube_cells.json')))],
 'stepped': [(0,0,0),(0,0,1),(1,0,0),(1,0,1),(1,1,0),(1,1,1),(2,1,0),(2,1,1),(3,1,0),(3,1,1)],
}
def orient_id(cells, base):
    # which of the 12 orientations: compare normalized forms
    n = IA.norm(cells)
    for k in range(6):
        if IA.norm(apply(base, rotk(k))) == n: return k
        if IA.norm(apply(apply(base, REF), rotk(k))) == n: return 6 + k
    return -1
def render(sol, lat, base, W=360, H=360, sc=22, mode='orient'):
    w1 = P(*lat.w1); w2 = P(*lat.w2)
    cols = ['#192A3A', '#9B6347', '#41464A', '#6b7f8f', '#c9a27e', '#2f4a63', '#192A3A', '#9B6347', '#41464A', '#6b7f8f', '#c9a27e', '#2f4a63']
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}"><rect width="{W}" height="{H}" fill="{IVORY}"/><g transform="translate({W/2},{H/2}) scale({sc},{-sc})">']
    polys = []
    for orbit in sol:
        for tag, pc in orbit: polys.append((tag, cells_poly(pc), orient_id(pc, base) if tag == 'mark' else -1))
    for i in range(-8, 9):
        for j in range(-8, 9):
            tx, ty = i*w1[0] + j*w2[0], i*w1[1] + j*w2[1]
            if abs(tx)*sc > W*0.75 or abs(ty)*sc > H*0.75: continue
            for tag, g, o in polys:
                fill = IVORY if tag != 'mark' else cols[o % 12]
                out.append(f'<path d="{poly_d(affinity.translate(g, tx, ty))}" fill="{fill}" stroke="{IVORY}" stroke-width="{1.2/sc}"/>')
    out.append('</g></svg>'); return ''.join(out)
if __name__ == '__main__':
    mk = sys.argv[1]; base = MARKS[mk]
    configs = []
    for kind in ('p2', 'p3', 'p6', 'p3m', 'p6m'):
        for ab in [(1,1),(2,0),(2,1),(3,0),(2,2),(3,1),(4,0),(3,2),(4,1),(3,3),(5,0),(4,2)]:
            for ex in ([], [('hex', HEX, False)], [('tri', TRI, False)]):
                lat = hexlat(*ab)
                if abs(lat.det) > 30: continue
                sols = solve(base, lat, group_of(kind), maxsol=3, extra=ex, timeout_nodes=20000)
                for n, s in enumerate(sols):
                    if ex and not any(t != 'mark' for o in s for t, _ in o): continue
                    if ex and sum(1 for o in s for t, _ in o if t != 'mark') > 6: continue
                    configs.append((kind, ab, [e[0] for e in ex], n, s, lat))
    print(mk, len(configs))
    pickle.dump([(c[0], c[1], c[2], c[3], c[4], c[5].w1, c[5].w2) for c in configs], open(f'gal_{mk}.pkl', 'wb'))
    cell = 240; cols = 8; rowsN = (len(configs) + cols - 1)//cols
    im = Image.new('RGB', (cols*cell, rowsN*(cell + 18)), 'white'); d = ImageDraw.Draw(im)
    for k, (kind, ab, ex, n, s, lat) in enumerate(configs):
        render_png(render(s, lat, base, W=cell, H=cell, sc=14), f'/tmp/g_{mk}.png', w=cell, h=cell)
        x, y = (k % cols)*cell, (k//cols)*(cell + 18)
        im.paste(Image.open(f'/tmp/g_{mk}.png').convert('RGB'), (x, y + 18)); d.text((x + 3, y + 3), f'{k} {kind} {ab} {"+".join(ex)} #{n}', fill='black')
    im.save(f'gal_{mk}.png'); print(im.size)
