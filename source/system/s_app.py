from common import *
from s_type import SG, PLEX, PMONO, PLEXC
from logo import logo
from s_pat import render
from story import seal_field, to_svg
from tech import Pen, MK, PURE, STY, kit_panel
from s_draft import text_svg
from shapely.geometry import box
import random, numpy as np
from PIL import ImageFilter
def jaali_svg(W, H, S, fg, bg, cx=0, cy=0, carve=0.06, joint=None):
    items = []
    for g, kind, k, mn in seal_field():
        if kind == 'H': continue
        gg = g.buffer(-carve, join_style=2) if carve else g
        items.append((gg, fg, joint, 1.0) if joint else (gg, fg, None, 0))
    return ''.join(to_svg(items, W, H, cx, cy, S, bg=bg)) + '</svg>'
def star_svg(W, H, S, cx=0, cy=0):
    from pat import tiling
    from rend import expand
    T, sol, Y, ng = tiling('star', 1); hw, hh = W/2/S, H/2/S
    it = expand(T, sol, Y, box(cx - hw, cy - hh, cx + hw, cy + hh)); items = []
    for g, n, oi, k, t in it:
        if n == 'R': items.append((g, COPPER if (g.centroid.x - 0)**2 + (g.centroid.y)**2 < 5 else None, None, 0)) if (g.centroid.x**2 + g.centroid.y**2 < 5) else None
        else: items.append((g, NAVY, IVORY, 1.0))
    return to_svg([i for i in items if i[1]], W, H, cx, cy, S)
def og():
    W, H = 1200, 630
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}"><rect width="{W}" height="{H}" fill="{IVORY}"/>']
    pat = jaali_svg(420, H, 30, IVORY, NAVY, cx=0.6, cy=0.3)
    o.append(f'<svg x="780" y="0" width="420" height="{H}">' + pat[pat.index('>') + 1:])
    s, lw, lh = logo('horizontal', 72, 64, w=400); o.append(s)
    o.append('</svg>')
    im = svg2im(''.join(o)); d = ImageDraw.Draw(im)
    d.text((80, 270), 'Digital and', font=SG(64), fill=NAVY); d.text((80, 344), 'physical maker', font=SG(64), fill=NAVY)
    d.line((82, 446, 402, 446), fill=COPPER, width=2); d.line((82, 440, 82, 452), fill=COPPER, width=2); d.line((402, 440, 402, 452), fill=COPPER, width=2)
    t, a = text_svg('lattice', 'hello.makernik.com', 82, 500, 20, GRAPHITE)
    im2 = svg2im(f'<svg xmlns="http://www.w3.org/2000/svg" width="700" height="80"><rect width="700" height="80" fill="{IVORY}"/>{text_svg("lattice", "hello.makernik.com", 2, 40, 22, GRAPHITE)[0]}</svg>')
    im.paste(im2, (80, 470))
    return im
def hero():
    W, H = 1300, 760; im = Image.new('RGB', (W, H), IVORY); d = ImageDraw.Draw(im)
    s, lw, lh = logo('horizontal', 0, 0, h=32)
    im.paste(svg2im(f'<svg xmlns="http://www.w3.org/2000/svg" width="{int(lw)+1}" height="32"><rect width="{int(lw)+1}" height="32" fill="{IVORY}"/>{s}</svg>'), (48, 24))
    for n, t in enumerate(['Projects', 'Notes', 'About']): d.text((W - 430 + n*100, 30), t, font=PLEX(15, 500), fill=NAVY)
    d.rectangle((W - 160, 20, W - 48, 60), fill=NAVY); d.text((W - 140, 30), 'Contact', font=PLEX(15, 500), fill=IVORY)
    d.line((0, 80, W, 80), fill='#D0CEC7')
    star = ''.join(star_svg(420, 680, 30, cx=2.2, cy=0)) + '</svg>'
    im.paste(svg2im(star), (880, 81))
    kp = kit_panel('lattice', 424, 560).crop((0, 0, 424, 420)); im.paste(kp, (450, 150))
    d.line((0, 80, W, 80), fill='#D0CEC7')
    # v1.2.2: provisional tagline; 52 px (was 60) so the longer second line clears the kit panel, which starts at x 450
    d.text((48, 190), 'Apps and builds', font=SG(52), fill=NAVY); d.text((48, 250), 'from the workshop.', font=SG(52), fill=NAVY)
    y = 350
    for line in ['Furniture, tools and software, drawn on one', '60° lattice and built to be measured.']:
        d.text((50, y), line, font=PLEX(19), fill=GRAPHITE); y += 30
    d.rectangle((50, 440, 230, 486), fill=NAVY); d.text((72, 452), 'See the projects', font=PLEX(16, 500), fill=IVORY)
    d.text((256, 452), 'Read the notes', font=PLEX(16, 400), fill='#885236'); d.line((256, 476, 256 + d.textlength('Read the notes', font=PLEX(16)), 476), fill=COPPER, width=1)
    t = svg2im(f'<svg xmlns="http://www.w3.org/2000/svg" width="420" height="40"><rect width="420" height="40" fill="{IVORY}"/>{text_svg("lattice", "fig. 1 · long arm on its lattice", 2, 24, 13, GRAPHITE)[0]}</svg>')
    im.paste(t, (520, 590))
    return im
def card():
    W, H = 700, 400
    front = svg2im(jaali_svg(W, H, 34, '#22374A', NAVY, cx=0.5, cy=0.2, carve=0.05))
    s, lw, lh = logo('mark', 0, 0, h=150, mark=IVORY)
    m = svg2im(f'<svg xmlns="http://www.w3.org/2000/svg" width="{int(lw)+1}" height="150">{s}</svg>'.replace('<svg xmlns="http://www.w3.org/2000/svg" width', '<svg xmlns="http://www.w3.org/2000/svg" style="background:none" width'))
    # composite mark with alpha: render on navy box behind
    fr = front.copy(); dd = ImageDraw.Draw(fr)
    R = 118; dd.polygon([(W//2 + R*math.cos(math.radians(30 + 60*k)), H//2 + R*math.sin(math.radians(30 + 60*k))) for k in range(6)], fill=NAVY)
    s2, lw2, lh2 = logo('mark', 0, 0, h=150, mark=IVORY, clear=False)
    mk = svg2im(f'<svg xmlns="http://www.w3.org/2000/svg" width="{int(lw2)+1}" height="150"><rect width="100%" height="100%" fill="{NAVY}"/>{s2}</svg>')
    fr.paste(mk, (W//2 - mk.width//2, H//2 - 75))
    back = Image.new('RGB', (W, H), IVORY); d = ImageDraw.Draw(back)
    s3, lw3, lh3 = logo('horizontal', 0, 0, w=300)
    back.paste(svg2im(f'<svg xmlns="http://www.w3.org/2000/svg" width="300" height="{int(lh3)+1}"><rect width="100%" height="100%" fill="{IVORY}"/>{s3}</svg>'), (36, 36))
    d.text((52, 230), 'Nik Chaphalkar', font=SG(28), fill=NAVY); d.text((52, 270), 'Apps and builds from the workshop.', font=PLEX(17), fill=GRAPHITE)
    d.text((52, 320), 'hello.makernik.com', font=PLEX(17, 500), fill='#885236')
    t = svg2im(f'<svg xmlns="http://www.w3.org/2000/svg" width="200" height="300"><rect width="200" height="300" fill="{IVORY}"/>' +
               f'<line x1="180" y1="20" x2="180" y2="280" stroke="{GRAPHITE}" stroke-width="1"/><line x1="174" y1="20" x2="186" y2="20" stroke="{GRAPHITE}"/><line x1="174" y1="280" x2="186" y2="280" stroke="{GRAPHITE}"/>'
               + f'<g transform="translate(166,190) rotate(-90)">{text_svg("lattice", "51 mm", 0, 0, 12, GRAPHITE)[0]}</g></svg>')
    back.paste(t, (W - 210, 50))
    return hstack([titled(fr, 'business card · front', bar=GRAPHITE, h=22), titled(back, 'business card · back', bar=GRAPHITE, h=22)], 14, 'white')
def title_card():
    W, H = 960, 540; im = Image.new('RGB', (W, H), IVORY); d = ImageDraw.Draw(im)
    d.rectangle((20, 20, W - 20, H - 20), outline=NAVY, width=2); d.rectangle((28, 28, W - 28, H - 28), outline='#A9A7A1', width=1)
    for k in range(1, 8): x = 28 + k*(W - 56)/8; d.line((x, 20, x, 28), fill=NAVY); d.line((x, H - 28, x, H - 20), fill=NAVY)
    d.text((60, 60), 'Project 07', font=PMONO(15), fill=GRAPHITE); d.text((60, 90), 'Workbench lamp', font=SG(54), fill=NAVY)
    d.text((62, 160), 'A folding shade on a 60° lattice', font=PLEX(20), fill=GRAPHITE)
    kp = fitw(kit_panel('lattice', 424, 560).crop((0, 0, 424, 420)), 300); im.paste(kp, (50, 196))
    # title block
    tx, ty, tw, th = W - 360, H - 168, 332, 140
    d.rectangle((tx, ty, tx + tw, ty + th), outline=NAVY, width=2)
    for yy in (ty + 46, ty + 93): d.line((tx, yy, tx + tw, yy), fill=NAVY)
    d.line((tx + 166, ty + 46, tx + 166, ty + th), fill=NAVY)
    s, lw, lh = logo('horizontal', 0, 0, h=34)
    im.paste(svg2im(f'<svg xmlns="http://www.w3.org/2000/svg" width="{int(lw)+1}" height="34"><rect width="100%" height="100%" fill="{IVORY}"/>{s}</svg>'), (tx + 6, ty + 6))
    cells = [('project', 'workbench lamp', tx + 8, ty + 50), ('rev', '03', tx + 174, ty + 50), ('date', '2026-12-09', tx + 8, ty + 97), ('scale', '1:2', tx + 174, ty + 97)]
    for lab, val, x, y in cells:
        d.text((x, y), lab, font=PMONO(10), fill=GRAPHITE)
        t = svg2im(f'<svg xmlns="http://www.w3.org/2000/svg" width="150" height="26"><rect width="100%" height="100%" fill="{IVORY}"/>{text_svg("lattice", val, 1, 21, 13, NAVY)[0]}</svg>'); im.paste(t, (x, y + 14))
    # right side star detail
    st = svg2im(''.join(star_svg(360, 250, 22, cx=0, cy=0)) + '</svg>')
    im.paste(st, (W - 388, 40))
    return titled(im, 'project title card · 16:9', bar=GRAPHITE, h=22)
def stamped_tag():
    W, H = 420, 640
    tag = Image.new('RGB', (W, H), 'white'); d = ImageDraw.Draw(tag)
    poly = [(40, 90), (120, 20), (300, 20), (380, 90), (380, 610), (40, 610)]
    d.polygon(poly, fill='#D9C9A8'); d.ellipse((190, 50, 230, 90), fill='white', outline='#B8A47E', width=3)
    # stamp artwork (one colour) on transparent
    S = 360; o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{S}" height="460">']
    s, lw, lh = logo('stacked', 0, 0, w=250, clear=False); o.append(s.replace('x="0.00" y="0.00"', f'x="{(S-250)/2:.1f}" y="40"'))
    t, a = text_svg('lattice', 'made by makernik', 0, 0, 18, NAVY); o.append(f'<g transform="translate({S/2 - a/2:.1f},250)">{t}</g>')
    t, a = text_svg('lattice', 'batch 07 · 2026', 0, 0, 16, NAVY); o.append(f'<g transform="translate({S/2 - a/2:.1f},290)">{t}</g>')
    o.append(f'<rect x="20" y="320" width="{S-40}" height="70" fill="none" stroke="{NAVY}" stroke-width="3"/>')
    band = jaali_svg(S - 52, 58, 9, NAVY, 'none', carve=0.07)
    o.append(f'<svg x="26" y="326" width="{S-52}" height="58">' + band[band.index('>') + 1:])
    o.append('</svg>')
    art = Image.open(__import__('io').BytesIO(__import__('cairosvg').svg2png(bytestring=''.join(o).encode()))).convert('RGBA')
    a = np.array(art.split()[3]).astype(float)/255
    rng = np.random.default_rng(3); noise = rng.random(a.shape)
    blot = np.array(Image.fromarray((rng.random((a.shape[0]//6 + 1, a.shape[1]//6 + 1))*255).astype('uint8')).resize((a.shape[1], a.shape[0]), Image.BICUBIC)).astype(float)/255
    ink = a*np.clip(0.62 + 0.5*blot - 0.25*(noise > 0.93), 0, 1)
    inkim = Image.fromarray((ink*255).astype('uint8')).filter(ImageFilter.GaussianBlur(0.7))
    col = Image.new('RGB', art.size, '#22344A')
    region = tag.crop((30, 150, 30 + S, 150 + 460)); region = Image.composite(col, region, inkim); tag.paste(region, (30, 150))
    return titled(tag, 'stamped tag · one colour, rubber stamp', bar=GRAPHITE, h=22)
def apps_sheet():
    return vstack([titled(hero(), 'WEBSITE HERO', h=24), card()], 14, 'white')
def apps_sheet2():
    return hstack([title_card(), stamped_tag()], 14, 'white')
if __name__ == '__main__':
    og().save('/tmp/s1_og.png'); apps_sheet().save('/tmp/s1_app1.png'); apps_sheet2().save('/tmp/s1_app2.png')
