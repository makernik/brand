from sheets import *
def hexc(c): return tuple(int(c[i:i+2], 16) for i in (1, 3, 5))
def ink_img(form, wpx, fg=NAVY, bg=IVORY):
    """lockup rendered at an ink width of wpx pixels, no clear space (geometry from the lockups, not the SVG)"""
    d = frm()[form]; c = 100
    items = [(d['word'], fg), (d['mark'], fg)] if d['word'] is not None else [(d['mark'], fg)]
    return panel(items, (c, c, d['W'] - c, d['H'] - c), 0, wpx, bg)[0]
def minsize_sheet(w=1300):
    rows = []
    specs = [('horizontal', 96, 'horizontal, 96 px ink width: the screen minimum'), ('horizontal', 120, 'horizontal, 120 px: the tested header size'), ('horizontal', 160, 'horizontal, 160 px'),
             ('stacked', 80, 'stacked, 80 px ink width: the screen minimum'), ('stacked', 100, 'stacked, 100 px'), ('stacked', 140, 'stacked, 140 px')]
    for form, px, lab in specs:
        im = ink_img(form, px); pad = 14; zk = 4 if px <= 100 else (3 if px <= 120 else 2)
        a = Image.new('RGB', (im.width + 2*pad, im.height + 2*pad), IVORY); a.paste(im, (pad, pad)); z = nn(im, zk); z2 = Image.new('RGB', (z.width + 2*pad, z.height + 2*pad), IVORY); z2.paste(z, (pad, pad))
        r = stack_h([a, z2], 16, 'white', valign='mid'); t = bar(lab + f' · actual size, then {zk}×', (w - 20)//2, 26, NAVY, IVORY, 12)
        rows.append(stack_v([t, r], 4, 'white', width=(w - 20)//2))
    left = stack_v(rows[:3], 10, 'white', width=(w - 20)//2); right = stack_v(rows[3:], 10, 'white', width=(w - 20)//2)
    return stack_h([left, right], 20, 'white')

def print_sheet(w=1300):
    L = lockups(); tiles = []
    specs = [('horizontal', 'stamp', 18, 'horizontal lockup, rubber stamp, 18 mm wide'), ('stacked', 'stamp', 18, 'stacked lockup, rubber stamp, 18 mm wide'),
             ('horizontal', 'engrave', 22, 'horizontal lockup, engraved, 22 mm wide'), ('stacked', 'engrave', 18, 'stacked lockup, engraved, 18 mm wide')]
    tw = (w - 3*10)//4
    for form, mode, mm, lab in specs:
        lk = L[form]
        if mode == 'stamp': im, fl = stamp_img(lk, mm, 1000, 560)
        else: im, fl, lost = engrave_img(lk, mm, 1000, 560)
        im = im.resize((tw, int(tw*560/1000)), Image.LANCZOS); t = bar(lab, tw, 26, NAVY, IVORY, 11); tiles.append(stack_v([t, im], 3, 'white'))
    row = stack_h(tiles, 10, 'white')
    # the mark alone at 6 mm and at 10 mm in stamp and engrave
    g = mark_geom('la', '<'); mt = []
    for mode, mm in (('stamp', 6), ('stamp', 10), ('engrave', 6), ('engrave', 10)):
        lk = dict(word=Polygon(), mark=g)
        im = stamp_img(lk, mm, 700, 700)[0] if mode == 'stamp' else engrave_img(lk, mm, 700, 700)[0]
        im = im.resize((tw, tw), Image.LANCZOS); mt.append(stack_v([bar(f'mark alone, {mode}, {mm} mm wide', tw, 26, NAVY, IVORY, 11), im], 3, 'white'))
    return row
def color_sheet(w=1300):
    F = frm(); rowh = 150
    vers = [('navy on ivory', NAVY, IVORY, 'on-ivory', '#192A3A on #E9E4DA'), ('reversed: ivory on navy', IVORY, NAVY, 'reversed', '#E9E4DA on #192A3A'), ('graphite, one colour', GRAPHITE, '#FFFFFF', 'graphite', '#41464A, transparent file, shown on white'),
            ('black', '#000000', '#FFFFFF', 'black', '#000000, transparent file, shown on white'), ('white', '#FFFFFF', '#000000', 'white', '#FFFFFF, transparent file, shown on black')]
    rows = []
    def tile(form, fg, bg, copper=False):
        d = F[form]; hh = rowh; ww = int(hh*d['W']/d['H']); items = [(d['word'], fg), (d['mark'], COPPER if copper else fg)] if d['word'] is not None else [(d['mark'], fg)]
        return panel(items, (0, 0, d['W'], d['H']), 0, ww, bg)[0]
    for nm, fg, bg, key, hexs in vers:
        tl = [tile('horizontal', fg, bg), tile('stacked', fg, bg), tile('mark', fg, bg)]
        row = stack_h(tl, 10, 'white', valign='mid'); rows.append(stack_v([bar(f'{nm} · {hexs}  ·  files: horizontal-{key}.svg, stacked-{key}.svg, mark-{key}.svg', w, 24, NAVY, IVORY, 12), row], 3, 'white'))
    rows.append(stack_v([bar('the one copper variant: copper mark, navy word · #9B6347 on #E9E4DA · file: horizontal-copper-mark-on-ivory.svg', w, 24, NAVY, IVORY, 12), tile('horizontal', NAVY, IVORY, True)], 3, 'white'))
    return stack_v(rows, 8, 'white', width=w)
def small_sheet(w=1300):
    g = mark_geom('la', '<'); cells = []
    sc = {16: 10, 24: 8, 32: 6, 48: 4}; pad = 14
    row = []
    for N in SIZES_SMALL:
        fill = 0.78 if N <= 24 else 0.74
        a = hinted(g, N, NAVY, IVORY, fill)[0].convert('RGB'); b = hinted(g, N, IVORY, NAVY, fill)[0].convert('RGB')
        z1, z2 = nn(a, sc[N]), nn(b, sc[N])
        tile = Image.new('RGB', (z1.width + z2.width + 3*pad, z1.height + 2*pad + 22 + N + 2*pad), 'white'); tile.paste(z1, (pad, pad + 22)); tile.paste(z2, (2*pad + z1.width, pad + 22))
        d = ImageDraw.Draw(tile); d.text((pad, 4), f'{N} px, shown {sc[N]}×', fill=GRAPHITE, font=F(13))
        y = pad + 22 + z1.height + pad; tile.paste(a, (pad, y)); tile.paste(b, (pad + N + 10, y)); d.text((pad + 2*N + 24, y + N//2 - 6), 'actual size', fill=GRAPHITE, font=F(11))
        row.append(tile)
    hdr = stack_h(row, 14, 'white', valign='top')
    if hdr.width > w: hdr = hdr.resize((w, int(hdr.height*w/hdr.width)), Image.LANCZOS)
    # browser tab mock with the favicon
    fav = Image.open(f'{FIN}/favicon/favicon-16x16.png').convert('RGB'); tabs = Image.new('RGB', (w, 150), '#CFC8BA'); d = ImageDraw.Draw(tabs)
    for i, (bgc, fgc) in enumerate((('#F4F1EA', NAVY), ('#2A2F35', IVORY))):
        x0 = 20 + i*(w//2); d.rectangle((x0, 20, x0 + 330, 62), fill=bgc); tabs.paste(fav, (x0 + 14, 33)); d.text((x0 + 42, 35), 'makernik', fill=fgc, font=GR(14, 500))
        d.rectangle((x0, 62, x0 + w//2 - 40, 130), fill=bgc); d.text((x0 + 14, 84), 'light tab' if i == 0 else 'dark tab', fill=fgc, font=GR(13)); 
    return stack_v([hdr, tabs], 12, 'white', width=w)
def appicon_sheet(w=1300):
    A = lambda n: Image.open(f'{FIN}/app-icons/{n}').convert('RGBA')
    big = A('app-icon-rounded-preview-1024.png').resize((300, 300), Image.LANCZOS); bg = Image.new('RGBA', big.size, '#F4F1EA'); bg.alpha_composite(big); big = bg.convert('RGB')
    smalls = []
    for S in (180, 120, 96, 72, 48): 
        im = A(f'app-icon-{S}.png').convert('RGB') if S != 48 else A('app-icon-48.png').convert('RGB')
        r = Image.new('RGBA', im.size, (0, 0, 0, 0)); m = Image.new('L', im.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, im.width - 1, im.height - 1), radius=int(im.width*0.2237), fill=255); r.paste(im, (0, 0), m)
        b = Image.new('RGBA', im.size, '#F4F1EA'); b.alpha_composite(r); smalls.append(b.convert('RGB'))
    ci = A('social-avatar-circle-preview-800.png').resize((200, 200), Image.LANCZOS); b2 = Image.new('RGBA', ci.size, '#F4F1EA'); b2.alpha_composite(ci); ci = b2.convert('RGB')
    mk = A('app-icon-maskable-512.png').convert('RGB').resize((200, 200), Image.LANCZOS); dm = ImageDraw.Draw(mk); dm.ellipse((20, 20, 180, 180), outline='#C58A66', width=2)
    d = ImageDraw.Draw(Image.new('RGB', (1, 1)))
    top = Image.new('RGB', (w, 330), 'white'); dr = ImageDraw.Draw(top); top.paste(big, (10, 24)); dr.text((10, 4), 'app icon 1024 (rounded by the OS)', fill=GRAPHITE, font=F(12))
    x = 340
    for im, S in zip(smalls, (180, 120, 96, 72, 48)): top.paste(im, (x, 24 + (180 - im.height)//2 if S != 180 else 24)); dr.text((x, 206 if S == 180 else 24 + (180 - im.height)//2 + im.height + 4), f'{S} px', fill=GRAPHITE, font=F(11)); x += im.width + 16
    row2 = Image.new('RGB', (w, 230), 'white'); d2 = ImageDraw.Draw(row2)
    row2.paste(mk, (10, 22)); d2.text((10, 2), 'maskable 512 (ring = 80% safe zone)', fill=GRAPHITE, font=F(12))
    row2.paste(ci, (300, 22)); d2.text((300, 2), 'social avatar 800 (circle crop)', fill=GRAPHITE, font=F(12))
    d2.text((480, 40), 'The mark sits inside the maskable safe zone and the circle crop:', fill=GRAPHITE, font=F(13))
    d2.text((480, 62), 'its farthest corner is 0.353 of the tile side from the centre', fill=GRAPHITE, font=F(13))
    d2.text((480, 84), '(safe zone radius 0.40, circle crop radius 0.50).', fill=GRAPHITE, font=F(13))
    d2.text((480, 118), '48 px is the hinted version; every larger size is smooth.', fill=GRAPHITE, font=F(13))
    return stack_v([top, row2], 6, 'white', width=w)

# ---------------- do and don't
def scene(parts, size, bg=IVORY, margin=0.16, strike=False):
    """parts [(geom, fill)] y-up font units"""
    U = unary_union([g for g, _ in parts]); b = U.bounds; w, h = b[2] - b[0], b[3] - b[1]
    k = min(size[0]*(1 - 2*margin)/w, size[1]*(1 - 2*margin)/h); cx, cy = (b[0] + b[2])/2, (b[1] + b[3])/2
    fb = (cx - size[0]/2/k, cy - size[1]/2/k, cx + size[0]/2/k, cy + size[1]/2/k)
    return panel(parts, fb, 0, size[0], bg)[0]
def scene_b(parts, size, bounds, bg=IVORY):
    return panel(parts, bounds, 0, size[0], bg)[0].resize(size, Image.LANCZOS)
def dd_sheet(w=1300):
    L = lockups(); Hk = L['horizontal']; u = Hk['u']; tw = (w - 3*10)//4; th = int(tw*0.62); sz = (tw, th)
    def tile(img, title, good):
        t = Image.new('RGB', (tw, 26), NAVY if good else GRAPHITE); ImageDraw.Draw(t).text((8, 13), ('DO · ' if good else "DON'T · ") + title, fill=IVORY, font=F(11), anchor='lm')
        if not good:
            d = ImageDraw.Draw(img); d.line((tw - 34, 12, tw - 12, 34), fill=GRAPHITE, width=3); d.line((tw - 12, 12, tw - 34, 34), fill=GRAPHITE, width=3)
        return stack_v([t, img], 0, 'white')
    N, I = NAVY, IVORY
    do = []
    do.append(tile(scene([(Hk['word'], N), (Hk['mark'], N)], sz), 'mark before the word, left-pointing', True))
    cz = Hk['clear']; b = Hk['bounds']
    ex = f'<rect x="{b[0]-cz}" y="{b[1]-cz}" width="{b[2]-b[0]+2*cz}" height="{b[3]-b[1]+2*cz}" fill="none" stroke="{COPPER}" stroke-width="14" stroke-dasharray="60 40"/>'
    cx_, cy_ = (b[0]+b[2])/2, (b[1]+b[3])/2; hw = (b[2]-b[0])/2 + cz*1.35; hh_ = hw*th/tw; im = panel([(Hk['word'], N), (Hk['mark'], N)], (cx_ - hw, cy_ - hh_, cx_ + hw, cy_ + hh_), 0, tw, IVORY, extra_svg=ex)[0]; do.append(tile(im, 'keep 1u clear on every side', True))
    do.append(tile(scene([(Hk['word'], I), (Hk['mark'], I)], sz, NAVY), 'ivory on navy, reversed', True))
    St = L['stacked']; do.append(tile(scene([(St['word'], N), (St['mark'], N)], sz), 'stacked: mark centred above', True))
    dn = []
    R = horizontal('la', WO, '>'); dn.append(tile(scene([(R['word'], N), (R['mark'], N)], sz), 'a right-pointing mark (shell prompt)', False))
    mR = place(scaled('la', u, '>'), x=Hk['word'].bounds[2] + 0.5*u, y=0); dn.append(tile(scene([(Hk['word'], N), (Hk['mark'], N), (mR, N)], sz), 'angle brackets around the name', False))
    m0 = affinity.scale(orient(LA, 0, False, False), u, u, origin=(0, 0)); m0 = place(m0, x=0, y=0); wb = Hk['word'].bounds; word0 = affinity.translate(Hk['word'], m0.bounds[2] + 0.5*u - (Hk['word'].bounds[0] - 0) + (Hk['word'].bounds[0]), 0) if False else None
    dx = m0.bounds[2] + 0.5*u - WO.geom.bounds[0]; dn.append(tile(scene([(affinity.translate(WO.geom, dx, 0), N), (m0, N)], sz), 'the 0° pistol stance', False))
    WBh = horizontal('la', WB, '<'); nik = unary_union([g for c, g in WBh['letters'][5:]]); dn.append(tile(scene([(nik, N)], sz, margin=0.12), 'a hexagon i dot (enlarged)', False))
    tight = horizontal('la', WO, '<', gap_u=0.1); ma = unary_union([g for c, g in tight['letters'][:2]]); dn.append(tile(scene([(ma, N), (tight['mark'], N)], sz, margin=0.12), 'a gap under 0.5u (0.1u, enlarged)', False))
    st = affinity.scale(Hk['mark'], 1.5, 1.0, origin=(Hk['mark'].bounds[2], 0)); dn.append(tile(scene([(Hk['word'], N), (st, N)], sz), 'stretching or skewing the mark', False))
    dn.append(tile(scene([(Hk['word'], COPPER), (Hk['mark'], COPPER)], sz), 'copper on the wordmark (accent only)', False))
    Af = horizontal_after('la', WO, '<'); dn.append(tile(scene([(Af['word'], N), (Af['mark'], N)], sz), 'the mark after the word', False))
    r1 = stack_h(do, 10, 'white'); r2 = stack_h(dn[:4], 10, 'white'); r3 = stack_h(dn[4:], 10, 'white')
    return stack_v([r1, r2, r3], 10, 'white', width=w)
