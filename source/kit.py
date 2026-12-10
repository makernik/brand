"""Round 9 drawing kit: panels, labels, pixel-snapped small icons, diagrams. y-up geometry in, PNG out."""
from lock import *
import numpy as np
SM = paths.SPACE_MONO
def F(n): return ImageFont.truetype(SM, n)
STONE = '#DDD6C9'
CB2 = affinity.scale(r5geo.cube_facets(), 1, -1, origin=(0, 0))
def optical_centre(g, lift=0.0):
    b = g.bounds; c = g.centroid; return (0.5*(c.x + (b[0] + b[2])/2), 0.5*(c.y + (b[1] + b[3])/2))
def svg_frame(bounds, pad, size_w):
    x0, y0, x1, y1 = bounds; x0 -= pad; y0 -= pad; x1 += pad; y1 += pad; w = x1 - x0; h = y1 - y0
    return (x0, y0, x1, y1, size_w/w, int(round(size_w*h/w)))
def panel(items, bounds, pad, size_w, bg, extra_svg='', path=None):
    """items [(geom, fill, opacity)] y-up; returns PIL image and px mapper"""
    x0, y0, x1, y1, k, H = svg_frame(bounds, pad, size_w)
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x0:.3f} {-y1:.3f} {x1-x0:.3f} {y1-y0:.3f}" width="{size_w}" height="{H}"><rect x="{x0}" y="{-y1}" width="{x1-x0}" height="{y1-y0}" fill="{bg}"/><g transform="scale(1,-1)">']
    for it in items:
        g, fill = it[0], it[1]; op = it[2] if len(it) > 2 else 1
        if g is not None and not g.is_empty: o.append(f'<path d="{poly_d(g)}" fill="{fill}" fill-opacity="{op}" fill-rule="evenodd"/>')
    o.append(extra_svg + '</g></svg>')
    p = path or '/tmp/_panel.png'; render_png(''.join(o), p, size_w, H)
    im = Image.open(p).convert('RGB'); return im, (lambda x, y: ((x - x0)*k, (y1 - y)*k)), k
def lockup_panel(lk, size_w, reverse=False, copper=False, pad=None, bg=None, mark_geom_=None, word_fill=None, mark_fill=None):
    fg = IVORY if reverse else NAVY
    bgc = bg or (NAVY if reverse else IVORY)
    mfill = mark_fill or (COPPER if copper else fg)
    if copper and reverse: mfill = '#C58A66'     # copper lifted for navy (accent only)
    return panel([(lk['word'], word_fill or fg), (mark_geom_ or lk['mark'], mfill)], lk['bounds'], lk['clear'] if pad is None else pad, size_w, bgc)
def label(im, text, xy=(10, 6), size=13, fill=GRAPHITE):
    ImageDraw.Draw(im).text(xy, text, fill=fill, font=F(size)); return im
def stack_v(ims, gap=10, bg='white', pad=0, width=None):
    W = width or max(i.width for i in ims); H = sum(i.height for i in ims) + gap*(len(ims) - 1) + 2*pad
    out = Image.new('RGB', (W + 2*pad, H), bg); y = pad
    for i in ims: out.paste(i, (pad + (W - i.width)//2 if width else pad, y)); y += i.height + gap
    return out
def stack_h(ims, gap=10, bg='white', pad=0, valign='top'):
    H = max(i.height for i in ims); W = sum(i.width for i in ims) + gap*(len(ims) - 1) + 2*pad
    out = Image.new('RGB', (W, H + 2*pad), bg); x = pad
    for i in ims: out.paste(i, (x, pad + ((H - i.height)//2 if valign == 'mid' else 0))); x += i.width + gap
    return out
# ---------- pixel-snapped small icon ----------
def snapped_icon(g, N, fg=NAVY, bg=IVORY, fill=0.74, shape='sq'):
    """mark snapped to the pixel grid: top, bottom, left and right edges on whole pixels (small non-uniform scale <= 6%)."""
    b = g.bounds; w, h = b[2] - b[0], b[3] - b[1]; side = max(w, h)
    S = N*fill/side; pw, ph = max(2, round(w*S)), max(2, round(h*S))
    # whole-pixel box, centred (shifted up 1 px for optical centre when room)
    x0 = (N - pw)//2; y0 = (N - ph)//2
    sx, sy = pw/w, ph/h
    # svg y-down: top edge of the mark at y0
    tx = x0 - b[0]*sx; ty = y0 + b[3]*sy
    sv = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {N} {N}" width="{N}" height="{N}"><rect width="{N}" height="{N}" fill="{bg}"/><g transform="translate({tx:.4f},{ty:.4f}) scale({sx:.5f},{-sy:.5f})"><path d="{poly_d(g)}" fill="{fg}" fill-rule="evenodd"/></g></svg>'
    render_png(sv, '/tmp/_ic.png', N, N); return Image.open('/tmp/_ic.png').convert('RGB'), (pw, ph, sx/sy)
def app_icon(g, S, fg=IVORY, bg=NAVY, scale=0.56, shape='sq', ring=False):
    """large icon: mark centred on its optical centre inside a rounded square / circle"""
    b = g.bounds; side = max(b[2] - b[0], b[3] - b[1])/scale; cx, cy = optical_centre(g); cy += 0.0
    shp = f'<rect width="{side}" height="{side}" rx="{side*0.225}" fill="{bg}"/>' if shape == 'sq' else f'<circle cx="{side/2}" cy="{side/2}" r="{side/2}" fill="{bg}"/>'
    s = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {side} {side}" width="{S}" height="{S}">{shp}<g transform="translate({side/2 - cx},{side/2 + cy}) scale(1,-1)"><path d="{poly_d(g)}" fill="{fg}" fill-rule="evenodd"/></g></svg>'
    render_png(s, '/tmp/_ai.png', S, S); x = Image.open('/tmp/_ai.png').convert('RGBA'); bgim = Image.new('RGBA', x.size, 'white'); bgim.alpha_composite(x); return bgim.convert('RGB')
