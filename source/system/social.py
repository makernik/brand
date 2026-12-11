"""Social profile templates, v1.2: six SVG sources plus PNG examples in templates/social/.

Personal (option A, endorsed): linkedin-personal, youtube, facebook-personal. Nik's positioning line leads; a small
MakerNik lockup sits lower-right as the endorsement; a subtle jaali texture sits on the right.
Brand (full brand): linkedin-company, x-header, github-social-preview.

SVG sources keep live <text> with font-family names (Space Grotesk 500, IBM Plex Sans 400, IBM Plex Mono 500).
The PNG examples are rendered from the same layout with every glyph outlined, so no font has to be installed.
Layout gaps come only from the spacing scale, with at most two values per composition (g and 2g).
Every template declares its clear zones and safe areas; build() asserts that no content touches them."""
import os
from common import *
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.boundsPen import BoundsPen
from logo import logo
from s_app import jaali_svg

SCALE = (4, 8, 16, 24, 32, 48, 64)
BAND, BAND_STRONG, HAIRLINE = '#DFD9CE', '#D4CDC0', '#D0CEC7'
COPPER_TEXT = '#885236'

class Font:
    def __init__(s, path, axes, family, weight):
        f = TTFont(path)
        if 'fvar' in f: f = instancer.instantiateVariableFont(f, axes)
        s.f, s.gs, s.cmap, s.hm, s.upm = f, f.getGlyphSet(), f.getBestCmap(), f['hmtx'], f['head'].unitsPerEm
        s.family, s.weight = family, weight
        s.asc = s._top('d'); s.desc = -s._bot('p')   # ink ascender and descender, em fractions
    def _b(s, ch):
        bp = BoundsPen(s.gs); s.gs[s.cmap[ord(ch)]].draw(bp); return bp.bounds
    def _top(s, ch): return s._b(ch)[3]/s.upm
    def _bot(s, ch): return s._b(ch)[1]/s.upm
    def width(s, text, size): return sum(s.hm[s.cmap[ord(c)]][0] for c in text)*size/s.upm
    def outline(s, text, size):
        sc = size/s.upm; x = 0; ds = []
        for ch in text:
            g = s.cmap[ord(ch)]; pen = SVGPathPen(s.gs); s.gs[g].draw(pen); d = pen.getCommands()
            if d: ds.append(f'<path transform="translate({x*sc:.3f},0) scale({sc:.6f},{-sc:.6f})" d="{d}"/>')
            x += s.hm[g][0]
        return ''.join(ds)

_F = {}
def font(k):
    if k not in _F:
        _F[k] = {'sg': lambda: Font(paths.SPACE_GROTESK, {'wght': 500}, 'Space Grotesk', 500),
                 'plex': lambda: Font(os.path.join(paths.PLEX, 'IBMPlexSans-VariableFont_wdth,wght.ttf'), {'wght': 400, 'wdth': 100}, 'IBM Plex Sans', 400),
                 'mono': lambda: Font(os.path.join(paths.PLEX, 'IBMPlexMono-Medium.ttf'), {}, 'IBM Plex Mono', 500)}[k]()
    return _F[k]

def r2(v): return f'{v:.2f}'.rstrip('0').rstrip('.')

class Doc:
    def __init__(s, name, W, H, label, kind):
        s.name, s.W, s.H, s.label, s.kind = name, W, H, label, kind
        s.defs, s.body_live, s.body_out = [], [], []
        s.content, s.zones, s.safe, s.gaps, s.pairs = [], [], None, set(), []
    def both(s, x): s.body_live.append(x); s.body_out.append(x)
    def rect(s, x, y, w, h, fill, rx=0, extra=''):
        s.both(f'<rect x="{r2(x)}" y="{r2(y)}" width="{r2(w)}" height="{r2(h)}"' + (f' rx="{rx}"' if rx else '') + f' fill="{fill}"{extra}/>')
    def gap(s, v):
        assert v in SCALE, f'{s.name}: gap {v} is not on the spacing scale'
        s.gaps.add(v); return v
    def text(s, id_, lines, x, top, fk, size, lh, fill, bg, tag=None):
        """Lines of text; x = left edge of ink, top = top of the first line's ascender ink. Returns ink box."""
        F_ = font(fk); base = top + F_.asc*size; wmax = 0
        lv, lo = [], []
        for i, t in enumerate(lines):
            y = base + i*lh; wmax = max(wmax, F_.width(t, size))
            lv.append(f'<text x="{r2(x)}" y="{r2(y)}">{t}</text>')
            lo.append(f'<g transform="translate({r2(x)},{r2(y)})">{F_.outline(t, size)}</g>')
        attrs = f'id="{id_}" font-family="\'{F_.family}\', sans-serif" font-weight="{F_.weight}" font-size="{size}" fill="{fill}"'
        s.body_live.append(f'<g {attrs}>' + ''.join(lv) + '</g>')
        s.body_out.append(f'<g id="{id_}" fill="{fill}">' + ''.join(lo) + '</g>')
        box = (x, top, x + wmax, base + (len(lines) - 1)*lh + F_.desc*size)
        s.content.append((id_, box)); s.pairs.append((id_, fill, bg)); return box
    def placeholder(s, box, lsize, label_at):
        """Marks a text block as placeholder copy: a 'PLACEHOLDER' label in IBM Plex Mono, graphite. Guide-only, removed
        when the real line is set. The text block itself does not move."""
        m = font('mono'); lx, ly = label_at
        s.body_live.append(f'<g id="placeholder-label" font-family="\'IBM Plex Mono\', monospace" font-weight="500" font-size="{lsize}" fill="{GRAPHITE}"><text x="{r2(lx)}" y="{r2(ly + m.asc*lsize)}">PLACEHOLDER</text></g>')
        s.body_out.append(f'<g id="placeholder-label" fill="{GRAPHITE}" transform="translate({r2(lx)},{r2(ly + m.asc*lsize)})">{m.outline("PLACEHOLDER", lsize)}</g>')
        s.pairs.append(('placeholder-label', GRAPHITE, IVORY))
        s.content.append(('placeholder-label', (lx, ly, lx + m.width('PLACEHOLDER', lsize), ly + (m.asc + m.desc)*lsize)))
    def lockup(s, id_, x, y, w):
        el, w, h = logo('horizontal', x, y, w=w, clear=False)
        s.both(f'<g id="{id_}">{el}</g>'); s.pairs.append((id_, NAVY, IVORY))
        return (x, y, x + w, y + h)
    def pattern(s, id_, x, y, w, h, fill, ground, sc, cx=0.6, cy=0.3):
        """Jaali (the seal tiling, as in the Open Graph template): marks in `fill` carved on `ground`."""
        pat = jaali_svg(w, h, sc, fill, ground, cx=cx, cy=cy)
        s.both(f'<svg id="{id_}" x="{r2(x)}" y="{r2(y)}" width="{r2(w)}" height="{r2(h)}">' + pat[pat.index('>') + 1:])
    def svg(s, mode='live', overlay=''):
        body = s.body_live if mode == 'live' else s.body_out
        return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{s.W}" height="{s.H}" viewBox="0 0 {s.W} {s.H}" role="img" aria-label="{s.label}">'
                f'<title>{s.label}</title><defs>{"".join(s.defs)}</defs><rect width="{s.W}" height="{s.H}" fill="{IVORY}"/>'
                + ''.join(body) + overlay + '</svg>\n')
    def check(s):
        # 1. gaps: at most two distinct values and they must be g and 2g
        gs = sorted(s.gaps); assert len(gs) <= 2 and (len(gs) < 2 or gs[1] == 2*gs[0]), f'{s.name}: gaps {gs} are not equal or double'
        # 2. clear zones and safe area
        for id_, (a, b, c, d) in s.content:
            for zn, (x0, y0, x1, y1, margin) in s.zones:
                assert c <= x0 - margin or a >= x1 + margin or d <= y0 - margin or b >= y1 + margin, f'{s.name}: {id_} {tuple(round(v) for v in (a, b, c, d))} violates {zn}'
            if s.safe:
                x0, y0, x1, y1 = s.safe
                assert a >= x0 - .01 and b >= y0 - .01 and c <= x1 + .01 and d <= y1 + .01, f'{s.name}: {id_} {tuple(round(v) for v in (a, b, c, d))} outside the safe area {s.safe}'
        # 3. contrast
        for id_, fg, bg in s.pairs:
            assert cr(fg, bg) >= 4.5, f'{s.name}: {id_} contrast {cr(fg, bg):.2f}'
        # 4. content must not sit on a pattern: checked by construction in each layout (see pattern_left)
        return sorted(s.gaps)

LINES = ('Your positioning line,', 'one or two lines')   # placeholder for Nik's own positioning line (option A), still to be decided
BRAND_LINE = 'Apps and builds from the workshop.'   # provisional MakerNik tagline, live on the site

def plate(d, id_, lb, pad, rx=2):
    x0, y0, x1, y1 = lb; d.rect(x0 - pad, y0 - pad, x1 - x0 + 2*pad, y1 - y0 + 2*pad, IVORY, rx=rx)
    d.content.append((id_ + '-plate', (x0 - pad, y0 - pad, x1 + pad, y1 + pad)))
    return (x0 - pad, y0 - pad, x1 + pad, y1 + pad)

def personal(name, W, H, label, g, text_x, text_top, size, lh, lockup_w, plate_right, plate_bottom, pat_x, sc, zones, safe, pad=None):
    """Option A, endorsed. pad: plate padding (default g)."""
    d = Doc(name, W, H, label, 'personal'); d.zones = zones; d.safe = safe
    pad = pad or d.gap(g)
    # lockup box, bottom-right; plate padding g
    lw = lockup_w; lh_ = lw*(466.47 - 200)/(2006.61 - 200)
    lx, ly = plate_right - pad - lw, plate_bottom - pad - lh_
    d.pattern('texture', pat_x, 0, W - pat_x, H, BAND_STRONG, IVORY, sc)
    pb = plate(d, 'endorsement', (lx, ly, lx + lw, ly + lh_), pad); d.content.pop()   # plate itself is not a content box; the lockup is
    lb = d.lockup('endorsement', lx, ly, lw); d.content.append(('lockup', lb))
    tb = d.text('positioning', LINES, text_x, text_top, 'sg', size, lh, GRAPHITE, IVORY)
    d.ph_size, d.ph_top = size, text_top
    assert tb[2] <= pat_x - 32, f'{name}: positioning line reaches the pattern ({tb[2]:.0f} > {pat_x - 32})'
    d.ph = dict(pad=pad)
    d.layout = dict(text=tb, lockup=lb, plate=pb, pattern_x=pat_x)
    return d

def mark_placeholder(d, gap, lsize, where):
    tb = d.layout['text']; m = font('mono'); d.gap(gap)
    if where == 'right2':  # label to the right of the second (shorter) line, centred on it
        w2 = font('sg').width(LINES[1], d.ph_size); lh2 = (tb[3] - tb[1])/2
        d.placeholder(tb, lsize, (tb[0] + w2 + gap, tb[3] - lh2/2 - (m.asc + m.desc)*lsize/2)); return
    if where == 'right':   # label to the right of the block, centred on it
        d.placeholder(tb, lsize, (tb[2] + gap, (tb[1] + tb[3])/2 - (m.asc + m.desc)*lsize/2))
    else:                  # label under the block, left aligned with the text
        d.placeholder(tb, lsize, (tb[0], tb[3] + gap))
Doc.mark_placeholder = mark_placeholder

def linkedin_personal():
    W, H = 1584, 396
    # clear zones: headshot (brief) 0-440 x 200-396; phone-app photo ~274-552 x 200-386; top 48px strip (status bar / Dynamic Island)
    zones = [('headshot', (0, 200, 440, 396, 32)), ('phone photo', (274, 200, 552, 396, 24)), ('top strip', (0, 0, W, 48, 0))]
    d = personal('linkedin-personal-1584x396', W, H, 'MakerNik LinkedIn personal banner template, 1584 x 396: positioning line left, small lockup lower right',
                    24, 232, 48, 60, 64, 272, 1352, 396 - 48, 1040, 30, zones, (232, 0, 1352, 396 - 24))
    d.gap(48); d.mark_placeholder(24, 20, 'right')
    return d   # 48: text top and plate bottom margin

def youtube():
    W, H = 2560, 1440
    safe = (507, 509, 2053, 931)       # centred 1546 x 423, rounded inward
    zones = []
    d = personal('youtube-2560x1440', W, H, 'MakerNik YouTube channel banner template, 2560 x 1440: positioning line left, small lockup lower right, inside the 1546 x 423 safe area',
                    32, 507 + 64, 509 + 64, 96, 104, 352, 2053 - 32, 931 - 32, 1600, 40, zones, safe)
    d.gap(64); d.mark_placeholder(32, 28, 'below')
    return d   # 64: text and lockup inset from the safe area; 32: plate padding

def facebook():
    W, H = 851, 315
    zones = [('profile photo', (0, 160, 220, 315, 16))]
    safe = (145, 0, 705, 315)          # inside the brief's central 640 and the stricter mobile crop (~560)
    d = personal('facebook-personal-851x315', W, H, 'MakerNik Facebook personal cover template, 851 x 315: positioning line left, small lockup lower right',
                    16, 145, 32, 44, 52, 192, 705 + 16, 315 - 16, 641, 20, zones, safe)
    d.gap(32); d.mark_placeholder(16, 16, 'right2')
    return d   # 32: text top, lockup bottom margin; 16: plate padding

# ---- brand templates -----------------------------------------------------------------------
def brand(name, W, H, label, g, build):
    d = Doc(name, W, H, label, 'brand'); d.gap(g); build(d); return d

def navy_panel(d, id_, x, w, sc):
    d.pattern(id_, x, 0, w, d.H, IVORY, NAVY, sc)

def linkedin_company_layout(W, H, name, label, lock_x, lock_y, lock_w, g, g2, tsize, px, sc, zone):
    """Full brand: horizontal lockup, tagline in IBM Plex Sans (graphite) under it, navy jaali band on the right."""
    d = Doc(name, W, H, label, 'brand'); d.zones = [('page avatar', zone)]
    d.gap(g); d.gap(g2)
    lb = d.lockup('lockup', lock_x, lock_y, lock_w); d.content.append(('lockup', lb))
    tb = d.text('line', (BRAND_LINE,), lock_x, lb[3] + g2, 'plex', tsize, tsize*1.2, GRAPHITE, IVORY)
    assert max(lb[2], tb[2]) <= px - g2, (lb, tb)
    navy_panel(d, 'band', px, W - px, sc)
    d.layout = dict(lockup=lb, text=tb); return d

def linkedin_company():
    # Primary: LinkedIn's current Page cover upload spec, 1512 x 256. Laid out for this canvas (not scaled from 1128 x 191).
    # Avatar tile on the 1512 canvas: about x 30-227, y 128-256 (third-party measurement); keep 0-240 x 120-256 clear.
    return linkedin_company_layout(1512, 256, 'linkedin-company-1512x256', 'MakerNik LinkedIn company page cover template, 1512 x 256: full horizontal lockup, tagline, pattern band',
                                   240 + 48, 48, 560, 24, 48, 32, 1040, 32, (0, 120, 240, 256, 32))

def linkedin_company_preview():
    # Desktop preview check only: 1128 x 191 is the desktop render size, not the upload size.
    return linkedin_company_layout(1128, 191, 'linkedin-company-1128x191', 'MakerNik LinkedIn company page cover, desktop preview check, 1128 x 191: full horizontal lockup, tagline, pattern band',
                                   176 + 32, 32, 448, 16, 32, 22, 776, 24, (0, 80, 176, 191, 32))

def x_header():
    W, H = 1500, 500
    d = Doc('x-header-1500x500', W, H, 'MakerNik X header template, 1500 x 500: full horizontal lockup, line, pattern band', 'brand')
    d.zones = [('avatar', (0, 300, 400, 500, 32))]
    d.safe = (232, 70, 1300, 430)      # central 360px band (X crops up to 60px top and bottom), mobile side crop ~200px
    g = d.gap(32); g2 = d.gap(64)
    lb = d.lockup('lockup', 232, 70, 400); d.content.append(('lockup', lb))
    tb = d.text('line', ('Apps and builds', 'from the workshop.'), 232, lb[3] + g, 'sg', 48, 56, NAVY, IVORY)
    px = 1124
    assert tb[2] <= px - g2, tb
    navy_panel(d, 'band', px, W - px, 32)
    d.layout = dict(lockup=lb, text=tb); return d

def github():
    W, H = 1280, 640
    d = Doc('github-social-preview-1280x640', W, H, 'MakerNik GitHub social preview template, 1280 x 640: lockup, repo name, description, pattern band', 'brand')
    d.safe = (48, 48, W - 48, H - 48)
    g = d.gap(24); g2 = d.gap(48)
    lb = d.lockup('lockup', 48, 48, 360); d.content.append(('lockup', lb))
    desc = ('A short description of the project,', 'what it does and who it is for.')
    sz, lh = 28, 40
    dh = (len(desc) - 1)*lh + (font('plex').asc + font('plex').desc)*sz
    dtop = H - 48 - dh
    nsz = 64; nh = (font('sg').asc + font('sg').desc)*nsz
    ntop = dtop - g - nh
    nb = d.text('repo-name', ('makernik/project-name',), 48, ntop, 'sg', nsz, 72, NAVY, IVORY)
    db = d.text('description', desc, 48, dtop, 'plex', sz, lh, GRAPHITE, IVORY)
    px = 960
    assert max(nb[2], db[2]) <= px - g2, (nb, db)
    navy_panel(d, 'band', px, W - px, 32)
    d.layout = dict(lockup=lb, name=nb, desc=db); return d

TEMPLATES = [linkedin_personal, linkedin_company, linkedin_company_preview, x_header, youtube, facebook, github]

def youtube_guide_overlay():
    W, H = 2560, 1440; m = font('mono'); o = []
    def box(x0, y0, x1, y1, label, dash, ly):
        o.append(f'<rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}" fill="none" stroke="{COPPER_TEXT}" stroke-width="4"' + (' stroke-dasharray="24 16"' if dash else '') + '/>')
        o.append(f'<g transform="translate({x0 + 16},{ly})" fill="{COPPER_TEXT}">{m.outline(label, 28)}</g>')
    box(0, 508.5, 2560, 931.5, 'DESKTOP 2560 x 423', True, 931.5 + 40)
    box(352.5, 508.5, 2207.5, 931.5, 'TABLET 1855 x 423', True, 931.5 + 80)
    box(507, 508.5, 2053, 931.5, 'SAFE AREA, ALL DEVICES 1546 x 423: KEY CONTENT GOES HERE', False, 508.5 - 16)
    return ''.join(o)

SHEET = [('LinkedIn personal 1584 x 396', 'linkedin-personal-1584x396', 'PERSONAL, endorsed'), ('LinkedIn company page 1512 x 256', 'linkedin-company-1512x256', 'BRAND, full'),
         ('LinkedIn company 1128 x 191, desktop preview check', 'linkedin-company-1128x191', 'BRAND, full'), ('X header 1500 x 500', 'x-header-1500x500', 'BRAND, full'),
         ('YouTube 2560 x 1440', 'youtube-2560x1440', 'PERSONAL, endorsed'), ('Facebook personal 851 x 315', 'facebook-personal-851x315', 'PERSONAL, endorsed'),
         ('GitHub social preview 1280 x 640', 'github-social-preview-1280x640', 'BRAND, full')]
def contact_sheet(sdir):
    cw, pad, gx, lab = 960, 48, 48, 48; paper = '#F3F0EA'
    cells = []
    for title, stem, grp in SHEET:
        im = Image.open(os.path.join(sdir, stem + '.png')).convert('RGB'); im = im.resize((cw, round(im.height*cw/im.width)), Image.LANCZOS); cells.append((title, grp, im))
    rows = [cells[i:i + 2] for i in range(0, len(cells), 2)]
    rh = [max(c[2].height for c in r) + lab + gx for r in rows]
    sheet = Image.new('RGB', (pad*2 + cw*2 + gx, pad*2 + sum(rh) - gx), paper); dr = ImageDraw.Draw(sheet); y = pad
    for r, h in zip(rows, rh):
        for k, (title, grp, im) in enumerate(r):
            x = pad + k*(cw + gx)
            dr.text((x, y + 6), title.upper(), fill=NAVY, font=F(18)); dr.text((x + cw, y + 6), grp, fill=GRAPHITE, font=F(14), anchor='ra')
            sheet.paste(im, (x, y + lab)); dr.rectangle([x - 1, y + lab - 1, x + cw, y + lab + im.height], outline=HAIRLINE)
        y += h
    sheet.save(os.path.join(sdir, 'contact-sheet.png'))

def build(sdir):
    os.makedirs(sdir, exist_ok=True); info = {}
    for fn in TEMPLATES:
        d = fn(); gaps = d.check(); info[d.name] = gaps
        open(os.path.join(sdir, d.name + '.svg'), 'w').write(d.svg('live'))
        cairosvg.svg2png(bytestring=d.svg('outline').encode(), write_to=os.path.join(sdir, d.name + '.png'))
        if d.name.startswith('youtube'):
            cairosvg.svg2png(bytestring=d.svg('outline', youtube_guide_overlay()).encode(), write_to=os.path.join(sdir, d.name + '-guide.png'))
    contact_sheet(sdir)
    return info

if __name__ == '__main__':
    import sys
    out = sys.argv[1] if len(sys.argv) > 1 else '/tmp/social-dev'
    print(build(out))
