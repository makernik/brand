import os
from common import *
def VF(path, size, **ax):
    f = ImageFont.truetype(path, size)
    try:
        axes = f.get_variation_axes(); vals = []
        for a in axes:
            nm = a['name'] if isinstance(a['name'], str) else a['name'].decode()
            key = {'Weight': 'wght', 'Width': 'wdth', 'Optical size': 'opsz', 'Optical Size': 'opsz'}.get(nm, nm)
            vals.append(ax.get(key, a['default']))
        f.set_variation_by_axes(vals)
    except Exception: pass
    return f
SG = lambda n, w=500: VF(paths.SPACE_GROTESK, n, wght=w)
PLEX = lambda n, w=400: VF(os.path.join(paths.PLEX, 'IBMPlexSans-VariableFont_wdth,wght.ttf'), n, wght=w, wdth=100)
PLEXC = lambda n, w='Medium': ImageFont.truetype(os.path.join(paths.PLEX, f'IBMPlexSansCondensed-{w}.ttf'), n)
PMONO = lambda n, w='Regular': ImageFont.truetype(os.path.join(paths.PLEX, f'IBMPlexMono-{w}.ttf'), n)
SMONO = lambda n: ImageFont.truetype(paths.SPACE_MONO, n)   # guideline figure labels
def wrap(d, text, font, x, y, maxw, lh, fill):
    words = text.split(); line = ''
    for wd in words:
        t = (line + ' ' + wd).strip()
        if d.textlength(t, font=font) > maxw and line:
            d.text((x, y), line, font=font, fill=fill); y += lh; line = wd
        else: line = t
    if line: d.text((x, y), line, font=font, fill=fill); y += lh
    return y
BODY = 'Cut from 3 mm birch ply on a 60 degree lattice, the shade folds flat for shipping and locks without glue. Every joint is a rhombus, so the parts nest on one sheet with almost no offcut.'
def column(title, head, body, ui, mono, narrow, W=420, H=560, note=''):
    im = Image.new('RGB', (W, H), IVORY); d = ImageDraw.Draw(im); x = 22
    d.text((x, 18), title, font=SMONO(12), fill=GRAPHITE)
    d.text((x, 48), 'Workbench lamp,', font=head(40), fill=NAVY); d.text((x, 94), 'revision 03', font=head(40), fill=NAVY)
    d.text((x, 150), 'A folding shade for the shop', font=head(22), fill=NAVY)
    y = wrap(d, BODY, body(16), x, 188, W - 44, 26, NAVY)
    y = wrap(d, 'Small text for captions, credits and the fine print that sits under a photo.', body(14), x, y + 10, W - 44, 21, GRAPHITE)
    # UI: button, link, field
    y += 18
    bt = 'View the build'; bw = d.textlength(bt, font=ui(15)) + 32
    d.rectangle((x, y, x + bw, y + 40), fill=NAVY); d.text((x + 16, y + 10), bt, font=ui(15), fill=IVORY)
    d.text((x + bw + 20, y + 10), 'Download plans', font=ui(15), fill='#885236'); lw = d.textlength('Download plans', font=ui(15))
    d.line((x + bw + 20, y + 32, x + bw + 20 + lw, y + 32), fill=COPPER, width=1)
    y += 62
    d.text((x, y), 'material  birch ply 3 mm   parts 24   time 2 h', font=mono(13), fill=GRAPHITE); y += 26
    d.text((x, y), 'stroke 0.866u  60°  ø 12 mm  ±0.1', font=narrow(15), fill=GRAPHITE); y += 30
    d.text((x, y), 'Rn mn rn nk  Il1 0O', font=body(22), fill=NAVY); y += 34
    if note: wrap(d, note, SMONO(11), x, H - 52, W - 44, 15, GRAPHITE)
    return im
def sheet():
    """The locked type system: one specimen column plus the desktop type scale."""
    import s_ui
    a = column('THE TYPE SYSTEM · LOCKED IN v1.1', SG, lambda n: PLEX(n, 400), lambda n: PLEX(n, 500), PMONO, PLEXC,
               note='Space Grotesk 500 headings / IBM Plex Sans 400, 500 body and UI / Plex Mono 400 labels / Plex Sans Condensed 500 annotations. All OFL.')
    b = s_ui.type_scale(640)
    H = max(a.height, b.height)
    def pad(im):
        o = Image.new('RGB', (im.width, H), IVORY); o.paste(im, (0, 0)); return o
    return hstack([pad(a), pad(b)], 20, 'white', pad=0)
if __name__ == '__main__': sheet().save('/tmp/s1_type.png')
