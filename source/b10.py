"""Round 10: Long Arm left vs right, side by side. Font units y-up. Uses the round 9 kit (copied)."""
import os, sys, shutil
from b_hero import *
OUT = paths.SOURCE   # vendored: round 10 outputs are not written by the final build
WB, WO, W0 = W9('grotesk', 'B'), W9('grotesk', 'Bo'), W9('grotesk', 'base')
DIRS = [('<', "LEFT  '<'"), ('>', "RIGHT  '>'")]
def save(im, name): im.save(f'{OUT}/page-assets/{name}'); return im
def bar(text, w, h=34, bg=NAVY, fg=IVORY, size=17):
    im = Image.new('RGB', (w, h), bg); ImageDraw.Draw(im).text((12, h//2), text, fill=fg, font=F(size), anchor='lm'); return im
def pair(fn, w=640, gap=20, titles=('LEFT  \'<\' (the round 9 default)', 'RIGHT  \'>\' (180° turn of the same mark)')):
    cols = []
    for (d, _), t in zip(DIRS, titles):
        cols.append(stack_v([bar(t, w), fn(d, w)], 8, 'white'))
    return stack_h(cols, gap, 'white')
def small(lk, wpx, reverse=False, pad_u=0.35):
    return lockup_panel(lk, wpx, reverse=reverse, pad=pad_u*lk['u'])[0]
def nn(im, k): return im.resize((im.width*k, im.height*k), Image.NEAREST)
# ---------------- sheet 1: i dot
def dot_sheet(w=1300):
    rows = [word_panel(WB, w, 'Tuning B with the hexagon i dot (copper = changed from the font as drawn)', W0), word_panel(WO, w, 'Tuning B with the plain round i dot (copper = changed from the font as drawn)', W0)]
    cols = []
    for Wd, t in ((WB, 'hexagon dot'), (WO, 'round dot')):
        lk = horizontal('la', Wd, '<')
        big = panel([(Wd.geom, NAVY)], (Wd.letters[6][1].bounds[0] - 220, -40, Wd.letters[7][1].bounds[2] + 120, 790), 10, 560, IVORY)[0]; label(big, f'{t} · the last "nik", large', (8, 6), 13)
        a = small(lk, 120); z = nn(a, 4); ar = small(lk, 120, True)
        t_im = Image.new('RGB', (620, 40 + z.height + 16 + ar.height*4 + 6), 'white'); d = ImageDraw.Draw(t_im)
        d.text((4, 6), f'{t} · 120 px header: actual size, then 4×', fill=GRAPHITE, font=F(13))
        t_im.paste(a, (4, 34)); t_im.paste(ar, (4, 34 + a.height + 10)); t_im.paste(z, (150, 30)); t_im.paste(nn(ar, 4), (150, 30 + z.height + 8))
        cols.append(stack_v([big, t_im], 10, 'white'))
    return stack_v([stack_v(rows, 6, 'white'), stack_h(cols, 20, 'white')], 12, 'white', width=w)

# ---------------- sheet 2: which transform for the right-pointing mark
def split_strokes(m, d):
    """split the mark at the vertex into (long stroke, short stroke)"""
    c = list(m.exterior.coords)[:-1]
    v = min(c, key=lambda p: p[0]) if d == '<' else max(c, key=lambda p: p[0])
    top = m.intersection(box(-1e5, v[1], 1e5, 1e5)); bot = m.intersection(box(-1e5, -1e5, 1e5, v[1]))
    return (top, bot) if top.area >= bot.area else (bot, top)
def k_parts(W):
    k = [l for l in W.letters if l[0] == 'k'][0]; x = k[2]
    kp = build_k('grotesk', **KDEF)[1]
    stem = affinity.translate(kp['stem'], x, 0)
    arm = affinity.translate(kp['arm'], x, 0).intersection(k[1]).difference(stem); leg = affinity.translate(kp['leg'], x, 0).intersection(k[1]).difference(stem).difference(arm)
    return arm.buffer(0), leg.buffer(0), k[1]
def edge_guides(g, angs=(60, 120), L=700, color=COPPER, op=0.9):
    out = ''; c = list(g.exterior.coords)
    for a, b in zip(c, c[1:]):
        ang = math.degrees(math.atan2(b[1] - a[1], b[0] - a[0])) % 180
        if any(abs(ang - t) < 1.5 for t in angs) and math.hypot(b[0]-a[0], b[1]-a[1]) > 0.3*1:
            a_, b_ = ext_line(((a[0]+b[0])/2, (a[1]+b[1])/2), ang, L); out += f'<line x1="{a_[0]}" y1="{a_[1]}" x2="{b_[0]}" y2="{b_[1]}" stroke="{color}" stroke-width="3" stroke-dasharray="14 10" stroke-opacity="{op}"/>'
    return out
def transform_sheet(w=1300):
    cands = [('<', "LEFT '<'  the round 9 default: rotation of 60° from the master", '<'), ('>', "RIGHT '>'  USED: the same mark turned 180° (a point reflection, no mirror)", '>'), ('M', "RIGHT '>'  REJECTED: mirror of '<' in x (a reflection)", 'M')]
    rows = []
    for key, title, d in cands:
        lk = horizontal('la', WB, key); arm, leg, kg = k_parts(WB)
        long_s, short_s = split_strokes(lk['mark'], '<' if key == '<' else '>')
        arm_g = affinity.translate(arm, lk['dx'], 0); kgt = affinity.translate(kg, lk['dx'], 0)
        wk = lk['word'].difference(kgt.buffer(0.5))
        items = [(wk, NAVY), (kgt, NAVY), (arm_g, COPPER), (long_s, COPPER), (short_s, NAVY)]
        im, _, _ = panel(items, lk['bounds'], 0.4*lk['u'], 880, IVORY)
        m = lk['mark']; b = m.bounds; side = max(b[2]-b[0], b[3]-b[1])*1.25; cx, cy = (b[0]+b[2])/2, (b[1]+b[3])/2
        im2, _, _ = panel([(m, NAVY)], (cx - side/2, cy - side/2, cx + side/2, cy + side/2), 0, im.height, IVORY, extra_svg=edge_guides(m, L=side))
        row = stack_h([im, im2], 10, 'white', valign='mid')
        cap = Image.new('RGB', (w, 24), 'white'); ImageDraw.Draw(cap).text((4, 2), 'copper = the mark\'s long stroke and the k\'s arm (right image: every edge of the mark is on a 60° or 120° line)', fill=GRAPHITE, font=F(12))
        rows.append(stack_v([bar(title, w), row if row.width <= w else row.crop((0, 0, w, row.height)), cap], 4, 'white', width=w))
    return stack_v(rows, 14, 'white', width=w)
# ---------------- sheet 3: horizontal lockups, matched pair
def h_lock(d, key='before'):
    return horizontal('la', WB, d) if key == 'before' else horizontal_after('la', WB, d)
def horizontal_sheet(w=1300):
    cw = (w - 20)//2
    def col(d, cw_):
        k = h_lock(d); ims = []
        for rev, cop, lab in ((False, False, 'ink on ivory'), (True, False, 'reversed'), (False, True, 'copper accent, mark only')):
            im = lockup_panel(k, cw_, reverse=rev, copper=cop)[0]; label(im, lab, (8, 5), 12, IVORY if rev else GRAPHITE); ims.append(im)
        return stack_v(ims, 8, 'white')
    top = pair(lambda d, w_: col(d, w_), cw)
    pos = []
    for d, nm in (('<', "'<' before the word"), ('>', "'>' before the word"), ('<', "'<' after the word"), ('>', "'>' after the word")):
        k = h_lock(d, 'before' if 'before' in nm else 'after'); im = lockup_panel(k, cw)[0]; label(im, nm + (' · points ' + {('<','before'): 'away from the word', ('>','before'): 'into the word', ('<','after'): 'into the word', ('>','after'): 'away from the word'}[(d, 'before' if 'before' in nm else 'after')]), (8, 5), 12); pos.append(im)
    grid = stack_v([stack_h(pos[:2], 20, 'white'), stack_h(pos[2:], 20, 'white')], 8, 'white')
    return stack_v([top, bar('POSITION STUDY  mark before or after the word (same gap rule, 0.5u)', w), grid], 12, 'white', width=w)
# ---------------- sheet 4: stacked lockups, matched pair
def stacked_sheet(w=1300):
    cw = (w - 20)//2
    def col(d, cw_):
        k = stacked('la', WB, d); ims = []
        for rev, cop, lab in ((False, False, 'ink on ivory'), (True, False, 'reversed'), (False, True, 'copper accent, mark only')):
            im = lockup_panel(k, cw_, reverse=rev, copper=cop)[0]; label(im, lab, (8, 5), 12, IVORY if rev else GRAPHITE); ims.append(im)
        return stack_v(ims, 8, 'white')
    return pair(lambda d, w_: col(d, w_), cw)

# ---------------- sheet 5: sizes (header, favicon, app icon, avatar)
def sizes_sheet(w=1300):
    cw = (w - 20)//2
    def hdr(d, cw_):
        lk = horizontal('la', WB, d); a = small(lk, 120); ar = small(lk, 120, True); z = nn(a, 4); zr = nn(ar, 4)
        im = Image.new('RGB', (cw_, 8 + z.height + 8 + zr.height + 8), 'white'); im.paste(a, (6, 8)); im.paste(ar, (6, 8 + a.height + 10)); im.paste(z, (140, 8)); im.paste(zr, (140, 16 + z.height))
        ImageDraw.Draw(im).text((6, 8 + a.height*2 + 24), '120 px', fill=GRAPHITE, font=F(11)); ImageDraw.Draw(im).text((6, 8 + a.height*2 + 40), '4× →', fill=GRAPHITE, font=F(11))
        return im
    def fav(d, cw_):
        g = mark_geom('la', d); im = Image.new('RGB', (cw_, 250), 'white'); dr = ImageDraw.Draw(im)
        dr.text((6, 4), 'favicon, standalone mark: 16 · 24 · 32 · 48 px actual size', fill=GRAPHITE, font=F(12))
        x = 6
        for N in (16, 24, 32, 48):
            for rev in (False, True): im.paste(fav_icon('la', g, N, rev), (x, 26 + (48 - N)//2)); x += N + 6
            x += 10
        dr.text((6, 88), '24 px and 16 px at 6× (nearest)', fill=GRAPHITE, font=F(12)); x = 6
        for N in (24, 16):
            for rev in (False, True): q = nn(fav_icon('la', g, N, rev), 6); im.paste(q, (x, 108)); x += q.width + 12
        return im
    def icons(d, cw_):
        g = mark_geom('la', d); im = Image.new('RGB', (cw_, 380), 'white'); dr = ImageDraw.Draw(im); S = 190; x = 0
        tiles = [('app icon', IVORY, NAVY, 'sq'), ('copper accent', '#C58A66', NAVY, 'sq'), ('avatar', IVORY, NAVY, 'ci')]
        for lab, fg, bg, sh in tiles:
            im.paste(app_icon(g, S - 12, fg, bg, 0.56, sh), (x, 4)); dr.text((x, S - 4), lab, fill=GRAPHITE, font=F(11))
            im.paste(app_icon(g, 96, fg, bg, 0.56, sh), (x, 214)); im.paste(app_icon(g, 48, fg, bg, 0.56, sh), (x + 104, 238)); x += S + 20
        dr.text((0, 318), '96 px and 48 px below each; avatar at 48 px is a typical profile size', fill=GRAPHITE, font=F(11))
        dr.text((0, 336), 'mark centred on the average of its centroid and bbox centre', fill=GRAPHITE, font=F(11))
        return im
    parts = [pair(hdr, cw), pair(fav, cw), pair(icons, cw)]
    return stack_v(parts, 12, 'white', width=w)

# ---------------- sheet 6: stamp / engrave
def stamp_pair():
    ims = []
    for d, tag in (('<', ' · left'), ('>', ' · right')):
        im, mins = stamp_sheet('la', WB, d, tag); ims.append((im, mins))
    return stack_v([i[0] for i in ims], 10, 'white'), [i[1] for i in ims]
# ---------------- sheet 7: hero
def hero_sheet(w=1300):
    cw = (w - 20)//2
    def col(d, cw_):
        a = hero('la', WB, 'ivory', orient_key=d); b = hero('la', WB, 'navy', orient_key=d)
        return stack_v([a.resize((cw_, int(a.height*cw_/a.width)), Image.LANCZOS), b.resize((cw_, int(b.height*cw_/b.width)), Image.LANCZOS)], 8, 'white')
    return pair(col, cw)

# ---------------- sheet 8: business card and letterhead
GF = paths.SPACE_GROTESK
def GR(n, wt=400):
    f = ImageFont.truetype(GF, n)
    try: f.set_variation_by_axes([wt])
    except Exception: pass
    return f
def shadowed(base, box_, blur=10, off=(0, 6), op=70):
    sh = Image.new('RGBA', base.size, (0, 0, 0, 0)); d = ImageDraw.Draw(sh); x0, y0, x1, y1 = box_; d.rectangle((x0 + off[0], y0 + off[1], x1 + off[0], y1 + off[1]), fill=(0, 0, 0, op))
    sh = sh.filter(ImageFilter.GaussianBlur(blur)); b = base.convert('RGBA'); b.alpha_composite(sh); return b.convert('RGB')
def hexrgb(c): return tuple(int(c[i:i+2], 16) for i in (1, 3, 5))
def card_scene(d, w, side):
    H = int(w*0.64); sc = Image.new('RGB', (w, H), STONE); cw_, ch_ = int(w*0.82), int(w*0.82/1.75); x0, y0 = (w - cw_)//2, (H - ch_)//2
    sc = shadowed(sc, (x0, y0, x0 + cw_, y0 + ch_)); dr = ImageDraw.Draw(sc)
    bgc = IVORY if side == 'front' else NAVY; dr.rectangle((x0, y0, x0 + cw_, y0 + ch_), fill=bgc)
    if side == 'front':
        lk = horizontal('la', WB, d); lw = int(cw_*0.50)
        im = lockup_panel(lk, lw, pad=0, bg=IVORY)[0]; sc.paste(im, (x0 + int(cw_*0.08), y0 + int(ch_*0.14)))
        tx, ty = x0 + int(cw_*0.08), y0 + int(ch_*0.60)
        dr.text((tx, ty), 'Name Surname', fill=NAVY, font=GR(int(cw_*0.04), 500)); dr.text((tx, ty + cw_*0.058), 'Role', fill=GRAPHITE, font=GR(int(cw_*0.032)))
        dr.text((tx, ty + cw_*0.125), 'name@example.com', fill=GRAPHITE, font=GR(int(cw_*0.03))); dr.text((tx, ty + cw_*0.165), '+00 000 000 0000', fill=GRAPHITE, font=GR(int(cw_*0.03)))
    else:
        g = mark_geom('la', d); b = g.bounds; hpx = ch_*0.46; k = hpx/(b[3] - b[1]); wpx = (b[2] - b[0])*k
        pm = panel([(g, '#C58A66')], b, 0, int(round(wpx)), NAVY)[0]
        sc.paste(pm, (int(x0 + (cw_ - pm.width)/2), int(y0 + (ch_ - pm.height)/2)))
        dr.line((x0 + cw_*0.08, y0 + ch_*0.86, x0 + cw_*0.08 + cw_*0.07, y0 + ch_*0.86), fill='#C58A66', width=2)
    return sc
def letterhead(d, w):
    H = int(w*1.22); sc = Image.new('RGB', (w, H), STONE); pw = int(w*0.62); ph = int(pw*1.414); x0, y0 = (w - pw)//2, (H - ph)//2
    sc = shadowed(sc, (x0, y0, x0 + pw, y0 + ph), blur=12, off=(0, 8)); dr = ImageDraw.Draw(sc); dr.rectangle((x0, y0, x0 + pw, y0 + ph), fill=IVORY)
    m = int(pw*0.09); lk = horizontal('la', WB, d); lw = int(pw*0.36); im = lockup_panel(lk, lw, pad=0, bg=IVORY)[0]; sc.paste(im, (x0 + m, y0 + m))
    # body: placeholder lines, a salutation, a short copper rule
    y = y0 + int(ph*0.24); gb = hexrgb(GRAPHITE)
    def lines(n, y, wf=1.0, step=None):
        step = step or pw*0.032
        for i in range(n):
            ww = (pw - 2*m)*(wf if i < n - 1 else wf*0.55); dr.rectangle((x0 + m, y, x0 + m + ww, y + max(2, pw*0.008)), fill=tuple(int(0.55*c + 0.45*hexrgb(IVORY)[j]) for j, c in enumerate(gb))); y += step
        return y
    dr.text((x0 + m, y), 'Dear Name,', fill=NAVY, font=GR(int(pw*0.034))); y += pw*0.07
    y = lines(5, y) + pw*0.03; y = lines(6, y) + pw*0.03; y = lines(4, y) + pw*0.05
    dr.text((x0 + m, y), 'Name Surname', fill=NAVY, font=GR(int(pw*0.032), 500))
    fy = y0 + ph - m - pw*0.04; dr.line((x0 + m, fy - pw*0.03, x0 + pw - m, fy - pw*0.03), fill=hexrgb(NAVY), width=1)
    dr.text((x0 + m, fy), 'name@example.com  ·  +00 000 000 0000', fill=GRAPHITE, font=GR(int(pw*0.027)))
    g = mark_geom('la', d); b = g.bounds; hh = pw*0.05; k = hh/(b[3] - b[1]); pm = panel([(g, '#C58A66')], b, 0, int(round((b[2]-b[0])*k)), IVORY)[0]; sc.paste(pm, (x0 + pw - m - pm.width, int(fy - 0.004*pw)))
    return sc
def card_sheet(w=1300):
    cw = (w - 20)//2
    def col(d, cw_): return stack_v([card_scene(d, cw_, 'front'), card_scene(d, cw_, 'back'), letterhead(d, cw_)], 8, 'white')
    return pair(col, cw)

# ---------------- sheet 9: how the direction reads (pistol check, UI cliché check)
def ui_chev(d):
    ls = LineString([(0.5, 1), (-0.5, 0), (0.5, -1)]) if d == '<' else LineString([(-0.5, 1), (0.5, 0), (-0.5, -1)])
    return ls.buffer(0.2, cap_style=2, join_style=2)
def play_tri(): return Polygon([(-0.7, -1), (-0.7, 1), (0.8, 0)])
def tile_of(g, size, label_txt, h=1.7, fg=NAVY):
    b = g.bounds; cx, cy = (b[0] + b[2])/2, (b[1] + b[3])/2; k = h/max(b[3] - b[1], b[2] - b[0]); g2 = affinity.scale(affinity.translate(g, -cx, -cy), k, k, origin=(0, 0))
    im, _, _ = panel([(g2, fg)], (-1.6, -1.6, 1.6, 1.6), 0, size, IVORY); label(im, label_txt, (6, 5), 11); return im
def reads_sheet(w=1300):
    # part 1: the six turns of the master
    n = 6; ts = (w - 6*(n - 1))//n; t1 = []
    notes = {0: 'level bar: pistol', 60: "'<' LEFT", 120: 'L / boot', 180: 'upside-down L', 240: "'>' RIGHT", 300: 'a 7'}
    for rot in (0, 60, 120, 180, 240, 300):
        t1.append(tile_of(orient(LA, rot, False, False), ts, f'{rot}° · {notes[rot]}', h=2.3))
    part1 = stack_v([bar('THE SIX QUARTER-TURNS OF THE MASTER  only 60° and 240° keep both strokes steep (60° from level)', w), stack_h(t1, 6, 'white')], 6, 'white')
    # part 2: generic glyphs
    ts2 = (w - 6*4)//5
    t2 = [tile_of(ui_chev('<'), ts2, 'generic back chevron', 2.0), tile_of(mark_geom('la', '<'), ts2, "Long Arm '<'", 2.4), tile_of(ui_chev('>'), ts2, 'generic forward chevron', 2.0), tile_of(mark_geom('la', '>'), ts2, "Long Arm '>'", 2.4), tile_of(play_tri(), ts2, 'play triangle', 2.0)]
    part2 = stack_v([bar('SILHOUETTE CHECK  Long Arm beside the generic UI glyphs it could be mistaken for', w), stack_h(t2, 6, 'white')], 6, 'white')
    # part 3: in context
    cw = (w - 20)//2
    def web(d, cw_):
        lk = horizontal('la', WB, d); H = 64; im = Image.new('RGB', (cw_, H), IVORY); dr = ImageDraw.Draw(im); l = small(lk, 190, pad_u=0); im.paste(l, (20, (H - l.height)//2))
        for i, t in enumerate(('Work', 'Notes', 'About')): dr.text((cw_ - 250 + i*80, H//2), t, fill=GRAPHITE, font=GR(15), anchor='lm')
        dr.line((0, H - 1, cw_, H - 1), fill=hexrgb(STONE), width=1); return im
    def app(d, cw_):
        W_ = 340; H = 130; sc = Image.new('RGB', (cw_, H), STONE); dr = ImageDraw.Draw(sc); x0 = (cw_ - W_)//2; dr.rounded_rectangle((x0, 10, x0 + W_, H + 40), radius=26, fill=IVORY)
        dr.rectangle((x0 + 10, 22, x0 + 56, 28), fill=hexrgb(STONE)); lk = horizontal('la', WB, d); l = small(lk, 170, pad_u=0); sc.paste(l, (x0 + 16, 58))
        for i in range(2): dr.ellipse((x0 + W_ - 76 + i*34, 62, x0 + W_ - 52 + i*34, 86), outline=hexrgb(GRAPHITE), width=2)
        dr.rectangle((x0 + 16, 112, x0 + W_ - 16, 118), fill=hexrgb(STONE)); return sc
    def ctx(d, cw_): return stack_v([web(d, cw_), app(d, cw_)], 6, 'white')
    part3 = pair(ctx, cw)
    return stack_v([part1, part2, bar('IN CONTEXT  the same lockup in a site header and a phone app bar', w), part3], 12, 'white', width=w)

# ---------------- sheet 10: spacing rule, same for both
def spacing_sheet(w=1300):
    cw = (w - 20)//2
    def col(d, cw_): return stack_v([spacing('la', WB, 'h', cw_, d, title='horizontal'), spacing('la', WB, 's', cw_, d, title='stacked')], 8, 'white')
    return pair(col, cw)
