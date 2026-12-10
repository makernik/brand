from rend import *
import json
def counts(sol, Y):
    c = {}
    for r in sol:
        n = Y[r][0]; c[n] = c.get(n, 0) + len(r)//len(Y[r][1])
    return c
SPECS = {
  'weave':  dict(p=(6, 0), sym=6, pieces={'M': MARK}, want={'M': 12}),
  'weave2': dict(p=(6, 6), sym=6, pieces={'M': MARK}, want={'M': 36}),
  'jaali':  dict(p=(2, 2), sym=1, pieces={'M': MARK, 'H': HEX}, want={'M': 3, 'H': 1}),
  'rings':  dict(p=(6, 0), sym=3, pieces={'M': MARK, 'H': HEX}, want={'M': 6, 'H': 6}),
  'star':   dict(p=(6, 0), sym=6, pieces={'M': MARK, 'R': RHO}, want={'M': 6, 'R': 18}),
  'hexring':dict(p=(6, 3), sym=3, pieces={'M': MARK, 'H': HEX}, want={'M': 18, 'H': 3}),
}
_cache = {}
def tiling(name, idx=0):
    if (name, idx) in _cache: return _cache[(name, idx)]
    s = SPECS[name]; T = Torus(*s['p'])
    sols, Y = tile_search(T, s['pieces'], sym=s['sym'], limit=400)
    good = [x for x in sols if counts(x, Y) == s['want']]
    sol = good[min(idx, len(good)-1)]
    _cache[(name, idx)] = (T, sol, Y, len(good)); return _cache[(name, idx)]
def verify(name, idx=0):
    T, sol, Y, ng = tiling(name, idx)
    cov = verify_cover(T, [list(r) for r in sol])
    win = box(-9, -7, 9, 7); it = expand(T, sol, Y, win)
    parts = [g.intersection(win) for g, *_ in it]
    U = unary_union(parts)
    cov.update(window_area=round(win.area, 6), union_area=round(U.area, 6), sum_area=round(sum(p.area for p in parts), 6),
               pieces_per_period=counts(sol, Y), torus=s_t(T), symmetry=f"p{SPECS[name]['sym']}" if SPECS[name]['sym'] > 1 else 'translations only', distinct_solutions_with_these_counts=ng)
    cov['ok'] = cov['gaps'] == 0 and cov['overlaps'] == 0 and abs(cov['union_area'] - cov['window_area']) < 1e-6 and abs(cov['sum_area'] - cov['window_area']) < 1e-6
    return cov
def s_t(T): return dict(A=T.A, B=T.B, cells=2*T.D, area_u2=round(2*T.D*math.sqrt(3)/4, 4))
