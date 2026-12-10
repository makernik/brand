import re, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import paths
R = os.path.join(paths.LOGO, 'svg')   # locked v1.0 logo masters, read only
def _load(form):
    s = open(f'{R}/{form}-navy.svg').read()
    vb = [float(v) for v in re.search(r'viewBox="([^"]+)"', s).group(1).split()]
    paths = {m.group(1): m.group(2) for m in re.finditer(r'<path id="(\w+)"[^>]*?d="([^"]+)"', s)}
    if not paths: paths = {'mark': ' '.join(re.findall(r' d="([^"]+)"', s))}
    return vb, paths
CACHE = {}
def logo(form, x, y, w=None, h=None, mark='#192A3A', word='#192A3A', clear=True):
    """nested svg. form: horizontal, stacked, mark. If clear=False the 1u clear space is cropped (ink box)."""
    if form not in CACHE: CACHE[form] = _load(form)
    vb, paths = CACHE[form]
    if not clear: vb = [vb[0] + 100, vb[1] + 100, vb[2] - 200, vb[3] - 200]
    if w is not None: h = w*vb[3]/vb[2]
    else: w = h*vb[2]/vb[3]
    inner = ''.join(f'<path d="{d}" fill="{mark if k == "mark" else word}" fill-rule="evenodd"/>' for k, d in paths.items())
    return f'<svg x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" viewBox="{vb[0]} {vb[1]} {vb[2]} {vb[3]}">{inner}</svg>', w, h
